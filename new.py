import os
import requests
import smtplib
from email.message import EmailMessage

# 1. Fetch Environment Variables (Set these in GitHub Secrets)
API_KEY = os.environ.get('be31b2b00a32423ac5600f50a1f9788b')
CITY = os.environ.get('CITY', 'Thiruvananthapuram') # Defaults to Thiruvananthapuram
EMAIL_ADDRESS = os.environ.get('EMAIL_ADDRESS')
EMAIL_PASSWORD = os.environ.get('EMAIL_PASSWORD')

def get_weather():
    # Use units=metric to get temperature in Celsius
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    response.raise_for_status() # Raise an error if the API call fails
    return response.json()

def send_email_alert(temp, weather_desc):
    msg = EmailMessage()
    msg['Subject'] = f"🚨 Weather Alert for {CITY}!"
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = EMAIL_ADDRESS # Sending to yourself
    
    msg.set_content(
        f"Weather Alert!\n\n"
        f"Current Temperature: {temp}°C\n"
        f"Conditions: {weather_desc.capitalize()}\n\n"
        f"Stay safe!"
    )

    # Connect to Gmail's SMTP server
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        smtp.send_message(msg)
    print("Alert email sent successfully.")

def main():
    try:
        data = get_weather()
        temp = data['main']['temp']
        weather_main = data['weather'][0]['main'].lower()
        weather_desc = data['weather'][0]['description']
        
        print(f"Current temp in {CITY}: {temp}°C, Condition: {weather_desc}")

        # Condition Check: Temp > 35 OR Rain
        if temp > 35 or 'rain' in weather_main or 'drizzle' in weather_main:
            print("Conditions met. Sending alert...")
            send_email_alert(temp, weather_desc)
        else:
            print("Weather is clear and cool. No alert needed.")
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()