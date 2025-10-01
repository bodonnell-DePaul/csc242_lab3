# CSC 242 Lab 3: Vehicle Fleet Management System

This repository contains Lab 3 for CSC 242: Introduction to Computer Science II, focusing on **inheritance and method overriding** concepts in Python.

## 📚 Learning Objectives

Students will learn to:
- Implement inheritance relationships between classes
- Override methods in subclasses to provide specialized behavior  
- Work with abstract base classes and concrete implementations
- Apply object-oriented design principles to real-world problems

## 🚗 Assignment Overview

Create a vehicle fleet management system with three classes:

1. **`Vehicle`** (base class) - Generic vehicle with make, model, MPG
2. **`ElectricVehicle`** (subclass) - Electric vehicles with kWh-based cost calculation
3. **`GasVehicle`** (subclass) - Gas vehicles with fuel-based cost calculation

## 📁 Repository Structure

```
├── lab3.md                    # Complete lab instructions
├── csc242lab3.py             # Student template file (implement here)
├── csc242lab3_solution.py    # Complete solution (instructor reference)
├── test_lab3.py              # Comprehensive test suite
├── README.md                 # This file
└── .github/workflows/test.yml # Automated testing workflow
```

## 🚀 Getting Started

1. **Read the instructions**: Review `lab3.md` for complete requirements
2. **Implement your solution**: Edit `csc242lab3.py` following the TODO comments
3. **Test your work**: Run the built-in tests to verify functionality
4. **Submit**: Push your completed `csc242lab3.py` to GitHub Classroom

## 🧪 Testing Your Solution

### Method 1: Built-in Test Code
```bash
python csc242lab3.py
```
This runs the test code at the bottom of your file.

### Method 2: Comprehensive Unit Tests
```bash
# Run all tests
python -m unittest test_lab3.py -v

# Run specific test classes
python -m unittest test_lab3.TestVehicle -v
python -m unittest test_lab3.TestElectricVehicle -v
python -m unittest test_lab3.TestGasVehicle -v
```

### Method 3: Quick Verification
```python
# Test in Python interpreter
from csc242lab3 import Vehicle, ElectricVehicle, GasVehicle

# Create vehicles
tesla = ElectricVehicle("Tesla", "Model 3", 120.0)
truck = GasVehicle("Ford", "F-150", 20.0)

# Test functionality
print(repr(tesla))  # Should show Vehicle representation
print(f"${tesla.tripCost(100):.2f}")  # Should calculate electric cost
print(f"${truck.tripCost(100):.2f}")  # Should calculate gas cost
```

## ✅ Test Coverage

The test suite includes **60+ test cases** covering:

### Base Vehicle Class (10 tests)
- Constructor with default/custom parameters
- `changeMPG()` method functionality
- `tripCost()` returns "Not Implemented"  
- `__repr__()` formatting (including MPG decimal places)
- Inheritance from `object`

### ElectricVehicle Class (12 tests)
- Inheritance from Vehicle
- Constructor inheritance
- Method inheritance (`changeMPG`, `__repr__`)
- `tripCost()` calculation (miles × 0.3 × rate_per_kwh)
- Default and custom electricity rates
- Various distances and parameter types

### GasVehicle Class (12 tests)
- Inheritance from Vehicle
- Constructor inheritance  
- Method inheritance (`changeMPG`, `__repr__`)
- `tripCost()` calculation ((miles ÷ mpg) × gas_price)
- Default and custom gas prices
- Various distances, MPG values, and parameter types

### Inheritance & Polymorphism (6 tests)
- `isinstance()` relationships
- Polymorphic `tripCost()` behavior
- Method resolution order
- Type checking across class hierarchy

### Integration Tests (8+ tests)
- Fleet management scenarios
- Mixed vehicle type operations
- Cost comparison across vehicle types
- Real-world usage patterns

## 📊 Expected Results

When working correctly, your solution should produce output like:

```
=== Testing Vehicle Fleet Management System ===

1. Testing Base Vehicle Class:
   Created: Vehicle('Ford', 'Transit', 20.00)
   Trip cost: Not Implemented
   After MPG change: Vehicle('Ford', 'Transit', 22.50)

2. Testing ElectricVehicle Class:
   Created: Vehicle('Tesla', 'Model 3', 120.00)
   50-mile trip cost (default rate): $1.80
   50-mile trip cost (high rate): $3.00

3. Testing GasVehicle Class:
   Created: Vehicle('Chevrolet', 'Silverado', 18.00)
   200-mile trip cost (default price): $38.89
   200-mile trip cost (high price): $50.00

4. Testing Inheritance:
   tesla is Vehicle: True
   truck is Vehicle: True
   tesla is ElectricVehicle: True  
   truck is GasVehicle: True
```

## 🎯 Grading Rubric

| Component | Points | Criteria |
|-----------|--------|----------|
| **Vehicle Class** | 3 | Constructor, changeMPG, tripCost, __repr__ |
| **ElectricVehicle Class** | 3 | Proper inheritance, correct tripCost override |
| **GasVehicle Class** | 3 | Proper inheritance, correct tripCost override |  
| **Code Quality** | 1 | Clean code, proper naming, documentation |
| **Total** | **10** | |

## 💡 Implementation Tips

1. **Start with the base class** - Get `Vehicle` working before subclasses
2. **Test incrementally** - Verify each method as you implement it
3. **Pay attention to inheritance** - Subclasses should reuse base class functionality
4. **Format output carefully** - Match exact format requirements (especially `__repr__`)
5. **Handle type conversion** - Ensure numeric parameters work as expected

## 🔧 Common Issues & Solutions

### Issue: "Not Implemented" still showing
**Solution**: Make sure your subclasses override the `tripCost()` method correctly.

### Issue: `__repr__` format is wrong
**Solution**: Check MPG formatting - should be exactly 2 decimal places (`{mpg:.2f}`).

### Issue: Inheritance not working
**Solution**: Ensure proper class definitions: `class ElectricVehicle(Vehicle):`

### Issue: Test failures
**Solution**: Run individual test classes to isolate issues:
```bash
python -m unittest test_lab3.TestVehicle.test_repr_method_formatting -v
```

## 📚 Additional Resources

- [Python Classes Documentation](https://docs.python.org/3/tutorial/classes.html)
- [Python Inheritance Tutorial](https://docs.python.org/3/tutorial/classes.html#inheritance)
- Course textbook Chapter 8: Object-Oriented Programming
- Office hours for individual assistance

## 🤝 Academic Integrity

- Collaboration allowed with up to 2 other students (must be identified)
- Include collaborator names at the top of your `csc242lab3.py` file
- See course Academic Integrity Pledge for complete details

---

**Good luck with your vehicle fleet management system!** 🚗⚡🛻

If you have questions, please visit office hours or post on the course discussion board.
