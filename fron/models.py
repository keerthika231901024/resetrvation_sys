"""
Bus Reservation System - Class Definitions
===========================================
This module contains all the core classes for the bus reservation system.
"""

from datetime import datetime, timedelta
from typing import List, Optional
from enum import Enum


class BusType(Enum):
    """Enumeration of bus types"""
    AC = "AC"
    NON_AC = "Non-AC"
    SLEEPER = "Sleeper"
    SEATER = "Seater"
    LUXURY = "Luxury"


class Bus:
    """
    Represents a bus in the reservation system.
    
    Attributes:
        bus_id: Unique identifier for the bus
        bus_number: Registration number of the bus
        bus_type: Type of bus (AC, Non-AC, Sleeper, Seater, Luxury)
        total_seats: Total number of seats in the bus
        fare: Base fare for the bus journey
    """
    
    def __init__(
        self,
        bus_id: str,
        bus_number: str,
        bus_type: BusType,
        total_seats: int = 40,
        fare: float = 500.0
    ):
        self.bus_id = bus_id
        self.bus_number = bus_number
        self.bus_type = bus_type
        self.total_seats = total_seats
        self.fare = fare
        self.available_seats = total_seats
    
    def __repr__(self):
        return f"Bus(bus_id={self.bus_id}, bus_number={self.bus_number}, type={self.bus_type.value})"
    
    def to_dict(self):
        """Convert bus object to dictionary"""
        return {
            "bus_id": self.bus_id,
            "bus_number": self.bus_number,
            "bus_type": self.bus_type.value,
            "total_seats": self.total_seats,
            "available_seats": self.available_seats,
            "fare": self.fare
        }
    
    def book_seats(self, num_seats: int) -> bool:
        """Book seats on the bus"""
        if self.available_seats >= num_seats:
            self.available_seats -= num_seats
            return True
        return False
    
    def cancel_seats(self, num_seats: int):
        """Cancel booked seats and make them available"""
        self.available_seats += num_seats
        if self.available_seats > self.total_seats:
            self.available_seats = self.total_seats


class Route:
    """
    Represents a bus route in the reservation system.
    
    Attributes:
        route_id: Unique identifier for the route
        source: Starting point of the route
        destination: Ending point of the route
        distance: Distance between source and destination in km
        estimated_duration: Estimated travel time in hours
    """
    
    def __init__(
        self,
        route_id: str,
        source: str,
        destination: str,
        distance: float,
        estimated_duration: float = 2.0
    ):
        self.route_id = route_id
        self.source = source
        self.destination = destination
        self.distance = distance
        self.estimated_duration = estimated_duration
    
    def __repr__(self):
        return f"Route(route_id={self.route_id}, {self.source} -> {self.destination})"
    
    def to_dict(self):
        """Convert route object to dictionary"""
        return {
            "route_id": self.route_id,
            "source": self.source,
            "destination": self.destination,
            "distance": self.distance,
            "estimated_duration": self.estimated_duration
        }


class Schedule:
    """
    Represents a bus schedule in the reservation system.
    
    Attributes:
        schedule_id: Unique identifier for the schedule
        bus: The bus assigned to this schedule
        route: The route for this schedule
        departure_time: Scheduled departure time
        arrival_time: Scheduled arrival time
        days_of_week: Days when this schedule operates
    """
    
    def __init__(
        self,
        schedule_id: str,
        bus: Bus,
        route: Route,
        departure_time: str,
        days_of_week: List[str] = None
    ):
        self.schedule_id = schedule_id
        self.bus = bus
        self.route = route
        self.departure_time = departure_time
        self.days_of_week = days_of_week or ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        
        # Calculate arrival time based on duration
        try:
            dep_time = datetime.strptime(departure_time, "%H:%M")
            arr_time = dep_time + timedelta(hours=route.estimated_duration)
            self.arrival_time = arr_time.strftime("%H:%M")
        except:
            self.arrival_time = "N/A"
    
    def __repr__(self):
        return f"Schedule(schedule_id={self.schedule_id}, bus={self.bus.bus_number})"
    
    def to_dict(self):
        """Convert schedule object to dictionary"""
        return {
            "schedule_id": self.schedule_id,
            "bus": self.bus.to_dict(),
            "route": self.route.to_dict(),
            "departure_time": self.departure_time,
            "arrival_time": self.arrival_time,
            "days_of_week": self.days_of_week
        }
    
    def is_available_on(self, day: str) -> bool:
        """Check if schedule operates on a given day"""
        return day in self.days_of_week


