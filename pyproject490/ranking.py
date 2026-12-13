def load_records():
    records = []
    file = open("courier.txt", "r")
    for line in file:
        line = line.strip()
        if line != "":
            parts = line.split(",")
            records.append(parts)
    file.close()
    return records


def count_cities(records):
    counts = {}
    for item in records:
        city = item[1]
        if city in counts:
            counts[city] = counts[city]+ 1
        else:
            counts[city] = 1
    return counts


def show_top_5():
    records = load_records()
    counts = count_cities(records)

    # Sort by count (high to low), then by city name (A to Z) for ties
    ranked = sorted(counts.items(), key=lambda x: (-x[1], x[0]))

    # Slice [:5] shows top 5, or all of them if fewer than 5
    top_5 = ranked[:5]

    print("Top 5 Destination Cities:")
    rank = 0
    for city, total in top_5:
        rank=rank+1
        print(rank, "-", city, ":", total, "parcels")
        