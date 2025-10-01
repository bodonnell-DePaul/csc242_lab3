"""
CSC 242 Lab 3: Vehicle Fleet Management System - Test Suite
Testing Framework: Python unittest

This test suite provides comprehensive testing for the Vehicle, ElectricVehicle,
and GasVehicle classes to verify correct implementation of inheritance and
method overriding concepts.

Usage:
    python -m unittest test_lab3.py -v
    python -m unittest test_lab3.TestVehicle -v
    python -m unittest test_lab3.TestElectricVehicle -v
    python -m unittest test_lab3.TestGasVehicle -v
"""

import unittest
import sys
import os

# Add the current directory to the path to import student solution
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from csc242lab3_solution import Vehicle, ElectricVehicle, GasVehicle
except ImportError:
    try:
        from csc242lab3 import Vehicle, ElectricVehicle, GasVehicle
    except ImportError:
        print("ERROR: Could not import Vehicle classes. Make sure csc242lab3.py or csc242lab3_solution.py exists.")
        sys.exit(1)


class TestVehicle(unittest.TestCase):
    """Test cases for the base Vehicle class."""
    
    def test_init_default_values(self):
        """Test Vehicle initialization with default values."""
        vehicle = Vehicle()
        self.assertEqual(vehicle.make, "Generic")
        self.assertEqual(vehicle.model, "Vehicle")
        self.assertEqual(vehicle.mpg, 25.0)
        self.assertIsInstance(vehicle.mpg, float)
    
    def test_init_with_all_parameters(self):
        """Test Vehicle initialization with all parameters provided."""
        vehicle = Vehicle("Toyota", "Camry", 32.5)
        self.assertEqual(vehicle.make, "Toyota")
        self.assertEqual(vehicle.model, "Camry")
        self.assertEqual(vehicle.mpg, 32.5)
        self.assertIsInstance(vehicle.mpg, float)
    
    def test_init_partial_parameters(self):
        """Test Vehicle initialization with partial parameters."""
        vehicle = Vehicle("Ford", "Transit")
        self.assertEqual(vehicle.make, "Ford")
        self.assertEqual(vehicle.model, "Transit")
        self.assertEqual(vehicle.mpg, 25.0)  # Default value
    
    def test_changeMPG_method(self):
        """Test the changeMPG method."""
        vehicle = Vehicle("Honda", "Civic", 30.0)
        original_mpg = vehicle.mpg
        
        # Change MPG with float
        vehicle.changeMPG(35.5)
        self.assertEqual(vehicle.mpg, 35.5)
        self.assertNotEqual(vehicle.mpg, original_mpg)
        
        # Change MPG with integer (should convert to float)
        vehicle.changeMPG(40)
        self.assertEqual(vehicle.mpg, 40.0)
        self.assertIsInstance(vehicle.mpg, float)
    
    def test_tripCost_returns_not_implemented(self):
        """Test that base Vehicle tripCost returns 'Not Implemented'."""
        vehicle = Vehicle()
        result = vehicle.tripCost(100)
        self.assertEqual(result, "Not Implemented")
        self.assertIsInstance(result, str)
    
    def test_repr_method_formatting(self):
        """Test __repr__ method formatting."""
        vehicle = Vehicle("Tesla", "Model 3", 120.0)
        expected = "Vehicle('Tesla', 'Model 3', 120.00)"
        self.assertEqual(repr(vehicle), expected)
        
        # Test with default values
        default_vehicle = Vehicle()
        expected_default = "Vehicle('Generic', 'Vehicle', 25.00)"
        self.assertEqual(repr(default_vehicle), expected_default)
    
    def test_repr_mpg_formatting(self):
        """Test that __repr__ formats MPG to exactly 2 decimal places."""
        # Test various MPG values
        test_cases = [
            (25, "25.00"),
            (32.5, "32.50"),
            (18.75, "18.75"),
            (100, "100.00")
        ]
        
        for mpg_value, expected_format in test_cases:
            vehicle = Vehicle("Test", "Car", mpg_value)
            repr_str = repr(vehicle)
            self.assertIn(expected_format, repr_str)
    
    def test_inheritance_from_object(self):
        """Test that Vehicle inherits from object."""
        vehicle = Vehicle()
        self.assertIsInstance(vehicle, object)