class Passenger:
    """
    Represents a passenger in the reservation system.
    
    Attributes:
        passenger_id: Unique identifier for the passenger
        name: Passenger's full name
        email: Passenger's email address
        phone: Passenger's phone number
        age: Passenger's age
        gender: Passenger's gender
    """
    
    def __init__(
        self,
        passenger_id: str,
        name: str,
        email: str = "",
        phone: str = "",
        age: int = 0,
        gender: str = ""
    ):
        self.passenger_id = passenger_id
        self.name = name
        self.email = email
        self.phone = phone
        self.age = age
        self.gender = gender
    
    def __repr__(self):
        return f"Passenger(passenger_id={self.passenger_id}, name={self.name})"
    
    def to_dict(self):
        """Convert passenger object to dictionary"""
        return {
            "passenger_id": self.passenger_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "age": self.age,
            "gender": self.gender
        }


class CancelPolicy:
    """
    Represents the cancellation policy for bookings.
    
    Attributes:
        hours_before_departure: Hours before departure for refund calculation
        refund_percentage: Percentage of fare refunded
    """
    
    # Class-level policy rules
    POLICY_RULES = [
        {"hours": 24, "refund": 100},   # 100% refund if cancelled 24+ hours before
        {"hours": 12, "refund": 50},    # 50% refund if cancelled 12-24 hours before
        {"hours": 6, "refund": 25},     # 25% refund if cancelled 6-12 hours before
        {"hours": 0, "refund": 0},      # No refund if cancelled less than 6 hours before
    ]
    
    def __init__(self):
        pass
    
    def calculate_refund(self, fare: float, hours_before_departure: float) -> float:
        """
        Calculate refund amount based on cancellation time.
        
        Args:
            fare: Original fare paid
            hours_before_departure: Hours before scheduled departure
            
        Returns:
            Refund amount
        """
        for rule in self.POLICY_RULES:
            if hours_before_departure >= rule["hours"]:
                return fare * (rule["refund"] / 100)
        return 0.0
    
    def get_policy_description(self) -> str:
        """Get description of cancellation policy"""
        desc = "Cancellation Policy:\n"
        for rule in self.POLICY_RULES:
            if rule["hours"] > 0:
                desc += f"- {rule['hours']}+ hours before: {rule['refund']}% refund\n"
            else:
                desc += f"- Less than {self.POLICY_RULES[2]['hours']} hours before: {rule['refund']}% refund\n"
        return desc


class Booking:
    """
    Represents a booking in the reservation system.
    
    Attributes:
        booking_id: Unique identifier for the booking
        passenger: The passenger making the booking
        schedule: The scheduled bus service
        num_seats: Number of seats booked
        total_fare: Total fare for the booking
        booking_date: Date and time of booking
        status: Status of the booking (Confirmed, Cancelled, Completed)
    """
    
    def __init__(
        self,
        booking_id: str,
        passenger: Passenger,
        schedule: Schedule,
        num_seats: int = 1
    ):
        self.booking_id = booking_id
        self.passenger = passenger
        self.schedule = schedule
        self.num_seats = num_seats
        self.total_fare = schedule.bus.fare * num_seats
        self.booking_date = datetime.now()
        self.status = "Confirmed"
    
    def __repr__(self):
        return f"Booking(booking_id={self.booking_id}, seats={self.num_seats}, status={self.status})"
    
    def to_dict(self):
        """Convert booking object to dictionary"""
        return {
            "booking_id": self.booking_id,
            "passenger": self.passenger.to_dict(),
            "schedule": self.schedule.to_dict(),
            "num_seats": self.num_seats,
            "total_fare": self.total_fare,
            "booking_date": self.booking_date.strftime("%Y-%m-%d %H:%M:%S"),
            "status": self.status
        }
    
    def cancel(self, cancel_policy: CancelPolicy) -> float:
        """
        Cancel the booking and calculate refund.
        
        Args:
            cancel_policy: The cancellation policy to apply
            
        Returns:
            Refund amount
        """
        # Calculate hours before departure
        try:
            dep_time = datetime.strptime(self.schedule.departure_time, "%H:%M")
            now = datetime.now()
            hours_before = (dep_time.hour - now.hour) + (dep_time.minute - now.minute) / 60
            if hours_before < 0:
                hours_before = 0
        except:
            hours_before = 24  # Default to 24 hours if calculation fails
        
        refund = cancel_policy.calculate_refund(self.total_fare, hours_before)
        self.status = "Cancelled"
        self.schedule.bus.cancel_seats(self.num_seats)
        return refund


