from logic.auth import hashPassword
DEMO_TEACHER_PASSWORD = "Teacher123"
DEMO_STUDENT_PASSWORD = "Quest123"


def seedDemoData(database):

    if database.countUsers() > 0:
        return

    schoolId = database.addSchool("Oakwood Academy")

    teacherPassword = hashPassword(DEMO_TEACHER_PASSWORD)

    teacherId = database.addUser(
        "mrwheeler",
        teacherPassword,
        "Mr",
        "Wheeler",
        "teacher"
    )

    classId = database.addClass(
        "7A",
        schoolId,
        teacherId
    )

    alexPassword = hashPassword(DEMO_STUDENT_PASSWORD)

    database.addUser(
        "alex",
        alexPassword,
        "Alex",
        "Turner",
        "student",
        classId
    )

    mayaPassword = hashPassword(DEMO_STUDENT_PASSWORD)

    database.addUser(
        "maya",
        mayaPassword,
        "Maya",
        "Patel",
        "student",
        classId
    )
