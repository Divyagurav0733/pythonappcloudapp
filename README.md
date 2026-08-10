# Student Information System - Two VM Architecture

This is the converted version of the original Flask + SQLite application.
It now uses two virtual machines:

VM1 = Python Flask Application Server, port 5000
VM2 = MySQL Database Server, port 3306

Browser -> VM1 Flask -> VM2 MySQL

## Configure VM2 IP
Open `app.py` and change:

    DB_HOST = "192.168.56.102"

to the actual IP address of your database VM.

## VM2
Install MySQL, then run:

    sudo mysql < database.sql

Edit `/etc/mysql/mysql.conf.d/mysqld.cnf` and set:

    bind-address = 0.0.0.0

Then:

    sudo systemctl restart mysql
    sudo ufw allow 3306/tcp

## VM1
Install Python, then:

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    sudo ufw allow 5000/tcp
    python3 app.py

Flask uses `host="0.0.0.0"`, so it can be accessed through VM1's IP.

Use the Application VM IP, not 127.0.0.1, from your host:

    http://<VM1-IP>:5000/
    http://<VM1-IP>:5000/students

## Test
From VM1:

    ping <VM2-IP>
    nc -zv <VM2-IP> 3306

On VM2:

    sudo mysql
    USE student_db;
    SELECT * FROM students;

When a student is submitted in the browser, the record should appear in MySQL on VM2.
