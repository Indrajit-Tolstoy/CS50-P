# mon = [
#     "January",
#     "February",
#     "March",
#     "April",
#     "May",
#     "June",
#     "July",
#     "August",
#     "September",
#     "October",
#     "November",
#     "December"
# ]
# from datetime import datetime
# def main():
#     user_date = input("Date:")
#     print(convert(user_date))
    

# def convert(date):
#     potential_formats = {
#         "%B %d, %Y": "Full Month Name (e.g., September 8, 1636)",
#         "%m/%d/%Y": "Slash separated (e.g., 9/8/1636)"
#     }
    
#     for fmt, label in potential_formats.items():
#         try:
#             datetime.strptime(date, fmt)
#             return f"Format detected: {label}"
#         except ValueError:
#             continue
    

# main()


from datetime import datetime
def main():
    while True:
        user_date = input("Date:").strip()
        converted = convert(user_date)
        if converted:
            print(converted)
            break

def convert(date):
    try:
        parsed = datetime.strptime(date, "%B %d,%Y")
        return parsed.strftime("%Y-%m-%d")
    except ValueError:
        pass

    try:
        month, day, year = date.split("/")
        if not(month.isdigit() and day.isdigit() and year.isdigit()):
            return None
        month = int(month)
        day = int(day)
        year = int(year)

        if month<1 or month>12 or day<1 or day>31:
            return None
        return f"{year:04d}-{month:02d}-{day:02d}"

    except ValueError:
        return None

main()

