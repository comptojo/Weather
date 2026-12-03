
import csv

# CSV column positions
date_index = 0
temp_index = 2


# Step 1: Read the CSV file
def csv_reader(file):
    weather = []

    with open(file, 'r') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)

        for row in reader:
            weather.append(row)

    return weather


# Step 2: Get the client's filter
def client_input():
    return input("Please enter a filter: ")


# Step 3: Calculate average temperature
def average_temperature(weather, filter):
    total = 0
    count = 0

    for row in weather:
        if filter in row[date_index]:
            if row[temp_index] != '***':
                total += float(row[temp_index])
                count += 1

    if count == 0:
        return 0
    
    return total / count


# Step 4: Find maximum temperature
def maximum_temperature(weather, filter):
    temperatures = []

    for row in weather:
        if filter in row[date_index]:
            if row[temp_index] != '***':
                temperatures.append(float(row[temp_index]))

    if len(temperatures) == 0:
        return 0
    
    return max(temperatures)


# Step 5: Find minimum temperature
def minimum_temperature(weather, filter):
    temperatures = []

    for row in weather:
        if filter in row[date_index]:
            if row[temp_index] != '***':
                temperatures.append(float(row[temp_index]))

    if len(temperatures) == 0:
        return 0
    
    return min(temperatures)


# Step 6: Run the program
def run():
    weather = csv_reader('Weather_Data.csv')
    user_filter = client_input()

    average = average_temperature(weather, user_filter)
    maximum = maximum_temperature(weather, user_filter)
    minimum = minimum_temperature(weather, user_filter)

    print("Average Temperature for {}: {:.2f}".format(user_filter, average))
    print("Maximum Temperature for {}: {:.2f}".format(user_filter, maximum))
    print("Minimum Temperature for {}: {:.2f}".format(user_filter, minimum))


if __name__ == "__main__":
    run()
