CREATE DATABASE IF NOT EXISTS student_db;
CREATE USER IF NOT EXISTS 'studentapp'@'%' IDENTIFIED BY 'Student@123';
GRANT ALL PRIVILEGES ON student_db.* TO 'studentapp'@'%';
FLUSH PRIVILEGES;
USE student_db;
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    email VARCHAR(150) NOT NULL,
    contact VARCHAR(20) NOT NULL,
    address TEXT NOT NULL,
    qualification VARCHAR(100) NOT NULL,
    course VARCHAR(100),
    gender VARCHAR(30),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
SELECT * FROM students;
