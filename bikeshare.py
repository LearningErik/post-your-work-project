import time
import pandas as pd
import numpy as np

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    # TO DO: get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs

    # definition of time periods and cities:
    def_months = ['all', 'january', 'february', 'march', 'april', 'may', 'june']
    def_days = ['all','monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
    def_cities = ['new york city', 'washington', 'chicago']


    city = input("Hello, would you like to see data for chicago, new york, or washington? ").lower()
    while city not in ['def_cities']:
        print("Couldn't interpret city name, please enter it again")
        city = input("Hello, would you like to see data for chicago, new york, or washington? ").lower()  
            
    # TO DO: get user input for month (all, january, february, ... , june)
#filter_type = ""
    month = input("Which month: all, january, february, march, april, may, june: ").lower()
    while month not in ['def_months']:
        print("Couldn't interpret valid month, please enter it again: all, january, february, march, april, may, june: ")
        month = input("Which month: all, january, february, march, april, may, june: ").lower()
 

    # TO DO: get user input for day of week (all, monday, tuesday, ... sunday)
    day = input("which day: 'all' 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday':").lower()
    while day not in  ['def_days']:
        print("Couldn't interpret valid day, please type in again: mon.-sun.")
        day = input("which day: 'all', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday':").lower()

       
    print('-'*40)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """
    df = pd.read_csv(CITY_DATA[city])
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df["End Time"] = pd.to_datetime(df["End Time"])
    df['month'] = df['Start Time'].dt.month
    df['day'] = df['Start Time'].dt.day_name()
    df['hour'] = df['Start Time'].dt.hour
           
    if month != 'all':
        months = ['january', 'february', 'march', 'april', 'may', 'june']
        month = months.index(month) + 1
        df = df[df['month'] == month]

    
    if day != 'all':
        df = df[df['day'] == day.title()]
    

    print(CITY_DATA[city])

    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # TO DO: display the most common month
    popular_month = df['month'].mode()[0]
    print("The most common month is: ", popular_month)

    # TO DO: display the most common day of week
    popular_day = df['day'].mode()[0]
    print("The most common day in a week is: ", popular_day)
    
    # TO DO: display the most common start hour
    popular_hour = df['hour'].mode()[0]
    print("The most common start hour is: ", popular_hour)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)
 

def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # TO DO: display most commonly used start station
    popular_start_station = df['Start Station'].mode()[0]
    print("The most common start station is: ", popular_start_station)

    # TO DO: display most commonly used end station
    popular_end_station = df['End Station'].mode()[0]
    print("The most common end station is: ", popular_end_station)

    # TO DO: display most frequent combination of start station and end station trip
    df["route"] = df["Start Station"].astype(str) + "-" + df["End Station"].astype(str);
      
    cr = df["route"].value_counts()
    most_common_route = cr.idxmax()         
    count_most_common_route = int(cr.max()) 
    print("The most most common route is {} with count {}: ".format(most_common_route, count_most_common_route))

    delta_time = time.time() - start_time       # Itroduction delta_time for calculation and use in the following
    print("\nThis took %s seconds." % (delta_timetime))   # original code: 
    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # TO DO: display total travel time
    df["reisezeit"] = df["End Time"] - df["Start Time"]
    total_travel_time = df["reisezeit"].sum()
    print("Total Traveltime is: ", total_travel_time)


    # TO DO: display mean travel time
    mean_travel_time = df["reisezeit"].mean()
    print("Mean Traveltime is: ", mean_travel_time)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # TO DO: Display counts of user types
    user_types = df['User Type'].value_counts()
    print("The counts of user types are: ", user_types)
    
    # TO DO: Display counts of gender      
    if 'Gender' in df.columns:
        geschl = df["Gender"].value_counts()
        print("The counts of gender are: ", geschl)
    else:
        print("Gender not in dataset")

        
    # TO DO: Display earliest, most recent, and most common year of birth
    if 'Birth Year' in df.columns:
        earliest_birth_year = df["Birth Year"].min()
        print("The earliest birth year is: ", earliest_birth_year)
        most_recent_birth_year = df["Birth Year"].max()
        print("The recent birth year is: ", most_recent_birth_year)
        most_common_birth_year = df["Birth Year"].mode()[0]
        print("The most common birth year is: ", most_common_birth_year)
    else:
        print("Birth Date not in dataset")
    
    
    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)

    
    # -------------------------------------------------------------   
def display_raw_data(df):
    index = 0
    
    while True:
        answer = input("Would you like to see five rows of the raw data? (yes/no) ").strip().lower()
        
        if answer != "yes":
            print("End: no raw data displayed.")
            break

        print(df.iloc[index:index+5])
        index += 5

        if index >= len(df):
            print("No further data available.")
            break

    # ----------------------------------------------------------------
# mainblock of how the program is executed 
def main():
    while True:
        
        city, month, day = get_filters()
        df = load_data(city, month, day)
               
        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)
        display_raw_data(df)
        
        
        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
	main()
