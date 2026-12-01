import mysql.connector
#https://www.w3schools.com/python/python_mysql_getstarted.asp

mydb = mysql.connector.connect(
  host="localhost",
  user="yourusername",
  password="yourpassword"
)

print(mydb)