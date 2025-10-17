import os
import pymysql
from urllib.request import urlopen

# This is OWASP A02:2021 - Cryptographic Failures
# The credentials for the database are written directly. 
# It can be bad because anybody who can access the file can see the username and the password. 
# It is better to store this type of information in a secure file or place.
# Anyone who can access this file can use this information to log into the database and change the data.
db_config = {
    'host': 'mydatabase.com',
    'user': 'admin',
    'password': 'secret123'
}

# This is OWASP A03:2021 - Injection
# If the input from the user is used later it could lead to injection attacks.
# This is taking user input without checking it or validating it.
# If someone tries to enter invalid input it can be problem.
# It should validate or check before accepting any kind of data entered.
def get_user_input():
    user_input = input('Enter your name: ')
    return user_input

# This is OWASP A03:2021 - Injection
# This runsa a shell command with user data
# If someone uses characters like ; or &&, they can run extra commands.
# It can be replaced with subproess or smtplib can be used for sending emails that will be a more secure way.
def send_email(to, subject, body):
    os.system(f'echo {body} | mail -s "{subject}" {to}')

# This is OWASP A08:2021 - Software and Data Integrity Failures
# This makes teh request insecure because the data that is send over HTTP is not encypted.
# Anyone on the network can read or change the data being transferred.
# The URL should be updated to use HTTPS where it can be protected.
def get_data():
    url = 'http://insecure-api.com/get-data'
    data = urlopen(url).read().decode()
    return data

# This is OWASP A03:2021 - Injection
# This is directly putting data inside an SQL query which can let attackers manipulate it.
# If data contains something like "' , it could mess the database.
# Use parameterized queries to prevent this.
def save_to_db(data):
    query = f"INSERT INTO mytable (column1, column2) VALUES ('{data}', 'Another Value')"
    connection = pymysql.connect(**db_config)
    cursor = connection.cursor()
    cursor.execute(query)
    connection.commit()
    cursor.close()
    connection.close()

if __name__ == '__main__':
    user_input = get_user_input()
    data = get_data()
    save_to_db(data)
    # This is OWASP A02:2021 - Cryptographic Failures.
    # Regular emails are not encrypted so the data can be read by someone else while being sent.
    # A better way can be to use an enncrypted communication channel.
    send_email('admin@example.com', 'User Input', user_input)
