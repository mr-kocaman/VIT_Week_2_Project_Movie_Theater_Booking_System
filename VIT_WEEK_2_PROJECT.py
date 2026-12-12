# VIT WEEK 2 PROJECT 
########## Movie Theater Booking System

# Step 1: Data Structures

movies = {}

customers = {}

snack_menu = {
    "Popcorn (Small)" : 4.50,
    "Popcorn (Medium)" : 5.20,
    "Popcorn (Large)" : 6.00,
    "Cola" : 3.50,
    "Water" : 2.00,
    "Ice Tea" : 3.60,
    "Nachos" : 5.00,
    "Chocolate Bar" : 4.30,
    "Cookies" : 5.10
}

fee_rates = (0.05, 0.02, 0.01)

tickets_sold = {}

current_order = {}


# Why do we use dictionaries? 
# - A dict stores data in key-value pairs. 
# - It allows us to organize related information.
# - We can access values using their keys. 
# - For example, in our movie dictionary, we van 
#store the movie titke, genres, ticket prices and showtimes.
# A dictionary makes it easier to organize and access movie information.

# Why fee_rates is tuple?
# We use a tuple for fee rates because they should not change during program execution.
# Different countries may have different fee rates, but the rates for each country
#remain fixed in our program.
# If we need to support different countries, we can store their fee rates separatly
#in a dictionary.

# Test Data
def setup_data():

    # Add customers
    customers.update({
        "Ozcan Kocaman": [],
        "Berkant Aktas": [],
        "Alex Johnson": [],
        "Sarah Wilson": []
    })

    # Add movies
    movies.update({
        "Inception": {
            "genres": {"Sci-Fi", "Thriller", "Action"},
            "showtimes": [
                {"time": "13:00", "price": 8.0, "total_seats": 100, "available_seats": 100},
                {"time": "17:00", "price": 10.0, "total_seats": 100, "available_seats": 100},
                {"time": "20:30", "price": 12.0, "total_seats": 80, "available_seats": 80}
            ]
        },

        "Interstellar": {
            "genres": {"Sci-Fi", "Drama", "Adventure"},
            "showtimes": [
                {"time": "12:00", "price": 9.0, "total_seats": 90, "available_seats": 90},
                {"time": "16:00", "price": 11.0, "total_seats": 90, "available_seats": 90},
                {"time": "20:00", "price": 13.0, "total_seats": 70, "available_seats": 70}
            ]
        },

        "The Dark Knight": {
            "genres": {"Action", "Crime", "Drama"},
            "showtimes": [
                {"time": "14:00", "price": 7.0, "total_seats": 120, "available_seats": 120},
                {"time": "18:00", "price": 9.0, "total_seats": 120, "available_seats": 120},
                {"time": "21:00", "price": 11.0, "total_seats": 100, "available_seats": 100}
            ]
        },

        "The Conjuring": {
            "genres": {"Horror", "Mystery", "Thriller"},
            "showtimes": [
                {"time": "15:00", "price": 8.0, "total_seats": 80, "available_seats": 80},
                {"time": "19:00", "price": 10.0, "total_seats": 80, "available_seats": 80},
                {"time": "22:00", "price": 12.0, "total_seats": 60, "available_seats": 60}
            ]
        },

        "The Grand Budapest Hotel": {
            "genres": {"Comedy", "Drama", "Adventure"},
            "showtimes": [
                {"time": "11:00", "price": 6.0, "total_seats": 70, "available_seats": 70},
                {"time": "16:30", "price": 8.0, "total_seats": 70, "available_seats": 70},
                {"time": "20:00", "price": 9.0, "total_seats": 60, "available_seats": 60}
            ]
        }
    })

    print("Initial data loaded successfully!")

setup_data()


# Step 2: Managing Movies
# 1. Ask for the movie title.
# 2. Check if the movie already exists.
# 3. Ask for the movie genres. 
# 4. Store genres in a set a prevent duplicates.
# 5. Create an empty list for showtimes
# 6. Save the movie in the movies dictionary
# 7. Display a success message.

