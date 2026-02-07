THEATRE_CAPACITY = 350
remaining_seats = THEATRE_CAPACITY

total_bookings = 0
tickets_sold = 0
rejected_bookings = 0
booking_id = 1001

while remaining_seats > 0:
    user_input = input("Enter number of tickets (1-15, 0 to exit): ")

    try:
        tickets = int(user_input)
    except ValueError:
        print("INVALID INPUT - Please enter a number")
        continue

    if tickets == 0:
        break

    if tickets < 1 or tickets > 15:
        print("INVALID BOOKING - You can book 1 to 15 tickets only")
        continue

    if tickets > remaining_seats:
        print("BOOKING REJECTED - Not enough seats available")
        rejected_bookings += 1
        continue

    ticket_holders = []
    age_restricted = False

    for i in range(tickets):
        while True:
            try:
                name = input(f"Enter name of person {i+1}: ")
                age = int(input(f"Enter age of person {i+1}: "))
                break
            except ValueError:
                print("INVALID AGE - Please enter a number")

        if age < 12:
            age_restricted = True
            break

        ticket_holders.append((name, age))

    if age_restricted:
        print("BOOKING REJECTED - Age restriction")
        rejected_bookings += 1
        continue

    # Booking confirmed
    remaining_seats -= tickets
    tickets_sold += tickets
    total_bookings += 1

    print("\n========== MOVIE TICKET RECEIPT ==========")
    print(f"Booking ID     : {booking_id}")
    print(f"Tickets Booked : {tickets}")
    print("Ticket Holders :")
    for idx, person in enumerate(ticket_holders, start=1):
        print(f"  {idx}. Name: {person[0]} | Age: {person[1]}")
    print(f"Seats Remaining: {remaining_seats}")
    print("Status         : BOOKING CONFIRMED")
    print("========================================\n")

    booking_id += 1

    if remaining_seats == 0:
        print("THEATRE FULL")
        break

print("\nFINAL REPORT")
print(f"Total Bookings       : {total_bookings}")
print(f"Total Tickets Sold   : {tickets_sold}")
print(f"Rejected Bookings    : {rejected_bookings}")
print(f"Remaining Seats      : {remaining_seats}")
