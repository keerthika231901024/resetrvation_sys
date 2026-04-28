# 🚌 Bus Reservation System

A simple console-based bus reservation system with class design for managing buses, routes, schedules, bookings, passengers, and cancellation policies.

## 📋 Features

- **Bus Management** - Add and manage different types of buses (AC, Non-AC, Sleeper, Seater, Luxury)
- **Route Management** - Define routes with source, destination, distance, and duration
- **Schedule Management** - Create bus schedules with departure times and operating days
- **Booking System** - Book seats on available buses with automatic fare calculation
- **Cancellation Policy** - Flexible refund policy based on cancellation timing
- **Statistics** - View booking statistics and revenue

## 🏗️ Class Design

### Core Classes

| Class | Description |
|-------|-------------|
| `Bus` | Represents a bus with ID, number, type, seats, and fare |
| `Route` | Defines a travel route with source, destination, and distance |
| `Schedule` | Links a bus to a route with departure/arrival times |
| `Passenger` | Stores passenger information (name, email, phone) |
| `Booking` | Represents a seat booking with passenger and schedule details |
| `CancelPolicy` | Defines refund rules based on cancellation timing |
| `BusReservationSystem` | Main system class managing all operations |

### Bus Attributes

- `bus_id` - Unique identifier (e.g., B001)
- `bus_number` - Registration number (e.g., TN01AB1234)
- `bus_type` - Type: AC, Non-AC, Sleeper, Seater, Luxury
- `total_seats` - Total seat capacity
- `available_seats` - Currently available seats
- `fare` - Base fare for the journey

### Other Attributes

**Route:**
- `route_id` - Unique identifier
- `source` - Starting point
- `destination` - Ending point
- `distance` - Distance in km
- `estimated_duration` - Travel time in hours

**Schedule:**
- `schedule_id` - Unique identifier
- `bus` - Associated bus
- `route` - Associated route
- `departure_time` - Departure time (HH:MM)
- `arrival_time` - Calculated arrival time
- `days_of_week` - Operating days

**Passenger:**
- `passenger_id` - Unique identifier
- `name` - Full name
- `email` - Email address
- `phone` - Phone number
- `age` - Age
- `gender` - Gender

**Booking:**
- `booking_id` - Unique identifier (e.g., BK1001)
- `passenger` - Associated passenger
- `schedule` - Associated schedule
- `num_seats` - Number of seats booked
- `total_fare` - Total fare
- `booking_date` - Booking timestamp
- `status` - Confirmed/Cancelled/Completed

**CancelPolicy:**
- 24+ hours before: 100% refund
- 12-24 hours before: 50% refund
- 6-12 hours before: 25% refund
- Less than 6 hours: No refund

## 🚀 How to Run

1. Navigate to the project directory:
   ```bash
   cd "bus reservation system/fron"
   ```

2. Run the application:
   ```bash
   python simple_ui.py
   ```

## 📖 Menu Options

1. **View Available Buses** - Display all buses with seat availability
2. **View Routes** - Show all available routes
3. **View Schedules** - Display bus schedules
4. **Make a Booking** - Create a new booking
5. **View My Bookings** - See all bookings
6. **Cancel Booking** - Cancel an existing booking
7. **View Statistics** - See system statistics
8. **Cancellation Policy** - View refund policy
9. **Exit** - Exit the application

## 💻 Sample Data

The system comes pre-loaded with sample data:

- **5 Buses** - Different types (AC, Non-AC, Sleeper, Luxury, Seater)
- **5 Routes** - Between major cities (Chennai, Bangalore, Coimbatore, Hyderabad, Madurai)
- **5 Schedules** - Various departure times and operating days

## 📁 Project Structure

```
bus reservation system/
├── fron/
│   ├── models.py       # Class definitions
│   ├── simple_ui.py    # Console UI
│   ├── main.py         # Original main file
│   ├── booking.py      # Booking module
│   └── login.html      # Login page
└── README.md           # This file
```

## 🎯 Usage Example

```
======================================
       🚌 BUS RESERVATION SYSTEM
======================================

  1.  🔍 View Available Buses
  2.  🗺️  View Routes
  3.  📅 View Schedules
  4.  🎫 Make a Booking
  5.  📋 View My Bookings
  6.  ❌ Cancel Booking
  7.  📊 View Statistics
  8.  ℹ️  Cancellation Policy
  9.  🚪 Exit

  Enter your choice (1-9): 4

  📝 Enter Passenger Details:
  Name: John Doe
  Email: john@example.com
  Phone: 9876543210

  📅 Available Schedules:
  ...
```

## 🔧 Requirements

- Python 3.6+
- No external dependencies required

## 📝 License

This is a simple educational project for bus reservation system demonstration.