class BusReservationSystem:
    """
    Main class that manages the entire bus reservation system.
    
    Attributes:
        buses: List of available buses
        routes: List of available routes
        schedules: List of bus schedules
        bookings: List of bookings
        cancel_policy: Cancellation policy
    """
    
    def __init__(self):
        self.buses: List[Bus] = []
        self.routes: List[Route] = []
        self.schedules: List[Schedule] = []
        self.bookings: List[Booking] = []
        self.cancel_policy = CancelPolicy()
        self._booking_counter = 1000
    
    def add_bus(self, bus: Bus):
        """Add a bus to the system"""
        self.buses.append(bus)
    
    def add_route(self, route: Route):
        """Add a route to the system"""
        self.routes.append(route)
    
    def add_schedule(self, schedule: Schedule):
        """Add a schedule to the system"""
        self.schedules.append(schedule)
    
    def create_booking(
        self,
        passenger: Passenger,
        schedule_id: str,
        num_seats: int
    ) -> Optional[Booking]:
        """
        Create a new booking.
        
        Args:
            passenger: The passenger making the booking
            schedule_id: ID of the schedule to book
            num_seats: Number of seats to book
            
        Returns:
            Booking object if successful, None otherwise
        """
        # Find the schedule
        schedule = None
        for s in self.schedules:
            if s.schedule_id == schedule_id:
                schedule = s
                break
        
        if not schedule:
            print(f"Schedule with ID {schedule_id} not found!")
            return None
        
        # Check seat availability
        if schedule.bus.available_seats < num_seats:
            print(f"Not enough seats available! Only {schedule.bus.available_seats} seats left.")
            return None
        
        # Create booking
        self._booking_counter += 1
        booking = Booking(
            booking_id=f"BK{self._booking_counter}",
            passenger=passenger,
            schedule=schedule,
            num_seats=num_seats
        )
        
        # Update seat availability
        schedule.bus.book_seats(num_seats)
        
        # Save booking
        self.bookings.append(booking)
        
        return booking
    
    def cancel_booking(self, booking_id: str) -> Optional[float]:
        """
        Cancel a booking and get refund amount.
        
        Args:
            booking_id: ID of the booking to cancel
            
        Returns:
            Refund amount if successful, None otherwise
        """
        booking = None
        for b in self.bookings:
            if b.booking_id == booking_id:
                booking = b
                break
        
        if not booking:
            print(f"Booking with ID {booking_id} not found!")
            return None
        
        if booking.status == "Cancelled":
            print("This booking is already cancelled!")
            return None
        
        refund = booking.cancel(self.cancel_policy)
        return refund
    
    def get_booking(self, booking_id: str) -> Optional[Booking]:
        """Get a booking by ID"""
        for booking in self.bookings:
            if booking.booking_id == booking_id:
                return booking
        return None
    
    def get_all_bookings(self) -> List[Booking]:
        """Get all bookings"""
        return self.bookings
    
    def get_active_bookings(self) -> List[Booking]:
        """Get all active (non-cancelled) bookings"""
        return [b for b in self.bookings if b.status == "Confirmed"]
    
    def display_buses(self):
        """Display all buses"""
        print("\n" + "="*70)
        print("                        AVAILABLE BUSES")
        print("="*70)
        print(f"{'Bus ID':<10} {'Number':<12} {'Type':<10} {'Seats':<8} {'Available':<10} {'Fare':<10}")
        print("-"*70)
        for bus in self.buses:
            print(f"{bus.bus_id:<10} {bus.bus_number:<12} {bus.bus_type.value:<10} {bus.total_seats:<8} {bus.available_seats:<10} ₹{bus.fare:<10.2f}")
        print("="*70)
    
    def display_routes(self):
        """Display all routes"""
        print("\n" + "="*70)
        print("                        AVAILABLE ROUTES")
        print("="*70)
        print(f"{'Route ID':<10} {'From':<15} {'To':<15} {'Distance':<12} {'Duration':<12}")
        print("-"*70)
        for route in self.routes:
            print(f"{route.route_id:<10} {route.source:<15} {route.destination:<15} {route.distance:<12} {route.estimated_duration:<12} hrs")
        print("="*70)
    
    def display_schedules(self):
        """Display all schedules"""
        print("\n" + "="*70)
        print("                        BUS SCHEDULES")
        print("="*70)
        print(f"{'Schedule ID':<15} {'Bus Number':<12} {'Route':<25} {'Departure':<12} {'Arrival':<10}")
        print("-"*70)
        for schedule in self.schedules:
            route_str = f"{schedule.route.source} → {schedule.route.destination}"
            print(f"{schedule.schedule_id:<15} {schedule.bus.bus_number:<12} {route_str:<25} {schedule.departure_time:<12} {schedule.arrival_time:<10}")
        print("="*70)
    
    def display_bookings(self, bookings: List[Booking] = None):
        """Display bookings"""
        if bookings is None:
            bookings = self.bookings
        
        print("\n" + "="*80)
        print("                              BOOKINGS")
        print("="*80)
        print(f"{'Booking ID':<12} {'Passenger':<15} {'Route':<25} {'Seats':<8} {'Fare':<10} {'Status':<12}")
        print("-"*80)
        for booking in bookings:
            route_str = f"{booking.schedule.route.source} → {booking.schedule.route.destination}"
            print(f"{booking.booking_id:<12} {booking.passenger.name:<15} {route_str:<25} {booking.num_seats:<8} ₹{booking.total_fare:<10.2f} {booking.status:<12}")
        print("="*80)