def add_movie():
    title = input("Enter movie title: ")
    if title in movies:
        print("This movie already exists!")
    else:
        movies[title] = {
            "genres" : set(),
            "showtimes" : []
        }
        genres = input("Enter movie gentres separated by commas: ")
        genre_list = genres.split(",")

        for genre in genre_list:
            movies[title]["genres"].add(genre.strip().title())
        
        print("Movie added seccessfully!")
        print("Movie title: ", title)
        print("Movie genres: ", movies[title]["genres"])

add_movie()

# Movie: Inception
# Genres: {'Sci-Fi', 'Action', 'Thriller'}

# Movie: Interstellar
# Genres: {'Sci-Fi', 'Adventure', 'Drama'}

# Movie: The Dark Knight
# Genres: {'Action', 'Drama', 'Crime'}

# Movie: The Conjuring
# Genres: {'Mystery', 'Horror', 'Thriller'}

# Movie: The Grand Budapest Hotel 
# Genres: {'Comedy', 'Adventure', 'Drama'}



# Adding Showtimes
# Start time: The movie's starting time.
# Ticket price: The price of one ticket.
# Total seats: The total number of seats in the auditorium.
# Available seats : 

# Create the add_showtin() function
# 1. Ask the movie title.
# 2. Check if the movie exists. 
# 3. Ask for the showtime.
# 4. Ask for the ticket price.
# 5. Ask for the auditorium capacity.
# 6. Add the showtime to movie.
# 7. Display a success message. 

def add_showtime():
    title = input("Enter movie title: ")
    if title not in movies:
        print("Movie not found!")
    else:
        time = input("Enter showtime: ")
        price = input("Enter ticket price: ")
        total_seats = int(input("Enter auditorium capaciry: "))

        showtime = {
            "time" : time,
            "price" : price,
            "total_seats" : total_seats,
            "available_seats" : total_seats
        }

        movies[title]["showtimes"].append(showtime)
        print("Showtime added successfully!")

add_showtime()



# Adding display_movies()
# The purpose of this function is to display all movies currently available in our cinema system.
# It's shows :
# Movie title 
# Movie genres 
# Showtime
# Ticket price
# Available seats

def display_movies():
    for title, details in movies.items():
        print("\nMovie:", title)
        print("Genres:", details["genres"])

        for showtime in details["showtimes"]:
            print("Time:", showtime["time"])
            print("Price: €", showtime["price"])
            print("Available seats:", showtime["available_seats"])

display_movies()

# Movie: Inception
# Genres: {'Sci-Fi', 'Action', 'Thriller'}
# Time: 13:00
# Price: € 8
# Available seats: 100
# Time: 17:00
# Price: € 10
# Available seats: 100
# Time: 20:30
# Price: € 12
# Available seats: 80

# Movie: Interstellar
# Genres: {'Sci-Fi', 'Adventure', 'Drama'}
# Time: 12:00
# Price: € 9
# Available seats: 90
# Time: 16:00
# Price: € 11
# Available seats: 90
# Time: 20:00
# Price: € 13
# Available seats: 70

# Movie: The Dark Knight
# Genres: {'Action', 'Drama', 'Crime'}
# Time: 14:00
# Price: € 7
# Available seats: 120
# Time: 18:00
# Price: € 9
# Available seats: 120
# Time: 21:00
# Price: € 11
# Available seats: 100

# Movie: The Conjuring
# Genres: {'Mystery', 'Horror', 'Thriller'}
# Time: 15:00
# Price: € 8
# Available seats: 80
# Time: 19:00
# Price: € 10
# Available seats: 80
# Time: 22:00
# Price: € 12
# Available seats: 60

# Movie: The Grand Budapest Hotel 
# Genres: {'Comedy', 'Adventure', 'Drama'}
# Time: 11:00
# Price: € 6
# Available seats: 70
# Time: 16:30
# Price: € 8
# Available seats: 70
# Time: 20:00
# Price: € 9
# Available seats: 60



# Step 3: Find Movies by Genre
# The purpose of this function is to find and display movies that belong to a specific genre. 

def find_movies_by_genre():
    genre = input("Enter movie genre: ").strip().title()

    matching_movies = list(
        filter(
            lambda title: genre in movies[title]["genres"],
            movies
        )
    )
    if matching_movies:
        print("\nMovies in", genre, "genre:")
        for title in matching_movies:
            print("-", title)
    else:
        print("No movies found in this genre!")

