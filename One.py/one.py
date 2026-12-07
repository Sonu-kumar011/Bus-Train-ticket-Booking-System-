# name = sonu kumar
# email = sonu.kumar3@rungta.org
#section = B2
# erp-id = RU-26-02608
# PS No. 18 - Bus/Train Ticket Booking System

FARE = 500

# 10 seats, initially all free (None)
seats = [None] * 11  # index 1 to 10 use karenge
passengers = {}  # seat_no : passenger_name

def seats_left_count():
    count = 0
    for i in range(1, 11):
        if seats[i] is None:
            count += 1
    return count

def view_seats():
    available = []
    booked = []
    for i in range(1, 11):
        if seats[i] is None:
            available.append(str(i))
        else:
            booked.append(f"{i} ({seats[i]})")
    
    if available:
        print(f"Available: {','.join(available)}")
    else:
        print("Bus is now full.")
    
    if booked:
        print(f"Booked: {', '.join(booked)}")
    
    print(f"Seats left: {seats_left_count()}")

def book_seat(seat_no, name):
    # Validation
    if seat_no < 1 or seat_no > 10:
        print("Invalid seat. Choose a seat from 1 to 10.")
        return

    if seats[seat_no] is not None:
        print(f"Seat {seat_no} is already booked.")
        return

    if not name.strip():
        print("Invalid passenger name.")
        return

    seats[seat_no] = name
    passengers[seat_no] = name
    print(f"Seat {seat_no} booked for {name}. Fare: {FARE} Seats left: {seats_left_count()}")
    
    if seats_left_count() == 0:
        print("Bus is now full.")

def view_bookings():
    if not passengers:
        print("No bookings yet.")
        return
    
    for seat_no in sorted(passengers.keys()):
        print(f"Booked:{seat_no} ({passengers[seat_no]})")
    
    # Available seats bhi dikhana for Test Case 4
    available = [str(i) for i in range(1, 11) if seats[i] is None]
    if available:
        print(f"Available:{','.join(available)}")

def cancel_booking(seat_no):
    if seat_no < 1 or seat_no > 10:
        print("Invalid seat. Choose a seat from 1 to 10.")
        return

    if seats[seat_no] is None:
        print(f"No booking for seat {seat_no}.")
        return

    seats[seat_no] = None
    del passengers[seat_no]
    refund = int(FARE * 0.8)
    print(f"Booking for seat {seat_no} cancelled. Refund: {refund}")
    print(f"Seats left: {seats_left_count()}")

# Main Console Menu
def main():
    while True:
        print("\n--- Menu ---")
        print("1 View seats, 2 Book, 3 Bookings, 4 Cancel, 5 Exit")
        choice = input("Choose option: ")

        if choice == '1':
            view_seats()
        elif choice == '2':
            try:
                seat = int(input("Seat: "))
                name = input("Passenger: ")
                book_seat(seat, name)
            except ValueError:
                print("Invalid seat. Choose a seat from 1 to 10.")
        elif choice == '3':
            view_bookings()
        elif choice == '4':
            try:
                seat = int(input("Option 4 (Cancel): seat "))
                cancel_booking(seat)
            except ValueError:
                print("Invalid seat. Choose a seat from 1 to 10.")
        elif choice == '5':
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
