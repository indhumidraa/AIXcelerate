
import mysql.connector


DB_NAME = "p16_quiz"


def get_server_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Gowri@123"
    )


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Gowri@123",
        database=DB_NAME
    )


def initialize_database():
    connection = get_server_connection()
    cursor = connection.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS " + DB_NAME)

    cursor.close()
    connection.close()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            question TEXT NOT NULL,
            option_a VARCHAR(500) NOT NULL,
            option_b VARCHAR(500) NOT NULL,
            option_c VARCHAR(500) NOT NULL,
            option_d VARCHAR(500) NOT NULL,
            answer CHAR(1) NOT NULL,
            category VARCHAR(100) NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_scores (
            id INT AUTO_INCREMENT PRIMARY KEY,
            player_name VARCHAR(100) NOT NULL,
            category VARCHAR(100) NOT NULL,
            correct INT NOT NULL,
            wrong INT NOT NULL,
            skipped INT NOT NULL,
            score INT NOT NULL,
            attempted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    cursor.close()
    connection.close()


def get_categories():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT DISTINCT category FROM questions ORDER BY category"
    )

    categories = cursor.fetchall()

    cursor.close()
    connection.close()

    return [item[0] for item in categories]


def get_questions(category, count):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT * FROM questions
        WHERE category = %s
        ORDER BY id
        LIMIT %s
        """,
        (category, count)
    )

    questions = cursor.fetchall()

    cursor.close()
    connection.close()

    return questions


def get_all_questions():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM questions ORDER BY id")

    questions = cursor.fetchall()

    cursor.close()
    connection.close()

    return questions


def add_question(question, option_a, option_b, option_c,
                 option_d, answer, category):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO questions
        (question, option_a, option_b, option_c, option_d, answer, category)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (question, option_a, option_b, option_c,
         option_d, answer, category)
    )

    connection.commit()
    cursor.close()
    connection.close()


def update_question(question_id, question, option_a, option_b,
                    option_c, option_d, answer, category):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE questions
        SET question = %s,
            option_a = %s,
            option_b = %s,
            option_c = %s,
            option_d = %s,
            answer = %s,
            category = %s
        WHERE id = %s
        """,
        (question, option_a, option_b, option_c,
         option_d, answer, category, question_id)
    )

    connection.commit()
    cursor.close()
    connection.close()


def delete_question(question_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM questions WHERE id = %s",
        (question_id,)
    )

    connection.commit()
    cursor.close()
    connection.close()


def save_score(player_name, category, correct, wrong, skipped, score):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO quiz_scores
        (player_name, category, correct, wrong, skipped, score)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        (player_name, category, correct, wrong, skipped, score)
    )

    connection.commit()
    cursor.close()
    connection.close()


def get_leaderboard():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT player_name, category, correct, wrong,
               skipped, score, attempted_at
        FROM quiz_scores
        ORDER BY score DESC, wrong ASC, attempted_at ASC
        LIMIT 10
        """
    )

    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results

def get_leaderboard_category(category):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT player_name, category, correct, wrong,
               skipped, score, attempted_at
        FROM quiz_scores
        WHERE category = %s
        ORDER BY score DESC, wrong ASC, attempted_at ASC
        """,
        (category,)
    )

    res = cursor.fetchall()

    cursor.close()
    connection.close()

    return res



def get_player_history(player_name):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT category, correct, wrong, skipped,
               score, attempted_at
        FROM quiz_scores
        WHERE player_name = %s
        ORDER BY attempted_at DESC
        """,
        (player_name,)
    )

    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results
