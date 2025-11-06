class Movie:
    def __init__(self, title, duration):
        self.title = title
        self.duration = duration


class Theater:
    def __init__(self, name, total_seats):
        self.name = name
        self.total_seats = total_seats
        self.available_seats = set(range(1, total_seats + 1))

    def is_seat_available(self, seat_no):
        return seat_no in self.available_seats

    def book_seat(self, seat_no):
        if self.is_seat_available(seat_no):
            self.available_seats.remove(seat_no)
            return True
        return False

    def cancel_seat(self, seat_no):
        if seat_no not in self.available_seats:
            self.available_seats.add(seat_no)
            return True
        return False


class Ticket:
    def __init__(self, movie, seat_no):
        self.movie = movie
        self.seat_no = seat_no


class Booking:
    def __init__(self, theater):
        self.theater = theater
        self.booked_tickets = {}

    def book_ticket(self, user, movie, seat_no):
        if self.theater.book_seat(seat_no):
            ticket = Ticket(movie, seat_no)
            self.booked_tickets[user] = ticket
            return f"Ticket booked for {user}: Seat {seat_no}"
        return "Seat not available!"

    def cancel_ticket(self, user):
        if user in self.booked_tickets:
            seat_no = self.booked_tickets[user].seat_no
            self.theater.cancel_seat(seat_no)
            del self.booked_tickets[user]
            return f"Booking cancelled for {user}, seat {seat_no} restored."
        return "No booking found!"