# Sample data initialization
def initialize_sample_data() -> BusReservationSystem:
    """Initialize the system with sample data"""
    system = BusReservationSystem()
    
    # Add sample buses
    buses = [
        Bus("B001", "TN01AB1234", BusType.AC, 40, 800),
        Bus("B002", "TN01AB5678", BusType.NON_AC, 50, 400),
        Bus("B003", "TN01AB9012", BusType.SLEEPER, 30, 1000),
        Bus("B004", "TN01AB3456", BusType.LUXURY, 20, 1500),
        Bus("B005", "TN01AB7890", BusType.SEATER, 45, 500),
    ]
    for bus in buses:
        system.add_bus(bus)
    
    # Add sample routes
    routes = [
        Route("R001", "Chennai", "Bangalore", 350, 7.0),
        Route("R002", "Chennai", "Coimbatore", 420, 8.0),
        Route("R003", "Bangalore", "Hyderabad", 570, 10.0),
        Route("R004", "Chennai", "Madurai", 460, 8.5),
        Route("R005", "Coimbatore", "Bangalore", 360, 7.5),
    ]
    for route in routes:
        system.add_route(route)
    
    # Add sample schedules
    schedules = [
        Schedule("S001", system.buses[0], system.routes[0], "08:00", ["Mon", "Wed", "Fri"]),
        Schedule("S002", system.buses[1], system.routes[0], "10:00", ["Tue", "Thu", "Sat"]),
        Schedule("S003", system.buses[2], system.routes[1], "21:00", ["Mon", "Tue", "Wed", "Thu", "Fri"]),
        Schedule("S004", system.buses[3], system.routes[2], "22:30", ["Fri", "Sat", "Sun"]),
        Schedule("S005", system.buses[4], system.routes[3], "06:00", ["Daily"]),
    ]
    for schedule in schedules:
        system.add_schedule(schedule)
    
    return system


if __name__ == "__main__":
    # Test the classes
    system = initialize_sample_data()
    
    print("Sample Bus Reservation System")
    print("="*60)
    
    # Display sample data
    system.display_buses()
    system.display_routes()
    system.display_schedules()
    
    # Display cancellation policy
    print("\n" + system.cancel_policy.get_policy_description())