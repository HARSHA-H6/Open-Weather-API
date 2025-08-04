# Step 1: import necessary library
import requests
import csv
# from datetime import datetime
import datetime

# Step 2: copy the url path from the openweather api
url = "https://api.openweathermap.org/data/2.5/weather?lat=13.407225&lon=13.407225&appid=82982f5eb83c55b9179056cc6ce3fb08&units=metric"

# Step 3: send the request to get the response
response = requests.get(url)

if response.status_code == 200:
    # Step 4: Check if the response is right and get the data in json
    data = response.json()
    date = datetime.datetime.now().date().strftime("%D")
    time = datetime.datetime.now().time().strftime("%H:%M:%S:%p")
    temp = data['main']['temp']
    temp_max = data['main']['temp_max']
    temp_min = data['main']['temp_min']
    humidity = data['main']['humidity']
    sea_level = data['main']['sea_level']
    description = data['weather'][0]['description']
    
    #Step 5: Store the data in the dict so we can save it eassily in the csv
    forcast = {
        "Date": date,
        "Time": time,
        "Temperature": f"{temp}°C",
        "Max Temperature": f"{temp_max}°C",
        "Min Temperature": f"{temp_min}°C",
        "Humidity":f"{humidity} %",
        "Sea Level":f"{sea_level} meter",
        "Weather Description":description
    }
    
    # Step 6: Store/Load the data to the csv
    with open("Weather_forcast.csv",mode='w',newline='',encoding='utf-8')as file:
        writer = csv.DictWriter(file,fieldnames= forcast.keys())
        writer.writeheader()
        writer.writerow(forcast)

    print(f"Weather forcast sucessfully saved in the {file.name} file")


else:
    print("Oops! Something went wrong")
    