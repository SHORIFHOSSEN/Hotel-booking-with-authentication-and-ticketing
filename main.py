import pandas as pd

df = pd.read_csv("hotels.csv")


class Hotel:
    def __init__(self,hotel_id):
        self.hotel_id = hotel_id
    def book(self):
        pass
    def available(self):
        """Check the hotel is available"""
        availability = df.loc[df["id"] == self.hotel_id,"available"].squeeze()
        if availability == "yes":
            return True
        else:
            return False
        pass


class ReservationTicket:
    def __int__(self,customer_name,hotel_object):
        pass

    def generate(self):
        pass


print(df)
hotel_Id = input("Enter the id of the hotel: ")
hotel = Hotel(hotel_Id)

if hotel.available():
    hotel.book()
    name = input("Enter your name: ")
    reservation_ticket = ReservationTicket(name,hotel)
    print(reservation_ticket.generate())
else:
    print("Hotel is not free.")