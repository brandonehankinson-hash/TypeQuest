
import sqlite3
from datetime import datetime


class Database:
    def __init__(self, path):
        self.connection = sqlite3.connect(path)
        self.connection.row_factory = sqlite3.Row

        self.connection.execute("PRAGMA foreign_keys = ON")

        self.createTables()

    def createTables(self):

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS Schools (
                SchoolID INTEGER PRIMARY KEY AUTOINCREMENT,
                SchoolName TEXT NOT NULL UNIQUE
                    CHECK (length(SchoolName) BETWEEN 2 AND 60)
            )
        """)

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS Users (
                UserID INTEGER PRIMARY KEY AUTOINCREMENT,
                Username TEXT NOT NULL UNIQUE COLLATE NOCASE
                    CHECK (length(Username) BETWEEN 3 AND 20),
                PasswordHash TEXT NOT NULL,
                FirstName TEXT NOT NULL
                    CHECK (length(FirstName) BETWEEN 1 AND 30),
                Surname TEXT NOT NULL
                    CHECK (length(Surname) BETWEEN 1 AND 30),
                Email TEXT
                    CHECK (Email IS NULL OR Email LIKE '%_@_%._%'),
                Role TEXT NOT NULL
                    CHECK (Role IN ('student', 'teacher')),
                ClassID INTEGER REFERENCES Classes(ClassID),
                Coins INTEGER NOT NULL DEFAULT 0
                    CHECK (Coins >= 0),
                DateJoined TEXT NOT NULL,
                FailedAttempts INTEGER NOT NULL DEFAULT 0,
                LockedUntil REAL
            )
        """)

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS Classes (
                ClassID INTEGER PRIMARY KEY AUTOINCREMENT,
                ClassName TEXT NOT NULL
                    CHECK (length(ClassName) BETWEEN 1 AND 20),
                SchoolID INTEGER NOT NULL
                    REFERENCES Schools(SchoolID),
                TeacherID INTEGER REFERENCES Users(UserID),
                UNIQUE (ClassName, SchoolID)
            )
        """)

        self.connection.commit()

    def addSchool(self, schoolName):
        cursor = self.connection.execute(
            "INSERT INTO Schools (SchoolName) VALUES (?)",
            (schoolName,)
        )

        self.connection.commit()
        return cursor.lastrowid

    def addClass(self, className, schoolId, teacherId=None):
        cursor = self.connection.execute(
            """
            INSERT INTO Classes (ClassName, SchoolID, TeacherID)
            VALUES (?, ?, ?)
            """,
            (className, schoolId, teacherId)
        )

        self.connection.commit()
        return cursor.lastrowid

    def addUser(self, username, passwordHash, firstName, surname,
                role, classId=None, email=None):

        dateJoined = datetime.now().strftime("%Y-%m-%d")

        cursor = self.connection.execute(
            """
            INSERT INTO Users (
                Username, PasswordHash, FirstName, Surname,
                Role, ClassID, Email, DateJoined
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                username, passwordHash, firstName, surname,
                role, classId, email, dateJoined
            )
        )

        self.connection.commit()
        return cursor.lastrowid

    def getUserByUsername(self, username):
        cursor = self.connection.execute(
            "SELECT * FROM Users WHERE Username = ?",
            (username,)
        )

        return cursor.fetchone()

    def getUserById(self, userId):
        cursor = self.connection.execute(
            "SELECT * FROM Users WHERE UserID = ?",
            (userId,)
        )

        return cursor.fetchone()

    def countUsers(self):
        cursor = self.connection.execute(
            "SELECT COUNT(*) FROM Users"
        )

        return cursor.fetchone()[0]

    def recordFailedLogin(self, userId):
        self.connection.execute(
            """
            UPDATE Users
            SET FailedAttempts = FailedAttempts + 1
            WHERE UserID = ?
            """,
            (userId,)
        )

        self.connection.commit()

    def lockUser(self, userId, lockedUntil):
        self.connection.execute(
            """
            UPDATE Users
            SET LockedUntil = ?, FailedAttempts = 0
            WHERE UserID = ?
            """,
            (lockedUntil, userId)
        )

        self.connection.commit()

    def resetFailedLogins(self, userId):
        self.connection.execute(
            """
            UPDATE Users
            SET FailedAttempts = 0, LockedUntil = NULL
            WHERE UserID = ?
            """,
            (userId,)
        )

        self.connection.commit()

    def close(self):
        self.connection.close()
