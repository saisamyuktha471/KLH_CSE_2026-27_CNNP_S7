
import sys
import itertools

# CNNP Skill 20
# Channel Planning, Airtime Fairness and Constrained Links

NAME = sys.argv[1] if len(sys.argv) > 1 else "Sahiti"

# Interference weights between access points
AP_PAIRS = [
    ("A", "B", 5),
    ("A", "C", 2),
    ("B", "C", 4),
    ("B", "D", 3),
    ("C", "D", 5),
    ("A", "D", 1)
]

# Client information
PAYLOAD_BYTES = 1200
OVERHEAD_US = 180
RATES = [6, 24, 54]


def interference(plan):
    total = 0
    conflicts = []

    aps = ["A", "B", "C", "D"]

    for a, b, weight in AP_PAIRS:
        i = aps.index(a)
        j = aps.index(b)

        if plan[i] == plan[j]:
            total += weight
            conflicts.append(a + b)

    return total, conflicts


def jain_index(values):
    n = len(values)
    return (sum(values) ** 2) / (n * sum(x ** 2 for x in values))


def stage1():
    print("Skill 20 |", NAME, "| Step 01 | Offline Python lab")

    for a, b, weight in AP_PAIRS:
        print(f"AP {a} and AP {b}   overlap weight {weight}")


def stage2():
    print("Skill 20 |", NAME, "| Step 02 | Offline Python lab")

    plan = (1, 1, 1, 1)
    cost, conflicts = interference(plan)

    print("Channels A B C D:", plan)
    print("Conflicts:", ", ".join(conflicts))
    print("Total cost =", cost)


def stage3():
    print("Skill 20 |", NAME, "| Step 03 | Offline Python lab")

    channels = [1, 6, 11]
    plans = list(itertools.product(channels, repeat=4))

    results = [(interference(p)[0], p) for p in plans]

    minimum = min(cost for cost, plan in results)
    best = [plan for cost, plan in results if cost == minimum]

    plan = best[0]
    cost, conflicts = interference(plan)

    print("Plans tested:", len(plans))
    print("Best (A,B,C,D) =", plan)
    print("Reuse:", conflicts, "cost", cost)
    print("Equally good plans:", len(best))


def stage4():
    print("Skill 20 |", NAME, "| Step 04 | Offline Python lab")

    channels = [1, 6]

    plans = list(itertools.product(channels, repeat=4))

    results = [(interference(p)[0], p) for p in plans]

    minimum = min(cost for cost, plan in results)

    best = [(cost, plan) for cost, plan in results
            if cost == minimum]

    for cost, plan in best:
        _, conflicts = interference(plan)
        print(plan, "pairs", len(conflicts), "cost", cost)


def stage5():
    print("Skill 20 |", NAME, "| Step 05 | Offline Python lab")

    payload_bits = PAYLOAD_BYTES * 8

    durations = []

    for i, rate in enumerate(RATES):
        duration = payload_bits / rate + OVERHEAD_US
        durations.append(duration)

        print(
            f"Client {i+1}   {rate} Mbps"
            f"   {duration:.2f} us per packet"
        )

    return durations


def stage6():
    print("Skill 20 |", NAME, "| Step 06 | Offline Python lab")

    durations = [
        PAYLOAD_BYTES * 8 / rate + OVERHEAD_US
        for rate in RATES
    ]

    total_time = sum(durations)

    airtime = [
        duration / total_time * 100
        for duration in durations
    ]

    packet_rate = PAYLOAD_BYTES * 8 / total_time

    for i in range(3):
        print(
            f"Client {i+1}: airtime {airtime[i]:.2f}%"
            f"   payload {packet_rate:.2f} Mbps"
        )

    print(f"Combined rate = {packet_rate * 3:.2f} Mbps")


def stage7():
    print("Skill 20 |", NAME, "| Step 07 | Offline Python lab")

    durations = [
        PAYLOAD_BYTES * 8 / rate + OVERHEAD_US
        for rate in RATES
    ]

    payload_rates = [
        PAYLOAD_BYTES * 8 * 1_000_000 / (3 * duration)
        / 1_000_000
        for duration in durations
    ]

    for i in range(3):
        print(
            f"Client {i+1}: airtime 33.33%"
            f"   payload {payload_rates[i]:.2f} Mbps"
        )

    print(f"Combined rate = {sum(payload_rates):.2f} Mbps")


def stage8():
    print("Skill 20 |", NAME, "| Step 08 | Offline Python lab")

    durations = [
        PAYLOAD_BYTES * 8 / rate + OVERHEAD_US
        for rate in RATES
    ]

    total = sum(durations)

    packet_airtime = [d / total for d in durations]
    packet_rates = [1, 1, 1]

    equal_airtime = [1 / 3, 1 / 3, 1 / 3]

    time_rates = [
        PAYLOAD_BYTES * 8 * 1_000_000 / (3 * d)
        / 1_000_000
        for d in durations
    ]

    print("Policy       Airtime index   Rate index")
    print(
        "Packets      ",
        f"{jain_index(packet_airtime):.4f}",
        f"        {jain_index(packet_rates):.4f}"
    )

    print(
        "Time         ",
        f"{jain_index(equal_airtime):.4f}",
        f"        {jain_index(time_rates):.4f}"
    )


def stage9():
    print("Skill 20 |", NAME, "| Step 09 | Offline Python lab")

    radio_rate = sum(
        PAYLOAD_BYTES * 8 * 1_000_000 /
        (3 * (PAYLOAD_BYTES * 8 / rate + OVERHEAD_US))
        / 1_000_000
        for rate in RATES
    )

    for backhaul in [8, 16, 24, 40]:
        delivered = min(radio_rate, backhaul)

        limit = "backhaul" if backhaul < radio_rate else "radio"

        print(
            f"Backhaul {backhaul:2} Mbps"
            f"   delivered {delivered:.2f} Mbps"
            f"   limit: {limit}"
        )


def stage10():
    print("Skill 20 |", NAME, "| Step 10 | Offline Python lab")

    payload_rates = [
        PAYLOAD_BYTES * 8 * 1_000_000 /
        (3 * (PAYLOAD_BYTES * 8 / rate + OVERHEAD_US))
        / 1_000_000
        for rate in RATES
    ]

    radio_rate = sum(payload_rates)
    backhaul = 8

    for i, rate in enumerate(payload_rates):
        share = rate / radio_rate * backhaul
        print(f"Client {i+1}   {share:.3f} Mbps")

    print(f"Total          {backhaul:.3f} Mbps")
    print(f"budget         {backhaul} Mbps")


# Execute the requested stage

stages = {
    1: stage1,
    2: stage2,
    3: stage3,
    4: stage4,
    5: stage5,
    6: stage6,
    7: stage7,
    8: stage8,
    9: stage9,
    10: stage10
}

if len(sys.argv) < 3:
    print("Usage: python skill20.py Sahiti <stage_number>")
    sys.exit(1)

try:
    step = int(sys.argv[2])

    if step in stages:
        stages[step]()
    else:
        print("Please enter a stage number between 1 and 10.")

except ValueError:
    print("Invalid stage number. Enter a number between 1 and 10.")