class TestElectricVehicle(unittest.TestCase):
    """Test cases for the ElectricVehicle subclass."""
    
    def test_inheritance_from_vehicle(self):
        """Test that ElectricVehicle inherits from Vehicle."""
        ev = ElectricVehicle()
        self.assertIsInstance(ev, Vehicle)
        self.assertIsInstance(ev, ElectricVehicle)
        self.assertIsInstance(ev, object)
    
    def test_init_inherits_vehicle_behavior(self):
        """Test that ElectricVehicle constructor behaves like Vehicle."""
        # Default values
        ev = ElectricVehicle()
        self.assertEqual(ev.make, "Generic")
        self.assertEqual(ev.model, "Vehicle")
        self.assertEqual(ev.mpg, 25.0)
        
        # Custom values
        ev_custom = ElectricVehicle("Tesla", "Model S", 110.0)
        self.assertEqual(ev_custom.make, "Tesla")
        self.assertEqual(ev_custom.model, "Model S")
        self.assertEqual(ev_custom.mpg, 110.0)
    
    def test_changeMPG_inherited(self):
        """Test that ElectricVehicle inherits changeMPG method."""
        ev = ElectricVehicle("Nissan", "Leaf", 100.0)
        ev.changeMPG(115.5)
        self.assertEqual(ev.mpg, 115.5)
    
    def test_repr_inherited(self):
        """Test that ElectricVehicle inherits __repr__ method."""
        ev = ElectricVehicle("Tesla", "Model 3", 120.0)
        expected = "Vehicle('Tesla', 'Model 3', 120.00)"
        self.assertEqual(repr(ev), expected)
    
    def test_tripCost_basic_calculation(self):
        """Test basic tripCost calculation for electric vehicles."""
        ev = ElectricVehicle("Tesla", "Model 3", 120.0)
        
        # Test with default rate (0.12 per kWh)
        # 100 miles * 0.3 kWh/mile * $0.12/kWh = $3.60
        cost = ev.tripCost(100)
        expected = 100 * 0.3 * 0.12
        self.assertAlmostEqual(cost, expected, places=6)
        self.assertIsInstance(cost, float)
    
    def test_tripCost_custom_rate(self):
        """Test tripCost with custom electricity rate."""
        ev = ElectricVehicle("BMW", "i3", 115.0)
        
        # Test with custom rate
        miles = 50
        rate = 0.20
        cost = ev.tripCost(miles, rate)
        expected = miles * 0.3 * rate
        self.assertAlmostEqual(cost, expected, places=6)
    
    def test_tripCost_various_distances(self):
        """Test tripCost with various distances."""
        ev = ElectricVehicle("Tesla", "Model Y", 125.0)
        rate = 0.15
        
        test_distances = [0, 1, 10, 100, 250, 1000]
        for distance in test_distances:
            cost = ev.tripCost(distance, rate)
            expected = distance * 0.3 * rate
            self.assertAlmostEqual(cost, expected, places=6)
    
    def test_tripCost_parameter_types(self):
        """Test tripCost with different parameter types."""
        ev = ElectricVehicle("Test", "EV", 100.0)
        
        # Test with integer miles
        cost1 = ev.tripCost(100, 0.12)
        # Test with float miles  
        cost2 = ev.tripCost(100.0, 0.12)
        self.assertAlmostEqual(cost1, cost2, places=6)
        
        # Test with string rate (should convert)
        cost3 = ev.tripCost(100, "0.12")
        self.assertAlmostEqual(cost1, cost3, places=6)


