import requests
import smtplib

MY_EMAIL = "d2236037@gmail.com"
MY_PASSWORD = "mpnnmmikkzmcftok"
TO_EMAIL = "xixipurple61@hotmail.com"

OWN_endpoint = "http://api.openweathermap.org/data/2.5/forecast"
api_key = "04720d39fb10e04276b313066fb07a79"
lat = 52.205338
lon = 0.121817

weather_params = {
    "lat": lat,
    "lon": lon,
    "appid": api_key,
    "cnt": 4,

}

response = requests.get(OWN_endpoint, params=weather_params)
response.raise_for_status()
weather_data = response.json()
print(weather_data["list"][0]["weather"])

will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True
if will_rain:
    subject = "Weather Alert: Bring an Umbrella"
    body = "It seems that is going to be raining today. Don't forget your Umbrella!"
    message = f"Subject:{subject}\n\n{body}"

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=TO_EMAIL,
            msg=message
        )