find_movies_by_genre()


# Enter movie genre: Comedy
# Movies in Comedy genre:
# - The Grand Budapest Hotel


# Enter movie genre: Drama
# Movies in Drama genre:
# - Interstellar
# - The Dark Knight
# - The Grand Budapest Hotel



# Find Movies by Maximum Ticket Price
# The purpose of this function is to find movies with at least one showtime 
# whose ticket price is equal to or lower than a specifed maximum price.

def find_movies_by_price():
    max_price = float(input("Enter your maximum ticket price: €"))

    matching_movies = list(
        filter(
            lambda title: any(
                float(showtime["price"]) <= max_price
                for showtime in movies[title]["showtimes"]
            ),
            movies
        )
    )

    if matching_movies:
        print("\nMovies under or equal to €", max_price)
        for title in matching_movies:
            print("-", title)
    else:
        print("No movies found within this price range!")
find_movies_by_price()



# Step 4: Booking Tickets
# Create a costumer
# First, we need a function to register customers. 
# A customer must exist in our costomers dictionary before booking tickets.

def add_customer():
    first_name = input("Enter customer's first name: ").strip().title()
    last_name = input("Enter customer's last name: ").strip().title()

    full_name = first_name + " " + last_name

    if full_name in customers:
        print("Customer already exists!")
    elif first_name == "" or last_name == "":
        print("Customer's first name or last name connot be empty!")
    else:
        customers[full_name] = []
        print("Customer added successfully!")
add_customer()


# In this step, customers will be able to:
# 1. Select their name.
# 2. Choose a movie.
# 3. Selecet a showtime.
# 4. Enter the number of tickets.
# 5. Check whether enough seats are available
# 6. Add the booking to the current order.


def book_tickets():
    global current_order
    customer_name = input("Enter customer's full name: ").strip().title()

    if customer_name not in customers:
        print("Customer not found!")
        return

    movie_title = input("Enter movie title: ").strip().title()

    if movie_title not in movies:
        print("Movie not found!")
        return

    showtimes = movies[movie_title]["showtimes"]

    if not showtimes:
        print("No showtimes available for this movie!")
        return

    print("\nAvailable showtimes:")

    for index, showtime in enumerate(showtimes, start=1):
        print(
            f"{index}. {showtime['time']} | "
            f"Price: €{float(showtime['price']):.2f} | "
            f"Available seats: {showtime['available_seats']}"
        )

    choice = input("Choose showtime number: ")

    if not choice.isdigit():
        print("Invalid showtime selection!")
        return

    choice = int(choice)

    if choice < 1 or choice > len(showtimes):
        print("Invalid showtime selection! Please enter a showtime number not a time.")
        return

    showtime_index = choice - 1
    selected_showtime = showtimes[showtime_index]

    seats_input = input("How many tickets do you want? ")

    if not seats_input.isdigit() or int(seats_input) <= 0:
        print("Please enter a valid number of tickets!")
        return

    seats = int(seats_input)

    if seats > selected_showtime["available_seats"]:
        print("Not enough seats available!")
        return

    ticket_price = float(selected_showtime["price"])
    ticket_subtotal = seats * ticket_price

    current_order = {
        "customer": customer_name,
        "movie": movie_title,
        "showtime_index": showtime_index,
        "showtime": selected_showtime["time"],
        "tickets": seats,
        "ticket_price": ticket_price,
        "ticket_subtotal": ticket_subtotal,
        "snacks": {}
    }

    print("\nTickets added to current order successfully!")
    print("Customer:", customer_name)
    print("Movie:", movie_title)
    print("Showtime:", selected_showtime["time"])
    print("Number of tickets:", seats)
    print(f"Ticket subtotal: €{ticket_subtotal:.2f}")


book_tickets()



# Step 5: Snack Bar Orders 
# In this step, customers will be able to add snacks and drinks to their current ticket order. 

# Display snack menu:
def display_snack_menu():
    print("\n--- Snack Bar Menu ---")

    for item, price in snack_menu.items():
        print(f"{item}: €{float(price):.2f}")

display_snack_menu()


