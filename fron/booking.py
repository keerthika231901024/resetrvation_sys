"""
Booking Manager Class
Handles all business logic and operations for booking management
Now with SQLite database for permanent storage
"""

from typing import Dict, Generator, Optional
from datetime import datetime
from booking_model import Booking
from database_manager import DatabaseManager
from custom_exceptions import (
    BookingNotFoundError, 
    InvalidInputError, 
    DuplicateBookingError,
    BookingOperationError
)
from logger_config import logger_manager


class BookingManager:
    """
    Manages all booking operations with proper error handling and logging
    Uses SQLite database for persistent storage
    
    This class implements the business logic layer and ensures:
    - Input validation
    - Exception handling
    - Operation logging
    - Data integrity
    - Persistent storage with SQLite
    """
    
    def __init__(self):
        """Initialize the booking manager with database connection"""
        self._db = DatabaseManager()  # SQLite database
        self._logger = logger_manager.get_logger()
        self._logger.info('BookingManager initialized with SQLite database')
    
    def create_booking(self, customer_name: str, service_name: str) -> Booking:
        """
        Create a new booking with validation and error handling
        Stores booking in SQLite database for permanent storage
        
        Args:
            customer_name (str): Name of the customer
            service_name (str): Name of the service/event
        
        Returns:
            Booking: The newly created booking object
        
        Raises:
            InvalidInputError: If input validation fails
            BookingOperationError: If booking creation fails
        """
        try:
            # Validate inputs
            self._validate_customer_name(customer_name)
            self._validate_service_name(service_name)
            
            # Create new booking object
            booking = Booking(customer_name.strip(), service_name.strip())
            
            # Save to database
            created_at_str = booking.created_at.strftime('%Y-%m-%d %H:%M:%S')
            self._db.insert_booking(
                booking.booking_id,
                booking.customer_name,
                booking.service_name,
                created_at_str,
                booking.status
            )
            
            # Log success
            logger_manager.log_operation(
                'CREATE_BOOKING',
                'SUCCESS',
                {'booking_id': booking.booking_id, 'customer': customer_name, 'storage': 'database'}
            )
            
            return booking
            
        except InvalidInputError:
            # Re-raise validation errors
            raise
        except Exception as e:
            # Catch any unexpected errors
            logger_manager.log_error(e, {'operation': 'create_booking'})
            raise BookingOperationError('create booking', str(e))
    
    def get_booking(self, booking_id: str) -> Booking:
        """
        Retrieve a booking by its ID from database
        
        Args:
            booking_id (str): The unique booking identifier
        
        Returns:
            Booking: The booking object
        
        Raises:
            BookingNotFoundError: If booking doesn't exist
        """
        try:
            if not booking_id or not isinstance(booking_id, str):
                raise InvalidInputError('booking_id', 'Booking ID must be a non-empty string')
            
            booking_id = booking_id.strip().upper()
            
            # Retrieve from database
            row = self._db.get_booking(booking_id)
            
            if not row:
                raise BookingNotFoundError(booking_id)
            
            # Reconstruct Booking object from database row
            booking = self._row_to_booking(row)
            return booking
            
        except (BookingNotFoundError, InvalidInputError):
            raise
        except Exception as e:
            logger_manager.log_error(e, {'operation': 'get_booking', 'booking_id': booking_id})
            raise BookingOperationError('retrieve booking', str(e))
    
    def cancel_booking(self, booking_id: str) -> Booking:
        """
        Cancel an existing booking in database
        
        Args:
            booking_id (str): The booking ID to cancel
        
        Returns:
            Booking: The cancelled booking object
        
        Raises:
            BookingNotFoundError: If booking doesn't exist
            BookingOperationError: If cancellation fails
        """
        try:
            # Get the booking (will raise BookingNotFoundError if not found)
            booking = self.get_booking(booking_id)
            
            # Check if already cancelled
            if booking.status == 'CANCELLED':
                self._logger.warning(f'Booking {booking_id} is already cancelled')
            
            # Update status in database
            self._db.update_booking_status(booking_id, 'CANCELLED')
            
            # Update booking object
            booking.cancel()
            
            # Log success
            logger_manager.log_operation(
                'CANCEL_BOOKING',
                'SUCCESS',
                {'booking_id': booking_id, 'storage': 'database'}
            )
            
            return booking
            
        except (BookingNotFoundError, InvalidInputError):
            raise
        except Exception as e:
            logger_manager.log_error(e, {'operation': 'cancel_booking', 'booking_id': booking_id})
            raise BookingOperationError('cancel booking', str(e))
    
    def get_all_bookings(self, status_filter: Optional[str] = None) -> Generator[Booking, None, None]:
        """
        Generator function to yield all bookings one at a time from database
        Demonstrates use of generators for memory-efficient iteration
        
        Args:
            status_filter (str, optional): Filter by status ('ACTIVE', 'CANCELLED', or None for all)
        
        Yields:
            Booking: Next booking object in the collection
        """
        try:
            # Retrieve all bookings from database
            rows = self._db.get_all_bookings(status_filter)
            
            # Yield bookings one at a time (generator pattern)
            for row in rows:
                booking = self._row_to_booking(row)
                yield booking
                    
        except Exception as e:
            logger_manager.log_error(e, {'operation': 'get_all_bookings'})
            raise BookingOperationError('retrieve bookings', str(e))
    
    def get_booking_count(self, status_filter: Optional[str] = None) -> int:
        """
        Get the total count of bookings from database
        
        Args:
            status_filter (str, optional): Filter by status
        
        Returns:
            int: Number of bookings
        """
        return self._db.get_booking_count(status_filter)
    
    def _validate_customer_name(self, customer_name: str):
        """
        Validate customer name input
        
        Raises:
            InvalidInputError: If validation fails
        """
        if not customer_name:
            raise InvalidInputError('customer_name', 'Customer name cannot be empty')
        
        if not isinstance(customer_name, str):
            raise InvalidInputError('customer_name', 'Customer name must be a string')
        
        if len(customer_name.strip()) < 2:
            raise InvalidInputError('customer_name', 'Customer name must be at least 2 characters')
        
        if not any(c.isalpha() for c in customer_name):
            raise InvalidInputError('customer_name', 'Customer name must contain at least one letter')
    
    def _validate_service_name(self, service_name: str):
        """
        Validate service name input
        
        Raises:
            InvalidInputError: If validation fails
        """
        if not service_name:
            raise InvalidInputError('service_name', 'Service name cannot be empty')
        
        if not isinstance(service_name, str):
            raise InvalidInputError('service_name', 'Service name must be a string')
        
        if len(service_name.strip()) < 2:
            raise InvalidInputError('service_name', 'Service name must be at least 2 characters')
    
    def get_statistics(self) -> dict:
        """
        Get booking statistics from database
        
        Returns:
            dict: Statistics about bookings
        """
        return {
            'total_bookings': self.get_booking_count(),
            'active_bookings': self.get_booking_count('ACTIVE'),
            'cancelled_bookings': self.get_booking_count('CANCELLED')
        }
    
    def _row_to_booking(self, row: tuple) -> Booking:
        """
        Convert database row to Booking object
        
        Args:
            row: Database row tuple (booking_id, customer_name, service_name, created_at, status)
        
        Returns:
            Booking: Reconstructed booking object
        """
        booking_id, customer_name, service_name, created_at_str, status = row
        
        # Create booking object with existing ID
        booking = Booking(customer_name, service_name, booking_id=booking_id)
        
        # Restore timestamp from database
        booking.created_at = datetime.strptime(created_at_str, '%Y-%m-%d %H:%M:%S')
        
        # Restore status
        booking.status = status
        
        return booking

