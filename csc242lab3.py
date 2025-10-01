"""
CSC 242 Lab 3: Vehicle Fleet Management System
Student Name: ___________________
Collaborators: __________________

Instructions:
Complete the implementation of the three classes below following the
specifications in lab3.md. Make sure to test your code thoroughly!
"""


if __name__ == "__main__":
    """
    Test code to verify your implementation.
    Run this file to test your classes!
    """
    
    print("=== Testing Vehicle Fleet Management System ===\n")
    
    # Test 1: Base Vehicle class
    print("1. Testing Base Vehicle Class:")
    base_vehicle = Vehicle("Ford", "Transit", 20.0)
    print(f"   Created: {repr(base_vehicle)}")
    print(f"   Trip cost: {base_vehicle.tripCost(100)}")
    
    base_vehicle.changeMPG(22.5)
    print(f"   After MPG change: {repr(base_vehicle)}")
    print()
    
    # Test 2: ElectricVehicle class
    print("2. Testing ElectricVehicle Class:")
    tesla = ElectricVehicle("Tesla", "Model 3", 120.0)
    print(f"   Created: {repr(tesla)}")
    print(f"   50-mile trip cost (default rate): ${tesla.tripCost(50):.2f}")
    print(f"   50-mile trip cost (high rate): ${tesla.tripCost(50, 0.20):.2f}")
    print()
    
    # Test 3: GasVehicle class
    print("3. Testing GasVehicle Class:")
    truck = GasVehicle("Chevrolet", "Silverado", 18.0)
    print(f"   Created: {repr(truck)}")
    print(f"   200-mile trip cost (default price): ${truck.tripCost(200):.2f}")
    print(f"   200-mile trip cost (high price): ${truck.tripCost(200, 4.50):.2f}")
    print()
    
    # Test 4: Inheritance verification
    print("4. Testing Inheritance:")
    print(f"   tesla is Vehicle: {isinstance(tesla, Vehicle)}")
    print(f"   truck is Vehicle: {isinstance(truck, Vehicle)}")
    print(f"   tesla is ElectricVehicle: {isinstance(tesla, ElectricVehicle)}")
    print(f"   truck is GasVehicle: {isinstance(truck, GasVehicle)}")
    print()
    
    print("=== Testing Complete ===")
    print("If you see 'Not Implemented' or errors above, check your implementation!")