# Add snacks to current order:
def add_snack():
    global current_order
    if not current_order:
        print("Please book tickets before adding snacks!")
    display_snack_menu()
    snack_name = input("\nEnter snack name: ").strip().title()

    if snack_name not in snack_menu:
        print("Snack not found!")
        return
    
    quantity_input = input("Enter  quantity: ")

    if not quantity_input.isdigit() or int(quantity_input) <= 0:
        print("Please enter a valid quantity")
        return
    quantity = int(quantity_input)

    if snack_name in current_order["snacks"]:
        current_order["snacks"][snack_name] += quantity
    else:
        current_order["snacks"][snack_name] = quantity
    print(f"{quantity} x {snack_name} added successfully!")

add_snack()

# Display current snack order 
def display_snack_order():
    if not current_order or not current_order["snacks"]:
        print("No snacks added to this order!")
        return
    
    print("\n--- Current Snack Order ---")

    for item, quantity in current_order["snacks"].items():
        price = float(snack_menu[item])
        subtotal = price * quantity
        print(
            f"{item} x {quantity}   | "
            f"€{price:.2f} each     |"
            f"Subtotal: €{subtotal:.2f}"
        )

display_snack_order()



# Step 6: Checkout and Payment
# - Ticket subtotal
# - Snack subtotal
# - Service fee (5%)
# - Booking fee (2%)
# - City tax (1%)
# - Final payment
# - Itemized receipt


# Calculate Snack Subtotal
def calculate_snack_subtotal():
    if not current_order or not current_order["snacks"]:
        return 0.0

    snack_prices = list(
        map(
            lambda item: float(snack_menu[item]) * current_order["snacks"][item],
            current_order["snacks"]
        )
    )

    from functools import reduce

    return reduce(lambda total, price: total + price, snack_prices, 0.0)
calculate_snack_subtotal()

# Create the Recursive Fee Calculator
# Your assignment specifically requires the fees to be calculated recursively.
# The fees must be applied in this order:
# 1. Service fee: 5%
# 2. Booking fee: 2%
# 3. City tax: 1%
# Each fee is calculated on the updated total from the previous step.

def calculate_fees(total, fee_rates, index=0):
    if index == len(fee_rates):
        return total

    updated_total = total * (1 + fee_rates[index])

    return calculate_fees(updated_total, fee_rates, index + 1)


# Create the Checkout Function
# Now we combine the ticket subtotal, snack subtotal and fees.
def checkout():
    if not current_order:
        print("No active order found!")
        return

    ticket_subtotal = current_order["ticket_subtotal"]
    snack_subtotal = calculate_snack_subtotal()

    subtotal = ticket_subtotal + snack_subtotal

    service_fee = subtotal * fee_rates[0]

    after_service = subtotal + service_fee

    booking_fee = after_service * fee_rates[1]

    after_booking = after_service + booking_fee

    city_tax = after_booking * fee_rates[2]

    final_total = calculate_fees(subtotal, fee_rates)

    print("\n--- Checkout Summary ---")
    print(f"Ticket subtotal: €{ticket_subtotal:.2f}")
    print(f"Snack subtotal: €{snack_subtotal:.2f}")
    print(f"Subtotal: €{subtotal:.2f}")
    print(f"Service fee (5%): €{service_fee:.2f}")
    print(f"Booking fee (2%): €{booking_fee:.2f}")
    print(f"City tax (1%): €{city_tax:.2f}")
    print(f"Final total: €{final_total:.2f}")

checkout()

# Update Available Seats
# After checkout, we need to reduce the number of available seats.
def update_seat_availability():
    movie_title = current_order["movie"]
    showtime_index = current_order["showtime_index"]
    tickets = current_order["tickets"]

    selected_showtime = movies[movie_title]["showtimes"][showtime_index]

    selected_showtime["available_seats"] -= tickets

    print("Seat availability updated successfully!")

update_seat_availability()

# Complete Checkout Function
# First, replace your existing checkout() function with this complete version:

