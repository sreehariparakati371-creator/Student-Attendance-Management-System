CREATE DATABASE attendance_db;

USE attendance_db;

CREATE TABLE attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    roll_number VARCHAR(30) NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present', 'Absent') NOT NULL
);

INSERT INTO attendance
(student_name, roll_number, attendance_date, status)
VALUES
('Ravi', '101', '2026-12-25', 'Present'),
('Kiran', '102', '2026-12-25', 'Absent'),
('Suresh', '103', '2026-12-25', 'Present');

SELECT * FROM attendance;