
import streamlit as st
import database


ADMIN_PASSWORD = "admin123"


st.set_page_config(
    page_title="P16 Quiz Game",
    page_icon="📝",
    layout="centered"
)


def start_quiz(player_name, category, question_count):
    questions = database.get_questions(category, question_count)

    if len(questions) == 0:
        st.error("No questions are available in this category.")
        return

    st.session_state.quiz_questions = questions
    st.session_state.player_name = player_name
    st.session_state.category = category
    st.session_state.question_count = len(questions)

    st.session_state.current_question = 0
    st.session_state.correct = 0
    st.session_state.wrong = 0
    st.session_state.skipped = 0
    st.session_state.score = 0

    st.session_state.answered = False
    st.session_state.feedback = ""
    st.session_state.quiz_finished = False
    st.session_state.quiz_started = True


def submit_answer(answer):
    index = st.session_state.current_question
    question = st.session_state.quiz_questions[index]

    if answer == question["answer"]:
        st.session_state.correct += 1
        st.session_state.score += 4
        st.session_state.feedback = "Correct answer! +4 points"
    else:
        st.session_state.wrong += 1
        st.session_state.score -= 1
        st.session_state.feedback = (
            "Incorrect answer. Correct answer: "
            + question["answer"]
        )

    st.session_state.answered = True


def skip_question():
    st.session_state.skipped += 1
    st.session_state.feedback = "Question skipped. 0 points."
    st.session_state.answered = True


def move_to_next_question():
    if st.session_state.current_question + 1 < len(
        st.session_state.quiz_questions
    ):
        st.session_state.current_question += 1
        st.session_state.answered = False
        st.session_state.feedback = ""
    else:
        database.save_score(
            st.session_state.player_name,
            st.session_state.category,
            st.session_state.correct,
            st.session_state.wrong,
            st.session_state.skipped,
            st.session_state.score
        )

        st.session_state.quiz_finished = True
        st.session_state.quiz_started = False