class TestGasVehicle(unittest.TestCase):
    """Test cases for the GasVehicle subclass."""
    
    def test_inheritance_from_vehicle(self):
        """Test that GasVehicle inherits from Vehicle."""
        gv = GasVehicle()
        self.assertIsInstance(gv, Vehicle)
        self.assertIsInstance(gv, GasVehicle)
        self.assertIsInstance(gv, object)
    
    def test_init_inherits_vehicle_behavior(self):
        """Test that GasVehicle constructor behaves like Vehicle."""
        # Default values
        gv = GasVehicle()
        self.assertEqual(gv.make, "Generic")
        self.assertEqual(gv.model, "Vehicle")
        self.assertEqual(gv.mpg, 25.0)
        
        # Custom values
        gv_custom = GasVehicle("Ford", "F-150", 20.0)
        self.assertEqual(gv_custom.make, "Ford")
        self.assertEqual(gv_custom.model, "F-150")
        self.assertEqual(gv_custom.mpg, 20.0)
    
    def test_changeMPG_inherited(self):
        """Test that GasVehicle inherits changeMPG method."""
        gv = GasVehicle("Honda", "Civic", 30.0)
        gv.changeMPG(35.0)
        self.assertEqual(gv.mpg, 35.0)
    
    def test_repr_inherited(self):
        """Test that GasVehicle inherits __repr__ method."""
        gv = GasVehicle("Toyota", "Prius", 50.0)
        expected = "Vehicle('Toyota', 'Prius', 50.00)"
        self.assertEqual(repr(gv), expected)
    
    def test_tripCost_basic_calculation(self):
        """Test basic tripCost calculation for gas vehicles."""
        gv = GasVehicle("Honda", "Civic", 30.0)
        
        # Test with default gas price ($3.50 per gallon)
        # 150 miles / 30 mpg * $3.50/gallon = $17.50
        cost = gv.tripCost(150)
        expected = (150 / 30.0) * 3.50
        self.assertAlmostEqual(cost, expected, places=6)
        self.assertIsInstance(cost, float)
    
    def test_tripCost_custom_gas_price(self):
        """Test tripCost with custom gas price."""
        gv = GasVehicle("Ford", "Truck", 18.0)
        
        # Test with custom gas price
        miles = 180
        gas_price = 4.25
        cost = gv.tripCost(miles, gas_price)
        expected = (miles / 18.0) * gas_price
        self.assertAlmostEqual(cost, expected, places=6)
    
    def test_tripCost_various_distances_and_mpg(self):
        """Test tripCost with various distances and MPG values."""
        test_cases = [
            (100, 25.0, 3.50),  # (miles, mpg, gas_price)
            (200, 30.0, 3.00),
            (50, 40.0, 4.00),
            (300, 15.0, 3.75)
        ]
        
        for miles, mpg, gas_price in test_cases:
            gv = GasVehicle("Test", "Vehicle", mpg)
            cost = gv.tripCost(miles, gas_price)
            expected = (miles / mpg) * gas_price
            self.assertAlmostEqual(cost, expected, places=6)
    
    def test_tripCost_zero_miles(self):
        """Test tripCost with zero miles."""
        gv = GasVehicle("Test", "Car", 25.0)
        cost = gv.tripCost(0)
        self.assertEqual(cost, 0.0)
    
    def test_tripCost_parameter_types(self):
        """Test tripCost with different parameter types."""
        gv = GasVehicle("Test", "Vehicle", 25.0)
        
        # Test with integer values
        cost1 = gv.tripCost(100, 4)
        # Test with float values
        cost2 = gv.tripCost(100.0, 4.0)
        self.assertAlmostEqual(cost1, cost2, places=6)


