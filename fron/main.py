
import sys
from typing import Optional
from booking_manager import BookingManager
from custom_exceptions import (
    BookingException,
    BookingNotFoundError,
    InvalidInputError,
    BookingOperationError
)
from logger_config import logger_manager


class BookingSystemUI:
    def __init__(self):
        self.booking_manager = BookingManager()
        self.logger = logger_manager.get_logger()
        self.running = True
    
    def display_menu(self):
        """Display the main menu options"""
        print("\n" + "="*60)
        print("       BOOKING MANAGEMENT SYSTEM")
        print("="*60)
        print("1. Create New Booking")
        print("2. View All Bookings")
        print("3. View Active Bookings")
        print("4. Cancel Booking")
        print("5. Search Booking by ID")
        print("6. View Statistics")
        print("7. Exit")
        print("="*60)
    
    def run(self):
        
        print("\n🎯 Welcome to bus Reservation System")
        print("=" * 60)
        
        while self.running:
            try:
                self.display_menu()
                choice = input("\nEnter your choice (1-7): ").strip()
                
               
                self._handle_menu_choice(choice)
                
            except KeyboardInterrupt:
                print("\n\n⚠️  Operation cancelled by user")
                self._confirm_exit()
            except Exception as e:
                # Catch any unexpected errors
                self._handle_unexpected_error(e)
        
        print("\n👋 Thank you for using Booking Management System!")
        self.logger.info("Application terminated successfully")
    
    def _handle_menu_choice(self, choice: str):
       
        menu_actions = {
            '1': self._create_booking_flow,
            '2': self._view_all_bookings_flow,
            '3': self._view_active_bookings_flow,
            '4': self._cancel_booking_flow,
            '5': self._search_booking_flow,
            '6': self._view_statistics_flow,
            '7': self._exit_flow
        }
        
        action = menu_actions.get(choice)
        
        if action:
            action()
        else:
            print("\n❌ Invalid choice. Please select a number between 1 and 7.")
    
    def _create_booking_flow(self):
        
        print("\n" + "-"*60)
        print("CREATE NEW BOOKING")
        print("-"*60)
        
        try:
           
            customer_name = input("Enter customer name: ").strip()
            service_name = input("Enter route name: ").strip()
            
            booking = self.booking_manager.create_booking(customer_name, service_name)
            
           
            print("\n✅ Booking created successfully!")
            print(f"📋 Booking ID: {booking.booking_id}")
            print(f"👤 Customer: {booking.customer_name}")
            print(f"🎫 Service: {booking.service_name}")
            print(f"📅 Created: {booking.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            
        except InvalidInputError as e:
            self._handle_booking_exception(e, "Input Validation Failed")
        except BookingOperationError as e:
            self._handle_booking_exception(e, "Booking Creation Failed")
        except BookingException as e:
            self._handle_booking_exception(e, "Booking Error")
    
    def _view_all_bookings_flow(self):
        """Display all bookings using generator pattern"""
        print("\n" + "-"*60)
        print("ALL BOOKINGS")
        print("-"*60)
        
        try:
           
            bookings_generator = self.booking_manager.get_all_bookings()
            
            
            count = 0
            for booking in bookings_generator:
                count += 1
                print(f"\n{count}. {booking}")
            
            if count == 0:
                print("\n📭 No bookings found in the system.")
            else:
                print(f"\n📊 Total bookings displayed: {count}")
                
        except BookingOperationError as e:
            self._handle_booking_exception(e, "Failed")
        except BookingException as e:
            self._handle_booking_exception(e, "Booking Error")
    
    def _view_active_bookings_flow(self):
        print("\n" + "-"*60)
        print("ACTIVE BOOKINGS")
        print("-"*60)
        
        try:
            
            active_bookings = self.booking_manager.get_all_bookings(status_filter='ACTIVE')
            
            count = 0
            for booking in active_bookings:
                count += 1
                print(f"\n{count}. {booking}")
            
            if count == 0:
                print("\n📭 No active bookings found.")
            else:
                print(f"\n📊 Total active bookings: {count}")
                
        except BookingOperationError as e:
            self._handle_booking_exception(e, "Failed to Retrieve Active Bookings")
        except BookingException as e:
            self._handle_booking_exception(e, "Booking Error")
    
    def _cancel_booking_flow(self):
        print("\n" + "-"*60)
        print("CANCEL BOOKING")
        print("-"*60)
        
        try:
            booking_id = input("Enter Booking ID to cancel: ").strip()
            
           
            booking = self.booking_manager.cancel_booking(booking_id)
            
            print("\n✅ Booking cancelled successfully!")
            print(f"📋 Booking ID: {booking.booking_id}")
            print(f"👤 Customer: {booking.customer_name}")
            print(f"🎫 Service: {booking.service_name}")
            print(f"❌ Status: {booking.status}")
            
        except BookingNotFoundError as e:
            self._handle_booking_exception(e, "Booking Not Found")
        except InvalidInputError as e:
            self._handle_booking_exception(e, "Invalid Input")
        except BookingOperationError as e:
            self._handle_booking_exception(e, "Cancellation Failed")
        except BookingException as e:
            self._handle_booking_exception(e, "Booking Error")
    
    def _search_booking_flow(self):
        """Search and display a specific booking"""
        print("\n" + "-"*60)
        print("SEARCH BOOKING")
        print("-"*60)
        
        try:
            booking_id = input("Enter Booking ID: ").strip()
            
            
            booking = self.booking_manager.get_booking(booking_id)
            
            print("\n✅ Booking found!")
            print("-"*60)
            print(f"📋 Booking ID: {booking.booking_id}")
            print(f"👤 Customer: {booking.customer_name}")
            print(f"🎫 Service: {booking.service_name}")
            print(f"📅 Created: {booking.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"📊 Status: {booking.status}")
            print("-"*60)
            
        except BookingNotFoundError as e:
            self._handle_booking_exception(e, "Booking Not Found")
        except InvalidInputError as e:
            self._handle_booking_exception(e, "Invalid Input")
        except BookingException as e:
            self._handle_booking_exception(e, "Booking Error")
    
    def _view_statistics_flow(self):
        """Display booking statistics"""
        print("\n" + "-"*60)
        print("BOOKING STATISTICS")
        print("-"*60)
        
        try:
            stats = self.booking_manager.get_statistics()
            
            print(f"\n📊 Total Bookings: {stats['total_bookings']}")
            print(f"✅ Active Bookings: {stats['active_bookings']}")
            print(f"❌ Cancelled Bookings: {stats['cancelled_bookings']}")
            
        except Exception as e:
            self._handle_unexpected_error(e)
    
    def _exit_flow(self):
        """Handle application exit"""
        self._confirm_exit()
    
    def _confirm_exit(self):
        """Confirm exit with user"""
        confirm = input("\nAre you sure you want to exit? (y/n): ").strip().lower()
        if confirm == 'y':
            self.running = False
    
    def _handle_booking_exception(self, exception: BookingException, context: str):
        """
        Standardized error handling for booking exceptions
        Provides consistent error response structure
        
        Args:
            exception: The BookingException instance
            context: Context description for the error
        """
        print(f"\n❌ {context}")
        print("-"*60)
        
        
        error_dict = exception.to_dict()
        
        print(f"Error Type: {error_dict['error_type']}")
        print(f"Error Code: {error_dict['error_code']}")
        print(f"Message: {error_dict['message']}")
        print("-"*60)
        
       
        logger_manager.log_error(exception, {'context': context})
    
    def _handle_unexpected_error(self, exception: Exception):

        print("\n❌ An unexpected error occurred")
        print(f"Error: {str(exception)}")
        print("Please check the logs for more details.")
        

        logger_manager.log_error(exception, {'context': 'unexpected_error'})


def main():
    try:
        
        app = BookingSystemUI()
        app.run()
        
    except Exception as e:
        print(f"\n❌ Critical error: {str(e)}")
        print("Application terminated unexpectedly. Check logs for details.")
        logger_manager.log_error(e, {'context': 'main_function'})
        sys.exit(1)


if __name__ == "__main__":
    main()
