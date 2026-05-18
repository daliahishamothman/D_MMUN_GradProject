import datetime

def record_temp():
  try:
    temp = float(input("enter temperature:"))
  except ValueError:
        print("Please enter only numbers.")
        return
  if temp < -89.2 or temp > 56.7:
    print("the temperature you entered is irrational")
    return
  current_date = datetime.datetime.now().strftime("%Y-%m-%d")

  with open("weather.txt", "a") as file:
       file.write(f"{current_date},{temp}\n")

def see_temp():
  user_date = input("enter date in format YYYY-mm-dd:")
 
  try:
    weather_data = {}
    with open("weather.txt", "r") as file:
      for line in file:
        date, temp = line.strip().split(",")
        weather_data[date] = temp
    if user_date in weather_data:
        print(f"\n{weather_data[user_date]}°C")
    else:
        print(f"\nthere is no temperature recorded in this date: {user_date}")
  except FileNotFoundError:
        print("\nNo records found. Please record a temperature first.")
def analysis_temp():
  temps = []
  try:
    with open("weather.txt", "r") as file:
      for line in file:
        date, temp = line.strip().split(",")
        temps.append(float(temp))
        
    try:
      tempMean = sum(temps) / len(temps)
      mintemp = min(temps)
      maxtemp = max(temps)
    except ZeroDivisionError:
      print("please enter temperature")
    print(f"avarage temperature: {tempMean}")
    print(f"highest temperature: {maxtemp}°C")
    print(f"lowest temperature:  {mintemp}°C")
  except FileNotFoundError:
        print("\nNo records found. Please record a temperature first.")

while True:
    print("\nWeather tool")
    print("1. record temperature")
    print("2. see temperature")
    print("3. temperature analysis")
    print("4. exit")
    choice = input("Choose an option: ")

    if choice == "1":
        record_temp()
    elif choice == "2":
        see_temp()
    elif choice == "3":
        analysis_temp()
    elif choice == "4":
        break

    else:
        print("Invalid choice. Please try again.")