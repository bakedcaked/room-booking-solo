# Room Booker

## What we are building
Staff can book a meeting room for a time slot and see when rooms are free,
in a simple web page. A room is never double-booked, even when two people
book at the same moment.

## Who it is for
Staff in one office who book rooms for meetings of 2 to 20 people.

## In scope
- Create and list rooms, each with a name and a capacity
- Book a room for a time slot, with a clear message if the room is taken
- See your own bookings and cancel one
- A web page for each of these

## Stretch goals (only if time allows)
- See when a room is free on a given day
- Find a room that fits a group at a given time

## Out of scope (this iteration)
- Sign-in. The page asks for your name and sends it in an `X-User` header
- Recurring bookings
- Calendar sync
- Mobile apps

## Open questions
- What are business hours? (owner: facilitator)
- Can a booking start on the half hour, or the quarter hour? (owner: facilitator)
- What is the longest allowed booking? (owner: facilitator)
- What happens to bookings when a room is removed? (owner: facilitator)
