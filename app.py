
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="Hotel Room Booking", layout="wide")

st.title("🏨 HOTEL ROOM BOOKING SYSTEM")
st.write("Welcome! Book your comfortable hotel room here.")

# Room prices
prices = {
    "Standard Room": 1500,
    "Deluxe Room": 2500,
    "Suite Room": 4000
}

# Load booking data
if os.path.exists("bookings.csv"):
    bookings = pd.read_csv("bookings.csv")
else:
    bookings = pd.DataFrame(columns=[
        "Customer Name", "Phone", "Hotel",
        "Room Type", "Rooms", "Check In",
        "Check Out", "Days", "Total Amount"
    ])

# Sidebar
menu = st.sidebar.selectbox(
    "Menu",
    ["Home", "Book Room", "View Bookings", "Analysis"]
)

# Home
if menu == "Home":
    st.header("Welcome to Our Hotel")

    col1, col2, col3 = st.columns(3)

    col1.metric("Available Room Types", 3)
    col2.metric("Room Starting Price", "₹1500")
    col3.metric("Total Bookings", len(bookings))

    st.subheader("Our Room Types")

    for room, price in prices.items():
        st.write(f"🛏️ **{room}** - ₹{price} per day")

# Book Room
elif menu == "Book Room":

    st.header("Book Your Room")

    with st.form("booking_form"):

        name = st.text_input("Customer Name")
        phone = st.text_input("Phone Number")

        hotel = st.selectbox(
            "Select Hotel",
            ["City Hotel", "Resort Hotel"]
        )

        room = st.selectbox(
            "Select Room Type",
            list(prices.keys())
        )

        rooms = st.number_input(
            "Number of Rooms",
            min_value=1,
            max_value=10,
            value=1
        )

        checkin = st.date_input("Check-in Date")
        checkout = st.date_input("Check-out Date")

        submitted = st.form_submit_button("Confirm Booking")

        if submitted:

            if not name.strip() or not phone.strip():
                st.error("Please enter customer details.")

            elif not phone.isdigit() or len(phone) != 10:
                st.error("Enter a valid 10-digit phone number.")

            elif checkout <= checkin:
                st.error("Check-out must be after check-in.")

            else:
                days = (checkout - checkin).days
                total = prices[room] * rooms * days

                new_booking = pd.DataFrame([{
                    "Customer Name": name,
                    "Phone": phone,
                    "Hotel": hotel,
                    "Room Type": room,
                    "Rooms": rooms,
                    "Check In": str(checkin),
                    "Check Out": str(checkout),
                    "Days": days,
                    "Total Amount": total
                }])

                bookings = pd.concat(
                    [bookings, new_booking],
                    ignore_index=True
                )

                bookings.to_csv("bookings.csv", index=False)

                st.success("Room booked successfully!")

                st.subheader("Booking Confirmation")
                st.write("Customer Name:", name)
                st.write("Hotel:", hotel)
                st.write("Room Type:", room)
                st.write("Number of Rooms:", rooms)
                st.write("Total Days:", days)
                st.write("Total Amount: ₹", total)

# View Bookings
elif menu == "View Bookings":

    st.header("Customer Booking Details")

    if len(bookings) > 0:
        st.dataframe(bookings, use_container_width=True)
    else:
        st.info("No bookings available.")

# Analysis
elif menu == "Analysis":

    st.header("Booking Analysis")

    if len(bookings) > 0:

        col1, col2 = st.columns(2)

        col1.metric("Total Bookings", len(bookings))

        col2.metric(
            "Total Revenue",
            "₹" + str(bookings["Total Amount"].sum())
        )

        st.subheader("Room Type Booking Chart")

        fig, ax = plt.subplots()

        bookings["Room Type"].value_counts().plot(
            kind="bar", ax=ax
        )

        ax.set_xlabel("Room Type")
        ax.set_ylabel("Number of Bookings")

        st.pyplot(fig)

    else:
        st.info("No booking data available for analysis.")
