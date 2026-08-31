# import all modules needed
import csv
from collections import Counter

def topStats(stat, year,userid):
    with open(f"utils/userlogs/{userid}.txt", newline='') as csvfile:
        reader = csv.reader(csvfile)
        
        # Counters to keep track of line, station, set, date, type, and station pair frequencies
        line_counter = Counter()
        station_counter = Counter()
        set_counter = Counter()
        date_counter = Counter()
        type_counter = Counter()
        pair_counter = Counter()

        # Process each row in the CSV
        print(f"Year: {year}")
        for row in reader:
            # Row format: LogID, Bus, NumberPlate, operator, Date, Route, Start, End, Type
            date = row[4]
            line = row[5]
            start_station = row[6]
            end_station = row[7]
            bus = row[1] 
            bus_type = row[8]
            pair = (start_station, end_station)

            # Only update counters if value is not 'unknown' or 'N/A' (case-insensitive)
            if line and line.lower() not in ['unknown', 'n/a']:
                line_counter.update([line])
            if start_station and start_station.lower() not in ['unknown', 'n/a']:
                station_counter.update([start_station])
            if end_station and end_station.lower() not in ['unknown', 'n/a']:
                station_counter.update([end_station])
            if bus and bus.lower() not in ['unknown', 'n/a']:
                set_counter.update([bus])
            if bus_type and bus_type.lower() not in ['unknown', 'n/a']:
                type_counter.update([bus_type])
            if date and date.lower() not in ['unknown', 'n/a']:
                date_counter.update([date])
            if (start_station and end_station and
                start_station.lower() not in ['unknown', 'n/a'] and
                end_station.lower() not in ['unknown', 'n/a']):
                pair_counter.update([pair])

        # Get the 10 most common entries
        most_common_lines = line_counter.most_common(100000)
        most_common_stations = station_counter.most_common(100000)
        most_common_sets = set_counter.most_common(100000)
        most_common_types = type_counter.most_common(100000)
        most_common_dates = date_counter.most_common(100000)
        most_common_pairs = pair_counter.most_common(100000)

        # Prepare the results as a list
        results = []
                
        # Append the most common stats to the results list
        if stat == "lines":
            for line, count in most_common_lines:
                results.append(f"{line}: {count} times")
        elif stat == "stations":
            for station, count in most_common_stations:
                results.append(f"{station}: {count} times")
        elif stat == "sets":
            for bus, count in most_common_sets:
                results.append(f"{bus}: {count} times")
        elif stat == "types":
            for bus_type, count in most_common_types:
                results.append(f"{bus_type}: {count} times")
        elif stat == "dates":
            for date, count in most_common_dates:
                results.append(f"{date}: {count} times")
        elif stat == "pairs":
            for (start, end), count in most_common_pairs:
                results.append(f"{start} to {end}: {count} times")

        print(results[0])
        return results