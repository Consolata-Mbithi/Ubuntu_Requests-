import matplotlib.pyplot as plt

# 1. Bar Chart – Countries and Population
countries = ["Kenya", "USA", "India", "Brazil", "Japan"]
population = [55, 331, 1390, 213, 125]  # in millions (example values)

plt.bar(countries, population)
plt.title("Population of Countries")
plt.xlabel("Countries")
plt.ylabel("Population (millions)")
plt.show()


# 2. Pie Chart – Student's 24 Hours
activities = ["Sleep", "Study", "Exercise", "Leisure", "Other"]
hours = [8, 6, 2, 5, 3]

plt.pie(hours, labels=activities, autopct='%1.1f%%', startangle=90)
plt.title("How a Student Spends 24 Hours")
plt.show()


# 3. Line Chart – Temperature Changes
times = ["Morning", "Noon", "Evening", "Night"]
temperature = [20, 30, 25, 18]  # in °C (example values)

plt.plot(times, temperature, marker='o', linestyle='-', color='b')
plt.title("Temperature Changes During the Day")
plt.xlabel("Time of Day")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.show()