def checkout():
    if not current_order:
        print("No active order found!")
        return

    # Step 1: Calculate subtotals
    ticket_subtotal = current_order["ticket_subtotal"]
    snack_subtotal = calculate_snack_subtotal()

    subtotal = ticket_subtotal + snack_subtotal

    # Step 2: Calculate individual fees
    service_fee = subtotal * fee_rates[0]
    after_service = subtotal + service_fee

    booking_fee = after_service * fee_rates[1]
    after_booking = after_service + booking_fee

    city_tax = after_booking * fee_rates[2]

    # Step 3: Calculate final total recursively
    final_total = calculate_fees(subtotal, fee_rates)

    # Step 4: Display payment summary
    print("\n--- Checkout Summary ---")
    print(f"Ticket subtotal: €{ticket_subtotal:.2f}")
    print(f"Snack subtotal: €{snack_subtotal:.2f}")
    print(f"Subtotal: €{subtotal:.2f}")
    print(f"Service fee (5%): €{service_fee:.2f}")
    print(f"Booking fee (2%): €{booking_fee:.2f}")
    print(f"City tax (1%): €{city_tax:.2f}")
    print(f"Final total: €{final_total:.2f}")

    # Step 5: Confirm payment
    confirmation = input("\nConfirm payment? (yes/no): ").strip().lower()

    if confirmation != "yes":
        print("Payment cancelled. Your order is still active.")
        return

    # Step 6: Update available seats
    movie_title = current_order["movie"]
    showtime_index = current_order["showtime_index"]
    tickets = current_order["tickets"]

    selected_showtime = movies[movie_title]["showtimes"][showtime_index]

    if tickets > selected_showtime["available_seats"]:
        print("Not enough seats available anymore!")
        return

    selected_showtime["available_seats"] -= tickets

    # Step 7: Update ticket sales
    if movie_title in tickets_sold:
        tickets_sold[movie_title] += tickets
    else:
        tickets_sold[movie_title] = tickets

    # Step 8: Save customer history
    customer_name = current_order["customer"]

    order_record = {
        "movie": movie_title,
        "showtime": current_order["showtime"],
        "tickets": tickets,
        "ticket_subtotal": ticket_subtotal,
        "snacks": current_order["snacks"].copy(),
        "snack_subtotal": snack_subtotal,
        "final_total": final_total
    }

    customers[customer_name].append(order_record)

    # Step 9: Display receipt
    print("\n========== FINAL RECEIPT ==========")
    print("Customer:", customer_name)
    print("Movie:", movie_title)
    print("Showtime:", current_order["showtime"])
    print("Tickets:", tickets)

    print("\nSnacks:")

    for item, quantity in current_order["snacks"].items():
        print(f"{item} x {quantity}")

    print(f"\nTicket subtotal: €{ticket_subtotal:.2f}")
    print(f"Snack subtotal: €{snack_subtotal:.2f}")
    print(f"Service fee: €{service_fee:.2f}")
    print(f"Booking fee: €{booking_fee:.2f}")
    print(f"City tax: €{city_tax:.2f}")
    print(f"FINAL TOTAL: €{final_total:.2f}")

    print("\nPayment completed successfully!")

    # Step 10: Clear current order
    current_order.clear()

checkout()

# Step 7 – Customer History
# Now let's create a function to display previous purchases.


def display_customer_history():
    customer_name = input("Enter customer full name: ").strip().title()

    if customer_name not in customers:
        print("Customer not found!")
        return

    history = customers[customer_name]

    if not history:
        print("No purchase history found!")
        return

    print(f"\n--- Purchase History: {customer_name} ---")

    for index, order in enumerate(history, start=1):
        print(f"\nOrder {index}")
        print("Movie:", order["movie"])
        print("Showtime:", order["showtime"])
        print("Tickets:", order["tickets"])
        print(f"Ticket subtotal: €{order['ticket_subtotal']:.2f}")
        print(f"Snack subtotal: €{order['snack_subtotal']:.2f}")
        print(f"Final total: €{order['final_total']:.2f}")

        print("Snacks:", order["snacks"])
display_customer_history()


# Step 8 – Movie Popularity Report
# The assignment requires ranking movies according to tickets sold.

def popularity_report():
    if not tickets_sold:
        print("No ticket sales recorded yet!")
        return

    sorted_movies = sorted(
        tickets_sold.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("\n--- Movie Popularity Report ---")

    for rank, (movie, sales) in enumerate(sorted_movies, start=1):
        print(f"{rank}. {movie} - {sales} tickets sold")
popularity_report()