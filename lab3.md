# Lab 3: Vehicle Fleet Management System

**Course:** CSC 242: Introduction to Computer Science II  
**Topic:** Inheritance and Method Overriding  
**Due:** Submit via GitHub Classroom  

---

## Learning Objectives
By completing this lab, you will:
- Implement inheritance relationships between classes
- Override methods in subclasses to provide specialized behavior
- Work with abstract base classes and concrete implementations
- Apply object-oriented design principles to a real-world problem

---

## Lab Exercise: Vehicle Fleet Management

### Scenario
You're developing a fleet management system for a transportation company. The system needs to track different types of vehicles and calculate their operating costs. All vehicles share common properties (make, model, fuel efficiency), but different vehicle types calculate costs differently.

---

## Part 1: Base Class - `Vehicle`

Create a class `Vehicle` (subclass of `object`) with four methods:

### Constructor: `__init__(make="Generic", model="Vehicle", mpg=25.0)`
- **Parameters:**
  - `make`: String representing the vehicle manufacturer (default: "Generic")
  - `model`: String representing the vehicle model (default: "Vehicle") 
  - `mpg`: Float representing miles per gallon efficiency (default: 25.0)
- **Behavior:** Initialize the vehicle with the provided values

### Method: `changeMPG(new_mpg)`
- **Parameters:** 
  - `new_mpg`: Float representing the new fuel efficiency rating
- **Behavior:** Updates the vehicle's MPG rating

### Method: `tripCost(miles)`
- **Parameters:**
  - `miles`: Float representing distance traveled
- **Returns:** String `"Not Implemented"`
- **Purpose:** This is an abstract method to be overridden by subclasses

### Method: `__repr__()`
- **Returns:** Canonical string representation of the vehicle
- **Format:** `"Vehicle('Make', 'Model', MPG)"`
- **Example:** `"Vehicle('Toyota', 'Camry', 32.50)"`
- **Note:** MPG should be formatted to two decimal places

---

## Part 2: Subclasses

### Class: `ElectricVehicle(Vehicle)`

Electric vehicles have different cost calculations based on electricity rates.

#### Override `tripCost(miles, rate_per_kwh=0.12)`
- **Parameters:**
  - `miles`: Float representing distance traveled
  - `rate_per_kwh`: Float representing cost per kilowatt-hour (default: $0.12)
- **Returns:** Float representing the trip cost
- **Calculation:** 
  - Electric vehicles use approximately 0.3 kWh per mile
  - Cost = miles × 0.3 × rate_per_kwh
- **Example:** 100 miles at $0.12/kWh = 100 × 0.3 × 0.12 = $3.60

### Class: `GasVehicle(Vehicle)`

Gas vehicles calculate costs based on fuel consumption and gas prices.

#### Override `tripCost(miles, gas_price=3.50)`
- **Parameters:**
  - `miles`: Float representing distance traveled  
  - `gas_price`: Float representing price per gallon (default: $3.50)
- **Returns:** Float representing the trip cost
- **Calculation:**
  - Gallons needed = miles ÷ mpg
  - Cost = gallons × gas_price
- **Example:** 100 miles, 25 MPG, $3.50/gal = (100÷25) × 3.50 = $14.00

---

## Implementation Requirements

1. **Inheritance Structure:**
   ```
   Vehicle (base class)
   ├── ElectricVehicle
   └── GasVehicle
   ```

2. **Method Signatures:**
   - Base class methods should match exactly as specified
   - Subclass overrides should handle optional parameters properly
   - All numeric results should be returned as appropriate types (float for costs)

3. **Error Handling:**
   - Assume all inputs are valid (positive numbers, non-empty strings)
   - Focus on correct implementation of inheritance concepts

---

## Testing Your Implementation

Your file should work with code like this:

```python
# Test base Vehicle class
base_vehicle = Vehicle("Ford", "Transit", 20.0)
print(repr(base_vehicle))  # Vehicle('Ford', 'Transit', 20.00)
print(base_vehicle.tripCost(100))  # Not Implemented

# Test ElectricVehicle
tesla = ElectricVehicle("Tesla", "Model 3", 120.0)  # MPG equivalent
print(tesla.tripCost(50))  # Cost for 50 miles
print(tesla.tripCost(50, 0.15))  # Cost with higher electricity rate

# Test GasVehicle  
truck = GasVehicle("Chevrolet", "Silverado", 18.0)
print(truck.tripCost(200))  # Cost for 200 miles
print(truck.tripCost(200, 4.00))  # Cost with higher gas price

# Test inheritance
print(isinstance(tesla, Vehicle))  # True
print(isinstance(truck, Vehicle))  # True
```

---

## Submission Instructions

1. **File Name:** `csc242lab3.py`
2. **Content:** All three classes (Vehicle, ElectricVehicle, GasVehicle)
3. **Submission:** Push to your GitHub Classroom repository

---

