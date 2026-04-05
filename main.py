import smtplib,pandas
import datetime as dt
email="tempousee@gmail.com"
pswd="zakvohtppbicybjc"
now = dt.datetime.now()
de=now.day
mon=now.month
yr=now.year
data=pandas.read_csv("birthday_dates.csv")
birthday=data[(data["date"]==de) & (data["month"]==mon)]
for _, row in birthday.iterrows():
    name=row["name"]
    to_email=row["email"]
    years=yr-row["year"]
if now.hour==7 and now.minute==00:
    with smtplib.SMTP("smtp.gmail.com",587) as connection:
        connection.starttls()
        connection.login(user=email,password=pswd)
        message = f"Subject: Happy Birthday!\n\n Hi {name},\n\t\t I Wish you a very happy {years} birthday "
        connection.sendmail(from_addr=email,to_addrs=to_email,msg=message)