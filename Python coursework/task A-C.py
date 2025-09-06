from graphics import *


class HistogramApp:
    def __init__(self, traffic_data, date):  
        """
        Initializes the histogram application with the traffic data and selected date.
        """
        self.traffic_data = traffic_data
        self.date = date
        self.width = 1000
        self.height = 500
        self.colours = ["Black", "Yellow"]  # Colors for bars

    def setup_window(self):
        """
        Sets up the graphics window and canvas for the histogram.
        """
        self.window = GraphWin("Histogram", self.width, self.height)  # Creating the window

        # Setting up the title for the histogram
        title = Text(Point(self.width // 2, 35), f"Histogram of vehicle frequency per hour {self.date}")
        title.draw(self.window)
        title.setSize(12)
        title.setStyle("bold")

    def draw_histogram(self):
        """
        Draws the histogram with axes, labels, and bars.
        """
        # Draw the x-axis
        x_axis = Line(Point(60, self.height - 75), Point(self.width - 60, self.height - 75))
        x_axis.draw(self.window)
        x_axis_name = Text(Point(self.width // 2, self.height - 30), "Hours 00:00 to 24:00")
        x_axis_name.draw(self.window)
        x_axis_name.setSize(13)
        x_axis_name.setStyle("bold")

        # Adding x-axis labels
        bar_space = (self.width - 110) / 24  # Calculating the gap between hour labels
        for hour in range(24):
            x_label = Text(Point(bar_space * hour + 75, self.height - 62), f"{hour:02}")
            x_label.setSize(9)
            x_label.draw(self.window)

        # Find the highest volume for normalization
        highest_volume = max(max(data) for data in self.traffic_data.values())

        # Draw bars for each junction
        junctions = list(self.traffic_data.keys())
        junction_number = 0
        for junction in junctions:
            data = self.traffic_data[junction]
            width = 14

            for i in range(len(data)):
                # Calculate bar coordinates
                x1 = 50 + ((i * 37) + (11 + junction_number * 14))  # Offset for different junctions
                x2 = x1 + width
                y1 = self.height - 75
                y2 = self.height - 75 - (data[i] / highest_volume) * 250

                # Draw the bar
                bar = Rectangle(Point(x1, y1), Point(x2, y2))
                bar.setFill(self.colours[junction_number])
                bar.draw(self.window)

                # Draw the bar label
                bar_label = Text(Point((x1 + x2) / 2, y2 - 5), f"{data[i]}")
                bar_label.setSize(7)
                bar_label.setFill(self.colours[junction_number])
                bar_label.setStyle("bold")
                bar_label.draw(self.window)

            junction_number += 1

    def add_legend(self):
        """
        Adds a legend to the histogram to indicate which bar corresponds to which junction.
        """
        legend_size = 15

        # Legend for the first junction
        legend1 = Rectangle(Point(65, 65), Point(65 + legend_size, 65 - legend_size))
        legend1.setFill(self.colours[0])
        legend1.draw(self.window)
        legend_label1 = Text(Point(175, 60), "Elm Avenue/Rabbit Road")
        legend_label1.draw(self.window)

        # Legend for the second junction
        legend2 = Rectangle(Point(65, 85), Point(65 + legend_size, 85 - legend_size))
        legend2.setFill(self.colours[1])
        legend2.draw(self.window)
        legend_label2 = Text(Point(175, 80), "Hanley Highway/Westway")
        legend_label2.draw(self.window)

    def run(self):
        """
        Runs the graphics loop to display the histogram.
        """
        self.setup_window()
        self.draw_histogram()
        self.add_legend()

        try:
            self.window.getMouse()  # Wait for user interaction
        except GraphicsError:
            # Handle window closure gracefully
            print("Window closed.")
        finally:
            self.window.close()  # Ensure the window is closed properly


class MultiCSVProcessor:
    def _init_(self):
        self.current_data = None

    def getting_date(self):
        try:
            day = int(input("Enter date (1-31): "))
            if not (1 <= day <= 31):
                print("Out of range, values must be in the range 1 to 31")
                return None

            month = int(input("Enter month (1-12): "))
            if not (1 <= month <= 12):
                print("Out of range, values must be in the range 1 to 12")
                return None

            year = int(input("Enter year (2000-2024): "))
            if not (2000 <= year <= 2024):
                print("Out of range, values must be in the range 2000 to 2024")
                return None

            return f"traffic_data{day:02d}{month:02d}{year:04d}.csv"

        except ValueError:
            print("Invalid input, please enter an integer.")

            return None
        
    # Function to validate whether user want to continue this program
    def validate_continue_input(self):
        """
        Prompts the user to decide whether to load another dataset:
        - Validates "Y" or "N" input
        """
        while True:
            choice = input("Do you want to process another dataset? (Y/N): ").strip().upper() #Removing white space and converting the input into upper case
            if choice in ("Y", "N"):
                return choice
            else:
                print("Please enter Y or N")#Handling invalid inputs


    def file_details(self,file_name):
        #TASK B

        #giving empty lists to assign as column names

        header_names= []
        junction_name= []
        date= []
        time_of_day= []
        travel_direction_in= []
        travel_direction_out= []
        weather_conditions= []
        junction_speed_limit= []
        vehicle_speed= []
        vehicle_type= []
        electric_hybrid= []
        outcomes= []

        traffic_data = {}

        
        try:
            
            with open(file_name, "r") as file:
                file_content= file.readlines() #reading line by line and giving to a list.
                
                header= file_content[0].strip() #accessing the column names of the csv file.
                
                for line in file_content[1:]: #starting with 1st since to access the column data. 
                    columns= line.strip().split(',')

                    #assigning column names of the csv file for created variables to retreive data.
                    junction_name.append(columns[0])
                    date.append(columns[1])
                    time_of_day.append(columns[2])
                    travel_direction_in.append(columns[3])
                    travel_direction_out.append(columns[4])
                    weather_conditions.append(columns[5])
                    junction_speed_limit.append(columns[6])
                    vehicle_speed.append(columns[7])
                    vehicle_type.append(columns[8])
                    electric_hybrid.append(columns[9])

                
                #getting the name of the selected file.
                outcomes.append(f"The name of the selected CSV file: {file_name}")
                    

                #finding the total number of vehicles passing through all junctions for the selected date.
                tot_vehicles= len(vehicle_type)
                #print(f"Total number of vehicles passing through: {tot_vehicles}")
                outcomes.append(f"Total number of vehicles passing through: {tot_vehicles}")
                

                #finding the total number of trucks passing through all junctions for the selected date.
                number_of_trucks= vehicle_type.count("Truck")
                #print(f"The number of trucks passing through all junctions: {number_of_trucks}")
                outcomes.append(f"The number of trucks passing through all junctions: {number_of_trucks}")


                #finding the total number of electric vehicles passing through all junctions for the selected date.
                total_electric_vehicles= electric_hybrid.count("True")
                #print(f"The total number of electric vehicles passing through all junctons: {total_electric_vehicles}")
                outcomes.append(f"The total number of electric vehicles passing through all junctons: {total_electric_vehicles}")


                #finding the number of two wheeled vehicles through all junctions for the date (bikes, motorbike, scooters).
                motorcycle= vehicle_type.count("Motorcycle")
                bicycle= vehicle_type.count("Bicycle")
                scooter= vehicle_type.count("Scooter")
                total_two_wheeled= motorcycle+ bicycle+ scooter
                #print(f"The number of two wheeled vehicles passing through all junctons: {total_two_wheeled}")
                outcomes.append(f"The number of two wheeled vehicles passing through all junctons: {total_two_wheeled}")
                

                #finding the total number of busses leaving Elm Avenue/Rabbit Road junction heading north.
                count= 0
                for v_type, junc_name, travel_direct_in in zip(vehicle_type, junction_name, travel_direction_in):
                    if v_type== 'Buss' and junc_name== 'Elm Avenue/Rabbit Road' and travel_direct_in== 'N':
                        count+= 1
                #print(f"The total number of busses leaving Elm Avenue/Rabbit Road junction heading north: {count}")
                outcomes.append(f"The total number of busses leaving Elm Avenue/Rabbit Road junction heading north: {count}")

                
                #finding the total number of vehicles passing through both junctions without turning left or right.
                tot_without_turning= 0
                for right, left in zip(travel_direction_in, travel_direction_out):
                    if right== left:
                        tot_without_turning+= 1
                #print(f"The total number of vehicles passing through both junctions without turning left or right: {tot_without_turning}")
                outcomes.append(f"The total number of vehicles passing through both junctions without turning left or right: {tot_without_turning}")

                
                #finding the percentage of all vehicles recorded that are trucks for the selected date (rounded to an integer).
                percentage_of_trucks= round((number_of_trucks/len(vehicle_type))*100)
                #print(f"The percentage of all vehicles recorded that are Trucks for the selected date: {percentage_of_trucks}%")
                outcomes.append(f"The percentage of all vehicles recorded that are Trucks for the selected date: {percentage_of_trucks}%")

                
                #finding the average number bicycles per hour for the selected date (rounded to an integer).
                avg_bikes_hour= round(bicycle/24)
                #print(f"The average number bicycles per hour for the selected date: {avg_bikes_hour}")
                outcomes.append(f"The average number bicycles per hour for the selected date: {avg_bikes_hour}")

                
                #finding the total number of vehicles recorded as over the speed limit for the selected date.
                tot_over_speed= 0 
                for limit, speed in zip(junction_speed_limit, vehicle_speed):
                    if limit<speed:
                        tot_over_speed+= 1
                #print(f"The total number of vehicles recorded as over the speed limit for the selected date: {tot_over_speed}")
                outcomes.append(f"The total number of vehicles recorded as over the speed limit for the selected date: {tot_over_speed}")
                

                #finding the the total number of vehicles recorded through only Elm Avenue/Rabbit Road junction for the selected date.
                tot_vehicles_elm_avenue= junction_name.count("Elm Avenue/Rabbit Road")
                #print(f"The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction for the selected date: {tot_vehicles_elm_avenue}")
                outcomes.append(f"The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction for the selected date: {tot_vehicles_elm_avenue}")

                
                #finding the total number of vehicles recorded through only Hanley Highway/Westway junction for the selected date.
                tot_vehicles_han_west= junction_name.count("Hanley Highway/Westway")
                #print(f"The total number of vehicles recorded through only Hanley Highway/Westway Road junction for the selected date: {tot_vehicles_han_west}")
                outcomes.append(f"The total number of vehicles recorded through only Hanley Highway/Westway Road junction for the selected date: {tot_vehicles_han_west}")

                
                #finding the percentage of vehicles through Elm Avenue/Rabbit Road that are scooters (rounded to integer).
                tot_elm_scooters= 0
                for junction, scooty in zip(junction_name, vehicle_type):
                    if junction== "Elm Avenue/Rabbit Road" and scooty== "Scooter":
                        tot_elm_scooters+= 1
                        percentage_elm_scooter= round((tot_elm_scooters/scooter)*100)
                #print(f"The percentage of vehicles through Elm Avenue/Rabbit Road that are scooters: {percentage_elm_scooter}%")
                outcomes.append(f"The percentage of vehicles through Elm Avenue/Rabbit Road that are scooters: {percentage_elm_scooter}%")
                # Initialize an empty dictionary to store traffic data


                # Loop through each vehicle entry and update traffic data for each junction and hour
                for junction, time in zip(junction_name, time_of_day):
                    # Extract the hour from the time (assuming time is in HH:MM:SS format)
                    hour = int(time.split(":")[0])  # Get the hour part from the time string
                    
                    # Initialize the junction in the dictionary if it doesn't exist
                    if junction not in traffic_data:
                        traffic_data[junction] = [0] * 24  # Initialize an array of 24 hours, with 0 vehicles for each hour

                    # Increment the vehicle count for the respective hour of the junction
                    traffic_data[junction][hour] += 1


                #finding the number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway.
                hours= []
                minutes= []
                seconds= []
                for time in time_of_day:
                    h, m, s= map(int, time.split(":"))
                    hours.append(h)
                    minutes.append(m)
                    seconds.append(s)

                vehicle_count= [0]*24
                
                for i in hours:
                    if (junction_name[i] == "Hanley Highway/Westway"):
                        vehicle_count[i]+= 1

                peak_hour_vehicles= max(vehicle_count)
                #print(f"The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway: {peak_hour_vehicles}")
                outcomes.append(f"The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway: {peak_hour_vehicles}")


                #The time or times of the peak (busiest) traﬃc hour (or hours) on Hanley Highway/Westway.
                busy_hours= None
                max_count= 0
                for i in hours:
                    count= hours.count(i)
                    if count> max_count:
                        max_count= count
                        busy_hours= i
                #print(f"The time or times of the peak (busiest) traﬃc hour (or hours) on Hanley Highway/Westway: between {busy_hours}:00 and {busy_hours+1}:00")
                outcomes.append(f"The time or times of the peak (busiest) traﬃc hour (or hours) on Hanley Highway/Westway: between {busy_hours}:00 and {busy_hours+1}:00")
                

            #Finding the total number of hours of rain on the selected date.
                rain_count= weather_conditions.count("Heavy Rain")
                #print(f"The total number of hours of rain on the selected date: {rain_count} hours")
                outcomes.append(f"The total number of hours of rain on the selected date: {rain_count} hours")

                return outcomes,traffic_data

        except FileNotFoundError:
            print(f"No such file called {file_name}")


    def process_files(self):
        while True:
            file_name = self.getting_date()
            outcomes,traffic_data = self.file_details(file_name)
            date = file_name.split('.')[0][11:]  # Extract date from file name

            if traffic_data:
                print("\n--- Traffic Data Outcomes ---")
            for outcome in outcomes:
                print(outcome)

            if traffic_data:
                histogram = HistogramApp(traffic_data, date)
                histogram.run()  # Show histogram

            # Continue or Exit
            if self.validate_continue_input() == "N":
                print("Exiting program. Goodbye!")
                break
        
        return date,traffic_data

if __name__ == "__main__":
    processor = MultiCSVProcessor()
    processor.process_files()
    
