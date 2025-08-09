

from parse import get_flights

def main():
    flights = get_flights()
    for flight in flights:
        print(flight)

if __name__ == "__main__":
    main()
