"""
Bus Reservation System - Simple UI
===================================
A simple console-based UI for the bus reservation system.
"""

from models import (
    Bus, Route, Schedule, Passenger, Booking, 
    BusReservationSystem, BusType, CancelPolicy,
    initialize_sample_data
)


class BusReservationUI:
    """Simple console-based UI for Bus Reservation System"""
    
    def __init__(self):
        self.system = initialize_sample_data()
        self.current_passenger = None
    
    def clear_screen(self):
        """Clear the console screen"""
        print("\n" * 2)
    
    def press_enter(self):
        """Wait for user to press Enter"""
        input("\nPress Enter to continue...")
    
    def display_header(self, title: str):
        """Display a formatted header"""
        print("\n" + "="*70)
        print(f"{title:^70}")
        print("="*70)
    
    def display_main_menu(self):
        """Display the main menu"""
        self.clear_screen()
        self.display_header("🚌 BUS RESERVATION SYSTEM")
        print("\n  1.  🔍 View Available Buses")
        print("  2.  🗺️  View Routes")
        print("  3.  📅 View Schedules")
        print("  4.  🎫 Make a Booking")
        print("  5.  📋 View My Bookings")
        print("  6.  ❌ Cancel Booking")
        print("  7.  📊 View Statistics")
        print("  8.  ℹ️  Cancellation Policy")
        print("  9.  🚪 Exit")
        print("\n" + "="*70)
    
    def view_buses(self):
        """View all available buses"""
        self.display_header("AVAILABLE BUSES")
        self.system.display_buses()
        self.press_enter()
    
    def view_routes(self):
        """View all routes"""
        self.display_header("AVAILABLE ROUTES")
        self.system.display_routes()
        self.press_enter()
    
    def view_schedules(self):
        """View all schedules"""
        self.display_header("BUS SCHEDULES")
        self.system.display_schedules()
        self.press_enter()
    
    def make_booking(self):
        """Make a new booking"""
        self.display_header("MAKE A NEW BOOKING")
        
        # Get passenger details
        print("\n📝 Enter Passenger Details:")
        name = input("  Name: ").strip()
        if not name:
            print("\n❌ Name is required!")
            self.press_enter()
            return
        
        email = input("  Email (optional): ").strip()
        phone = input("  Phone (optional): ").strip()
        
        # Create passenger
        passenger = Passenger(
            passenger_id=f"P{len(self.system.bookings) + 1001}",
            name=name,
            email=email,
            phone=phone
        )
        
        # Show available schedules
        print("\n📅 Available Schedules:")
        self.system.display_schedules()
        
        # Get schedule ID
        schedule_id = input("\n  Enter Schedule ID: ").strip().upper()
        
        # Find schedule
        schedule = None
        for s in self.system.schedules:
            if s.schedule_id == schedule_id:
                schedule = s
                break
        
        if not schedule:
            print("\n❌ Schedule not found!")
            self.press_enter()
            return
        
        # Check availability
        if schedule.bus.available_seats == 0:
            print("\n❌ No seats available on this schedule!")
            self.press_enter()
            return
        
        # Get number of seats
        print(f"\n  Available seats: {schedule.bus.available_seats}")
        try:
            num_seats = int(input("  Number of seats: ").strip())
            if num_seats <= 0:
                print("\n❌ Invalid number of seats!")
                self.press_enter()
                return
            if num_seats > schedule.bus.available_seats:
                print(f"\n❌ Only {schedule.bus.available_seats} seats available!")
                self.press_enter()
                return
        except ValueError:
            print("\n❌ Invalid input!")
            self.press_enter()
            return
        
        # Create booking
        booking = self.system.create_booking(passenger, schedule_id, num_seats)
        
        if booking:
            print("\n" + "="*50)
            print("✅ BOOKING CONFIRMED!")
            print("="*50)
            print(f"  Booking ID: {booking.booking_id}")
            print(f"  Passenger: {passenger.name}")
            print(f"  Route: {schedule.route.source} → {schedule.route.destination}")
            print(f"  Bus: {schedule.bus.bus_number} ({schedule.bus.bus_type.value})")
            print(f"  Departure: {schedule.departure_time}")
            print(f"  Seats: {num_seats}")
            print(f"  Total Fare: ₹{booking.total_fare:.2f}")
            print("="*50)
        
        self.press_enter()
    
    def view_bookings(self):
        """View all bookings"""
        self.display_header("MY BOOKINGS")
        
        if not self.system.bookings:
            print("\n  No bookings found!")
        else:
            self.system.display_bookings()
        
        self.press_enter()
    
    def cancel_booking(self):
        """Cancel a booking"""
        self.display_header("CANCEL BOOKING")
        
        # Show active bookings
        active_bookings = self.system.get_active_bookings()
        
        if not active_bookings:
            print("\n  No active bookings to cancel!")
            self.press_enter()
            return
        
        print("\n📋 Active Bookings:")
        print(f"{'Booking ID':<15} {'Passenger':<20} {'Route':<25} {'Fare':<12}")
        print("-"*70)
        for booking in active_bookings:
            route_str = f"{booking.schedule.route.source} → {booking.schedule.route.destination}"
            print(f"{booking.booking_id:<15} {booking.passenger.name:<20} {route_str:<25} ₹{booking.total_fare:<10.2f}")
        
        booking_id = input("\n  Enter Booking ID to cancel: ").strip().upper()
        
        # Find booking
        booking = None
        for b in active_bookings:
            if b.booking_id == booking_id:
                booking = b
                break
        
        if not booking:
            print("\n❌ Booking not found!")
            self.press_enter()
            return
        
        # Confirm cancellation
        confirm = input(f"\n  Confirm cancellation? (yes/no): ").strip().lower()
        if confirm != "yes":
            print("\n  Cancellation aborted!")
            self.press_enter()
            return
        
        # Cancel booking
        refund = self.system.cancel_booking(booking_id)
        
        if refund is not None:
            print("\n" + "="*50)
            print("✅ BOOKING CANCELLED!")
            print("="*50)
            print(f"  Booking ID: {booking_id}")
            print(f"  Refund Amount: ₹{refund:.2f}")
            print("="*50)
        
        self.press_enter()
    
    def view_statistics(self):
        """View system statistics"""
        self.display_header("SYSTEM STATISTICS")
        
        total_bookings = len(self.system.bookings)
        active_bookings = len(self.system.get_active_bookings())
        cancelled_bookings = len([b for b in self.system.bookings if b.status == "Cancelled"])
        
        total_revenue = sum(b.total_fare for b in self.system.bookings if b.status == "Confirmed")
        
        print(f"\n  📊 Total Buses: {len(self.system.buses)}")
        print(f"  🗺️  Total Routes: {len(self.system.routes)}")
        print(f"  📅 Total Schedules: {len(self.system.schedules)}")
        print(f"\n  🎫 Total Bookings: {total_bookings}")
        print(f"  ✅ Active Bookings: {active_bookings}")
        print(f"  ❌ Cancelled Bookings: {cancelled_bookings}")
        print(f"\n  💰 Total Revenue: ₹{total_revenue:.2f}")
        
        print("\n  🚌 Bus Availability:")
        for bus in self.system.buses:
            print(f"     {bus.bus_number}: {bus.available_seats}/{bus.total_seats} seats available")
        
        self.press_enter()
    
    def view_cancellation_policy(self):
        """View cancellation policy"""
        self.display_header("CANCELLATION POLICY")
        print("\n" + self.system.cancel_policy.get_policy_description())
        self.press_enter()
    
    def run(self):
        """Run the main application loop"""
        while True:
            try:
                self.display_main_menu()
                choice = input("\n  Enter your choice (1-9): ").strip()
                
                if choice == "1":
                    self.view_buses()
                elif choice == "2":
                    self.view_routes()
                elif choice == "3":
                    self.view_schedules()
                elif choice == "4":
                    self.make_booking()
                elif choice == "5":
                    self.view_bookings()
                elif choice == "6":
                    self.cancel_booking()
                elif choice == "7":
                    self.view_statistics()
                elif choice == "8":
                    self.view_cancellation_policy()
                elif choice == "9":
                    print("\n" + "="*50)
                    print("  Thank you for using Bus Reservation System!")
                    print("  Goodbye! 👋")
                    print("="*50 + "\n")
                    break
                else:
                    print("\n❌ Invalid choice! Please try again.")
                    self.press_enter()
                    
            except KeyboardInterrupt:
                print("\n\n⚠️  Application interrupted. Exiting...")
                break
            except Exception as e:
                print(f"\n❌ Error: {str(e)}")
                self.press_enter()


if __name__ == "__main__":
    ui = BusReservationUI()
    ui.run()