class TestInheritanceAndPolymorphism(unittest.TestCase):
    """Test cases for inheritance relationships and polymorphic behavior."""
    
    def test_isinstance_relationships(self):
        """Test isinstance relationships between classes."""
        base = Vehicle("Generic", "Base", 25.0)
        electric = ElectricVehicle("Tesla", "Model 3", 120.0)
        gas = GasVehicle("Ford", "Truck", 20.0)
        
        # All should be instances of Vehicle and object
        for vehicle in [base, electric, gas]:
            self.assertIsInstance(vehicle, Vehicle)
            self.assertIsInstance(vehicle, object)
        
        # Specific inheritance checks
        self.assertIsInstance(electric, ElectricVehicle)
        self.assertNotIsInstance(electric, GasVehicle)
        
        self.assertIsInstance(gas, GasVehicle)
        self.assertNotIsInstance(gas, ElectricVehicle)
        
        self.assertNotIsInstance(base, ElectricVehicle)
        self.assertNotIsInstance(base, GasVehicle)
    
    def test_polymorphic_tripCost_behavior(self):
        """Test polymorphic behavior of tripCost method."""
        vehicles = [
            Vehicle("Base", "Vehicle", 25.0),
            ElectricVehicle("Tesla", "Model 3", 120.0),
            GasVehicle("Honda", "Civic", 30.0)
        ]
        
        # Call tripCost on each vehicle
        results = []
        for vehicle in vehicles:
            result = vehicle.tripCost(100)
            results.append(result)
        
        # Verify different behaviors
        self.assertEqual(results[0], "Not Implemented")  # Base Vehicle
        self.assertIsInstance(results[1], float)  # ElectricVehicle
        self.assertIsInstance(results[2], float)  # GasVehicle
        
        # Verify calculations are different
        self.assertNotEqual(results[1], results[2])
    
    def test_method_resolution_order(self):
        """Test that method resolution order works correctly."""
        # Create instances
        electric = ElectricVehicle("BMW", "i3", 115.0)
        gas = GasVehicle("Toyota", "RAV4", 28.0)
        
        # Both should have changeMPG method from Vehicle
        self.assertTrue(hasattr(electric, 'changeMPG'))
        self.assertTrue(hasattr(gas, 'changeMPG'))
        
        # Both should have their own tripCost implementation
        self.assertNotEqual(electric.tripCost(100), "Not Implemented")
        self.assertNotEqual(gas.tripCost(100), "Not Implemented")
        
        # Verify __repr__ comes from Vehicle
        electric_repr = repr(electric)
        gas_repr = repr(gas)
        self.assertTrue(electric_repr.startswith("Vehicle("))
        self.assertTrue(gas_repr.startswith("Vehicle("))


class TestIntegration(unittest.TestCase):
    """Integration tests demonstrating complete system functionality."""
    
    def test_fleet_management_scenario(self):
        """Test a complete fleet management scenario."""
        # Create a mixed fleet
        fleet = [
            Vehicle("Generic", "Base", 25.0),
            ElectricVehicle("Tesla", "Model S", 110.0),
            GasVehicle("Ford", "F-150", 20.0),
            ElectricVehicle("Nissan", "Leaf", 100.0),
            GasVehicle("Honda", "Civic", 35.0)
        ]
        
        # Verify fleet composition
        self.assertEqual(len(fleet), 5)
        
        # Count vehicle types
        vehicle_count = sum(1 for v in fleet if type(v).__name__ == 'Vehicle')
        electric_count = sum(1 for v in fleet if isinstance(v, ElectricVehicle))
        gas_count = sum(1 for v in fleet if isinstance(v, GasVehicle))
        
        self.assertEqual(vehicle_count, 1)
        self.assertEqual(electric_count, 2)
        self.assertEqual(gas_count, 2)
        
        # Test trip cost calculation for operational vehicles
        trip_distance = 100
        operational_costs = []
        
        for vehicle in fleet:
            cost = vehicle.tripCost(trip_distance)
            if isinstance(cost, float):
                operational_costs.append(cost)
        
        # Should have costs for 4 operational vehicles (2 electric + 2 gas)
        self.assertEqual(len(operational_costs), 4)
        
        # All costs should be positive
        for cost in operational_costs:
            self.assertGreater(cost, 0)
    
    def test_mpg_efficiency_comparison(self):
        """Test comparing vehicle efficiency across different types."""
        # Create vehicles with same make/model but different types
        vehicles = [
            ElectricVehicle("Toyota", "RAV4", 100.0),  # Electric equivalent
            GasVehicle("Toyota", "RAV4", 28.0)         # Gas version
        ]
        
        # Calculate costs for same trip
        distance = 200
        electric_cost = vehicles[0].tripCost(distance)  # Uses default electricity rate
        gas_cost = vehicles[1].tripCost(distance)       # Uses default gas price
        
        # Both should return valid costs
        self.assertIsInstance(electric_cost, float)
        self.assertIsInstance(gas_cost, float)
        self.assertGreater(electric_cost, 0)
        self.assertGreater(gas_cost, 0)
        
        # Costs should be different (this will depend on rates, but should not be equal)
        self.assertNotEqual(electric_cost, gas_cost)


if __name__ == '__main__':
    # Configure test runner for detailed output
    unittest.main(verbosity=2, buffer=True)
