
import sys
import math
import random

def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "Sahiti"
    stage = int(sys.argv[2]) if len(sys.argv) > 2 else 1

    frequency = 2400
    distance = 60
    tx_power = 17
    tx_gain = 2
    rx_gain = 2
    cable_loss = 3
    noise_floor = -95

    mcs = [
        (0, 4, 6.5),
        (1, 7, 13.0),
        (2, 10, 19.5),
        (3, 13, 26.0),
        (4, 17, 39.0),
        (5, 21, 52.0),
        (6, 24, 58.5),
        (7, 27, 65.0)
    ]

    def path_loss(d):
        return 32.44 + 20 * math.log10(frequency) + 20 * math.log10(d / 1000)

    def get_snr(extra_loss=0):
        loss = path_loss(distance)
        rx = tx_power + tx_gain + rx_gain - cable_loss - loss - extra_loss
        return rx, rx - noise_floor

    def select_mcs(snr):
        selected = None
        for index, threshold, rate in mcs:
            if snr >= threshold:
                selected = (index, rate)
        return selected

    def airtime(rate, payload=1200):
        bits = (payload + 34) * 8 + 16 + 6
        symbols = math.ceil(bits / (rate * 4))
        return symbols * 4 + 36, symbols

    print(f"Skill 19 | {name} | Step {stage:02d} | Offline Python lab")

    if stage == 1:
        print("Carrier 2400 MHz   distance 60 m")
        print("Transmit power 17 dBm   antenna gains +2, +2 dBi")
        print("Other losses 3 dB   noise floor -95 dBm")

    elif stage == 2:
        for d in [30, 60, 120]:
            distance = d
            print(f"{d:3} m    path loss {path_loss(d):.2f} dB")

    elif stage == 3:
        loss = path_loss(distance)
        rx, snr = get_snr()
        print(f"Received level = 17 + 2 + 2 - 3 - {loss:.2f} dBm")
        print(f"Rx power = {rx:.2f} dBm")
        print(f"Signal-to-noise ratio = {snr:.2f} dB")

    elif stage == 4:
        print("MCS   Min SNR (dB)   PHY rate (Mbit/s)")
        print("--------------------------------------")
        for index, threshold, rate in mcs:
            print(f"{index:<5} {threshold:<15} {rate:.1f}")

    elif stage == 5:
        rx, baseline_snr = get_snr()
        print("Extra loss   SNR      Selected rate")
        for extra in [0, 8, 16, 24, 32, 40]:
            snr = baseline_snr - extra
            selected = select_mcs(snr)
            if selected:
                print(f"{extra:2} dB       {snr:6.2f} dB   MCS {selected[0]}   {selected[1]:.1f} Mbit/s")
            else:
                print(f"{extra:2} dB       {snr:6.2f} dB   OUTAGE")

    elif stage == 6:
        print("Application payload = 1200 bytes")
        print("Bits before coding = 9894")
        for index in [7, 5]:
            rate = mcs[index][2]
            total, symbols = airtime(rate)
            print(f"MCS {index}: {symbols} symbols, {total} us with preamble")

    elif stage == 7:
        difs = 34
        slot = 9
        backoff = 7.5 * slot
        sifs = 16
        ack = 28
        access = difs + backoff + sifs + ack
        print(f"DIFS {difs} us   backoff {backoff:.1f} us")
        print(f"SIFS {sifs} us   ACK {ack} us")
        print(f"Fixed and mean access cost = {access:.1f} us")
        total, _ = airtime(65.0)
        print(f"MCS 7 cycle = {total + access:.1f} us")

    elif stage == 8:
        access = 145.5
        print("MCS   PHY Mbps   Cycle us   Goodput Mbps")
        for index in [0, 2, 4, 6, 7]:
            rate = mcs[index][2]
            total, _ = airtime(rate)
            cycle = total + access
            goodput = (1200 * 8) / cycle
            print(f"{index:<5} {rate:<11.1f} {cycle:<10.1f} {goodput:.2f}")

    elif stage == 9:
        print("Packet size    Cycle time    Efficiency")
        for size in [100, 500, 1200]:
            total, _ = airtime(65.0, size)
            cycle = total + 145.5
            efficiency = (size * 8) / (cycle * 1000) * 100
            print(f"{size:<13} {cycle:<13.1f} {efficiency:.1f}%")

    elif stage == 10:
        random.seed(42)
        samples = [random.randint(0, 15) for _ in range(10000)]
        average = sum(samples) / len(samples)
        predicted = 337.5
        sampled = 270 + average * 9
        print("Random seed 42")
        print(f"Predicted {predicted:.2f} us   mean {sampled:.2f} us")
        print(f"Range {270 + min(samples)*9:.0f} to {270 + max(samples)*9:.0f} us")

    else:
        print("Invalid stage. Choose 1 to 10.")

if __name__ == "__main__":
    main()
