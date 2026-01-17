def main():
    time = input("enter time: ")
    act_time = convert(time)
    if 7.0 <= act_time <= 8.0 :
        print("Breakfast time")
    elif 12.0 <= act_time <= 13.0 :
        print("Lunch time")
    elif 18.0 <= act_time <= 19.0 :
        print("Dinner time")
    

def convert(time):
    hr, min = time.split(":")       # : teke time k split korbe
    hr = int(hr)
    min = int(min)
    return hr + (min/60)        # convert 8:30 to 8.5


if __name__ == "__main__":
    main()