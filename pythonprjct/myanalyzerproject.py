import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
ELECTRICITY_RATE=0.030
WATER_RATE=0.002
FILE_NAME="energy_data.csv"
class SmartHomeAnalyzer:
    def __init__(self):#------>its main purpose is to initialize the object's attribute set up its initial state

        # Load existing CSV data
        try:
            self.df = pd.read_csv(FILE_NAME)#---->assign file tod a dataframe
            self.df["Date"] = pd.to_datetime(self.df["Date"]) #--->this function converts txt string,numbers,or other date like object in to standaardized datetime objcts

        except FileNotFoundError:
            # Create sample DataFrame
            data = {
                "Date": [
                    "2026-01-01",
                    "2026-01-02",
                    "2026-01-03",
                    "2026-01-04",
                    "2026-01-05",
                    "2026-01-06",
                    "2026-01-07"
                ],

                "Electricity_kWh": [
                    12, 15, 10, 18, 20, 14, 16
                ],

                "Water_Litres": [
                    400, 450, 380, 500, 550, 420, 460
                ]
            }

            self.df = pd.DataFrame(data)

            self.df["Date"] = pd.to_datetime(
                self.df["Date"]
            

            )
            self.save_data()

     
#************************************************************

    def save_data(self):# function to save data csv file

        self.df.to_csv(FILE_NAME, index=False)
        print("Data saved successfully!")

    def add_consumption(self):

        print("\n--- ADD DAILY CONSUMPTION ---")
        date = input("Enter date (YYYY-MM-DD): ")
        electricity = float(input("Enter electricity consumption (kWh): "))
        water = float(input( "Enter water consumption (litres): "))

        try:

            new_record = pd.DataFrame({

                "Date": [pd.to_datetime(date)],
                "Electricity_kWh": [electricity],
                "Water_Litres": [water]

            })
            '''
            pd.concat() = Combines DataFrames.

            ignore_index=True = Creates fresh row numbers.

            self.df = = Stores the updated table.
            '''

            self.df = pd.concat(
                [self.df, new_record],
                ignore_index=True
            )

            self.save_data()

        except (ValueError, TypeError):

            print("Invalid date. Please use YYYY-MM-DD.")
    # ==========================================
    # STEP 5: DISPLAY ALL RECORDS
    # ==========================================

    def display_records(self):

        print("\n--- CONSUMPTION RECORDS ---")
        print(self.df.to_string(index=False))


    # ==========================================
    # STEP 6: CALCULATE ELECTRICITY BILL
    # ==========================================

    def electricity_bill(self):

        total_units = self.df["Electricity_kWh"].sum()
        bill = total_units * ELECTRICITY_RATE
        print("\n--- ELECTRICITY BILL ---")
        print("Total Units Used in kWh    : ",total_units)
        print("Electricity Rate: ",ELECTRICITY_RATE)
        print("Total Electricity Bill: ",bill)
# ==========================================
    # STEP 7: CALCULATE WATER BILL
    # ==========================================

    def water_bill(self):

        total_water = self.df["Water_Litres"].sum()
        bill = total_water * WATER_RATE
        print("\n--- WATER BILL ---")
        print("Total Water Used in Liters   :  ", total_water)
        print("Water Rate: ",WATER_RATE)
        print("Total Water Bill: ",bill)


    # ==========================================
    # STEP 8: NUMPY STATISTICS
    # ==========================================

    def consumption_statistics(self):

        electricity = self.df[ "Electricity_kWh" ].to_numpy()
        water = self.df["Water_Litres"].to_numpy()
        print("\n--- CONSUMPTION STATISTICS ---")
        print("\nELECTRICITY")
        print("Average:", np.mean(electricity))
        print( "Maximum:",np.max(electricity))
        print("Minimum:", np.min(electricity))
        print("Standard Deviation:",np.std(electricity))
        print("\nWATER")
        print( "Average:", np.mean(water))
        print("Maximum:",np.max(water))
        print("Minimum:",np.min(water))
        print("Standard Deviation:",np.std(water))
    
    # ==========================================
    # STEP 9: FIND HIGHEST CONSUMPTION DAYS
    # ==========================================

    def highest_consumption(self):

        electricity_day = self.df.loc[self.df["Electricity_kWh"].idxmax()]
        water_day = self.df.loc[self.df["Water_Litres"].idxmax()]
        print("\n--- HIGHEST CONSUMPTION DAYS ---")
        print("\nHighest Electricity Consumption")
        print("Date:", electricity_day["Date"])
        print("Units:",electricity_day["Electricity_kWh"])
        print("\nHighest Water Consumption")
        print("Date:", water_day["Date"])
        print("Water:", water_day["Water_Litres"],"Litres")
    # ==========================================
    # STEP 10: MONTHLY REPORT USING PANDAS
    # ==========================================

    def monthly_report(self):

        data = self.df.copy()

        data["Month"] = data["Date"].dt.to_period("M")
        '''
        data["Month"] creates a new column called Month.
        data["Date"] accesses the Date column.
        .dt allows us to work with date and time values.
        .to_period("M") converts each date into a monthly period.
        '''
        report = data.groupby("Month").agg({ "Electricity_kWh": ["sum", "mean"], "Water_Litres": ["sum", "mean"] })

        print("\n--- MONTHLY CONSUMPTION REPORT ---")
        print(report)
        report.to_csv("monthly_report.csv")
        print("\nMonthly report saved!")


    # ==========================================
    # STEP 11: CALCULATE TOTAL UTILITY BILL
    # ==========================================

    def total_bill(self):

        electricity_cost = (self.df["Electricity_kWh"].sum()* ELECTRICITY_RATE)
        water_cost = (self.df["Water_Litres"].sum()* WATER_RATE)
        total = electricity_cost + water_cost

        print("\n--- TOTAL UTILITY BILL ---")
        print("Electricity Cost: ",electricity_cost)
        print( "Water Cost:  ",water_cost)
        print("Total Utility Cost   :", total)


