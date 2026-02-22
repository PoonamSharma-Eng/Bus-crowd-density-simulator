def check_bus_density():
    print("--- 🚌 Smart Bus Crowd Monitor ---")
    
    try:
        # User inputs
        total_seats = int(input("Enter total bus capacity: "))
        current_passengers = int(input("Enter current number of passengers: "))
        
        # Logic calculation
        occupancy_rate = (current_passengers / total_seats) * 100
        
        print(f"\nBus is {occupancy_rate:.1f}% full.")
        
        # Density Levels
        if occupancy_rate < 50:
            print("Status: 🟢 LOW DENSITY (Plenty of seats available)")
        elif occupancy_rate <= 90:
            print("Status: 🟡 MEDIUM DENSITY (Standing room only)")
        else:
            print("Status: 🔴 HIGH DENSITY (Do not board - Full capacity)")
            
    except ValueError:
        print("Invalid input! Please enter numbers only.")
    except ZeroDivisionError:
        print("Capacity cannot be zero.")

# Run the function
if __name__ == "__main__":
    check_bus_density()
