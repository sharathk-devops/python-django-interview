"""
Q3: Restaurant Table Booking — Slot Overlap Check (Target: ~4 minutes)

Context (inspired by Restaurant Table Booking System):
  Given existing confirmed bookings as a list of (start, end) hour tuples
  and a requested slot (req_start, req_end), return True if the slot is
  available, or False if it overlaps with any existing booking.
  Note: Back-to-back bookings like (18, 19) and (19, 20) are ALLOWED.

Sample Input / Output:
  existing = [(18, 19), (20, 22)]
  is_slot_available(existing, 19, 20)      -> True
  is_slot_available(existing, 18.5, 19.5)  -> False
"""


def is_slot_available(existing_bookings, req_start, req_end):
    # TODO: Validate input and check for overlapping intervals
    pass


if __name__ == "__main__":
    booked = [(18, 19), (20, 22)]
    print("19-20:", is_slot_available(booked, 19, 20))
    print("18.5-19.5:", is_slot_available(booked, 18.5, 19.5))