# ==========================================
# STEP 12: ELECTRICITY CONSUMPTION GRAPH
# ==========================================

    def electricity_chart(self):

        plt.figure(figsize=(10, 5))#------>figsize=(10, 5) sets the chart size.

        plt.plot(self.df["Date"],self.df["Electricity_kWh"],marker="o", label="Electricity" )

        plt.title("Daily Electricity Consumption")

        plt.xlabel("Date")

        plt.ylabel("Electricity (kWh)")

        plt.legend()#-------->It shows the name of the line as Electricity.

        plt.grid(True)#--->Adds grid lines to the chart and Makes it easier to read the values.

        plt.xticks(rotation=45)#--->Rotates the date labels by 45 degrees and Prevents the dates from overlapping.

        plt.tight_layout()#---->Adjusts the spacing of the chart and Makes sure labels and titles fit properly

        plt.show()
# ==========================================
# STEP 13: WATER CONSUMPTION GRAPH
# ==========================================

    def water_chart(self):

        plt.figure(figsize=(10, 5))
        plt.bar(self.df["Date"].dt.strftime("%d-%m-%Y"),self.df["Water_Litres"])
        plt.title("Daily Water Consumption")
        plt.xlabel("Date")
        plt.ylabel("Water (Litres)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

# ==========================================
# STEP 14: COMBINED CONSUMPTION ANALYSIS
# ==========================================

    def consumption_comparison(self):

        electricity_average = self.df["Electricity_kWh"].mean()
        water_average = self.df["Water_Litres"].mean()
        categories = ["Electricity (kWh)","Water (Litres)"]
        averages = [ electricity_average, water_average]

        plt.figure(figsize=(8, 5))
        plt.bar(categories, averages,color=["yellow","blue"])
        plt.title("Average Daily Resource Consumption")
        plt.ylabel("Average Usage")
        plt.tight_layout()
        plt.show()



# ==========================================
# STEP 15: MAIN MENU FUNCTION
# ==========================================

def main():

    analyzer = SmartHomeAnalyzer()

    while True:

        print("\n================================")
        print(" SMART HOME ENERGY & WATER ANALYZER ")
        print("================================")

        print("1. Add Daily Consumption")
        print("2. Display All Records")
        print("3. Electricity Bill")
        print("4. Water Bill")
        print("5. Consumption Statistics")
        print("6. Highest Consumption Days")
        print("7. Monthly Report")
        print("8. Total Utility Bill")
        print("9. Electricity Chart")
        print("10. Water Chart")
        print("11. Consumption Comparison Chart")
        print("12. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            analyzer.add_consumption()

        elif choice == "2":

            analyzer.display_records()

        elif choice == "3":

            analyzer.electricity_bill()

        elif choice == "4":

            analyzer.water_bill()

        elif choice == "5":

            analyzer.consumption_statistics()

        elif choice == "6":

            analyzer.highest_consumption()

        elif choice == "7":

            analyzer.monthly_report()

        elif choice == "8":

            analyzer.total_bill()

        elif choice == "9":

            analyzer.electricity_chart()

        elif choice == "10":

            analyzer.water_chart()

        elif choice == "11":

            analyzer.consumption_comparison()

        elif choice == "12":

            print("Thank you for using Smart Home Analyzer!")

            break

        else:

            print("Invalid choice! Please try again.")



if __name__ == "__main__":

    main()