def show_quiz():
    if st.session_state.quiz_finished:
        st.title("Quiz Completed!")

        st.success("Your quiz has been submitted.")

        st.write("Player:", st.session_state.player_name)
        st.write("Category:", st.session_state.category)
        st.write("Correct answers:", st.session_state.correct)
        st.write("Wrong answers:", st.session_state.wrong)
        st.write("Skipped questions:", st.session_state.skipped)
        st.metric("Final Score", st.session_state.score)

        if st.button("Play Again"):
            st.session_state.quiz_finished = False
            st.rerun()

        return

    if not st.session_state.get("quiz_started", False):
        return

    questions = st.session_state.quiz_questions
    index = st.session_state.current_question
    question = questions[index]

    st.title("Quiz")

    st.write("Player:", st.session_state.player_name)
    st.write("Category:", st.session_state.category)

    st.progress((index + 1) / len(questions))

    st.subheader(
        "Question " + str(index + 1) + " of " + str(len(questions))
    )

    st.write(question["question"])

    options = {
        "A": question["option_a"],
        "B": question["option_b"],
        "C": question["option_c"],
        "D": question["option_d"]
    }

    if not st.session_state.answered:
        selected_answer = st.radio(
            "Choose your answer:",
            options.keys(),
            format_func=lambda key: key + ". " + options[key],
            key="answer_" + str(index)
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Submit Answer", use_container_width=True):
                submit_answer(selected_answer)
                st.rerun()

        with col2:
            if st.button("Skip Question", use_container_width=True):
                skip_question()
                st.rerun()

    else:
        st.info(st.session_state.feedback)

        st.write("Correct:", st.session_state.correct)
        st.write("Wrong:", st.session_state.wrong)
        st.write("Skipped:", st.session_state.skipped)
        st.write("Current score:", st.session_state.score)

        if st.button("Next Question", use_container_width=True):
            move_to_next_question()
            st.rerun()


def show_leaderboard():
    st.title("Leaderboard")

    results = database.get_leaderboard()

    if len(results) == 0:
        st.info("No quiz scores are available yet.")
        return

    st.dataframe(results, use_container_width=True)

    cat = st.text_input("Enter category")
    
    res = database.get_leaderboard_category(cat)

    if len(res)== 0:
        st.info("No scores available")
        return
    
    st.dataframe(res, use_container_width=True)



def show_player_history():
    st.title("Player History")

    player_name = st.text_input("Enter player name")

    if st.button("View History"):
        if player_name.strip() == "":
            st.warning("Please enter a player name.")
        else:
            results = database.get_player_history(player_name.strip())

            if len(results) == 0:
                st.info("No history found for this player.")
            else:
                st.dataframe(results, use_container_width=True)

                best_score = results[0]["score"]

                for result in results:
                    if result["score"] > best_score:
                        best_score = result["score"]

                st.metric("Best Score", best_score)


def show_admin():
    st.title("Admin Menu")

    if not st.session_state.get("admin_logged_in", False):
        password = st.text_input("Enter admin password", type="password")

        if st.button("Login"):
            if password == ADMIN_PASSWORD:
                st.session_state.admin_logged_in = True
                st.rerun()
            else:
                st.error("Incorrect password.")

        return

    st.success("Admin logged in.")

    action = st.selectbox(
        "Select an operation",
        ["Add Question", "Edit Question", "Delete Question", "View Questions"]
    )

    if action == "Add Question":
        st.subheader("Add New Question")

        with st.form("add_question_form"):
            question = st.text_area("Question")
            option_a = st.text_input("Option A")
            option_b = st.text_input("Option B")
            option_c = st.text_input("Option C")
            option_d = st.text_input("Option D")
            answer = st.selectbox("Correct Answer", ["A", "B", "C", "D"])
            category = st.text_input("Category")

            submitted = st.form_submit_button("Add Question")

            if submitted:
                if (
                    question.strip() == ""
                    or option_a.strip() == ""
                    or option_b.strip() == ""
                    or option_c.strip() == ""
                    or option_d.strip() == ""
                    or category.strip() == ""
                ):
                    st.error("Please fill in all fields.")
                else:
                    database.add_question(
                        question.strip(),
                        option_a.strip(),
                        option_b.strip(),
                        option_c.strip(),
                        option_d.strip(),
                        answer,
                        category.strip()
                    )
                    st.success("Question added successfully.")

    elif action == "Edit Question":
        st.subheader("Edit Question")

        questions = database.get_all_questions()

        if len(questions) == 0:
            st.info("No questions available.")
        else:
            question_ids = [question["id"] for question in questions]

            selected_id = st.selectbox(
                "Select question ID",
                question_ids
            )

            selected_question = None

            for question in questions:
                if question["id"] == selected_id:
                    selected_question = question

            with st.form("edit_question_form"):
                question_text = st.text_area(
                    "Question",
                    value=selected_question["question"]
                )
                option_a = st.text_input(
                    "Option A",
                    value=selected_question["option_a"]
                )
                option_b = st.text_input(
                    "Option B",
                    value=selected_question["option_b"]
                )
                option_c = st.text_input(
                    "Option C",
                    value=selected_question["option_c"]
                )
                option_d = st.text_input(
                    "Option D",
                    value=selected_question["option_d"]
                )
                answer = st.selectbox(
                    "Correct Answer",
                    ["A", "B", "C", "D"],
                    index=["A", "B", "C", "D"].index(
                        selected_question["answer"]
                    )
                )
                category = st.text_input(
                    "Category",
                    value=selected_question["category"]
                )

                submitted = st.form_submit_button("Update Question")

                if submitted:
                    if (
                        question_text.strip() == ""
                        or option_a.strip() == ""
                        or option_b.strip() == ""
                        or option_c.strip() == ""
                        or option_d.strip() == ""
                        or category.strip() == ""
                    ):
                        st.error("Please fill in all fields.")
                    else:
                        database.update_question(
                            selected_id,
                            question_text.strip(),
                            option_a.strip(),
                            option_b.strip(),
                            option_c.strip(),
                            option_d.strip(),
                            answer,
                            category.strip()
                        )
                        st.success("Question updated successfully.")

    elif action == "Delete Question":
        st.subheader("Delete Question")

        questions = database.get_all_questions()

        if len(questions) == 0:
            st.info("No questions available.")
        else:
            question_ids = [question["id"] for question in questions]

            selected_id = st.selectbox(
                "Select question ID to delete",
                question_ids
            )

            if st.button("Delete Question"):
                database.delete_question(selected_id)
                st.success("Question deleted successfully.")
                st.rerun()

    elif action == "View Questions":
        questions = database.get_all_questions()

        if len(questions) == 0:
            st.info("No questions available.")
        else:
            st.dataframe(questions, use_container_width=True)

    if st.button("Logout"):
        st.session_state.admin_logged_in = False
        st.rerun()


def initialize_session():
    defaults = {
        "quiz_started": False,
        "quiz_finished": False,
        "admin_logged_in": False,
        "quiz_questions": [],
        "player_name": "",
        "category": "",
        "question_count": 0,
        "current_question": 0,
        "correct": 0,
        "wrong": 0,
        "skipped": 0,
        "score": 0,
        "answered": False,
        "feedback": ""
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value



def main():
    initialize_session()

    st.title("P16 Quiz Game")

    try:
        database.initialize_database()
    except Exception as error:
        st.error("Unable to connect to MySQL.")
        st.write(error)
        st.stop()

    st.sidebar.title("Main Menu")

    menu = st.sidebar.radio(
        "Choose an option",
        [
            "Play Quiz",
            "Leaderboard",
            "Player History",
            "Admin Menu"
        ]
    )

    if menu == "Play Quiz":
        if not st.session_state.quiz_started:
            st.subheader("Start a New Quiz")

            player_name = st.text_input("Player Name")

            categories = database.get_categories()

            if len(categories) == 0:
                st.warning("No questions available. Ask the admin to add questions.")
            else:
                category = st.selectbox("Select Category", categories)

                available_questions = database.get_questions(category, 1000)

                question_count = st.number_input(
                    "Number of Questions",
                    min_value=1,
                    max_value=len(available_questions),
                    value=1,
                    step=1
                )

                if st.button("Start Quiz"):
                    if player_name.strip() == "":
                        st.warning("Please enter your name.")
                    else:
                        start_quiz(
                            player_name.strip(),
                            category,
                            int(question_count)
                        )
                        st.rerun()

        show_quiz()

    elif menu == "Leaderboard":
        show_leaderboard()

    elif menu == "Player History":
        show_player_history()

    elif menu == "Admin Menu":
        show_admin()


if __name__ == "__main__":
    main()
