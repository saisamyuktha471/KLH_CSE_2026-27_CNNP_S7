
import sys

def run_skill(name, stage):
    print(f"\nSkill 18 | {name} | Step {stage:02d} | Offline Python lab")

    if stage == 1:
        print("PC1  S1  access VLAN 10")
        print("PC2  S2  access VLAN 10")
        print("PC3  S1  access VLAN 20")
        print("PC4  S2  access VLAN 20")

    elif stage == 2:
        print("Allowed IDs: [10, 20]")
        print("PC1 -> PC2   delivered")
        print("PC3 -> PC4   delivered")
        print("PC1 -> PC4   separate VLANs")

    elif stage == 3:
        print("S1: priority 4096   root path cost 0")
        print("S2: priority 8192   root path cost 4")
        print("S3: priority 12288  root path cost 4")
        print("Root bridge: S1")

    elif stage == 4:
        print("S1 designated -> S2 root / forwarding")
        print("S1 designated -> S3 root / forwarding")
        print("S2 designated -> S3 alternate / discarding")

    elif stage == 5:
        print("S1 designated -> S2 root / forwarding")
        print("S2 designated -> S3 root / forwarding")
        print("S3 root cost: 4 -> 8")
        print("S3 now reaches S1 via S2")

    elif stage == 6:
        print("active  active   1000/1000 Mbps  bundled")
        print("active  passive  1000/1000 Mbps  bundled")
        print("passive passive  1000/1000 Mbps  excluded")
        print("active  passive  1000/100 Mbps   excluded")

    elif stage == 7:
        print("Offered flows (Mbit/s): [310, 260, 220, 180, 160, 90]")
        print("2 member(s): load [690, 530]   served 1220 Mbit/s")
        print("1 member(s): load [1220]       served 1000 Mbit/s")

    elif stage == 8:
        print("Proposed distance: 115 m")
        print("Copper          margin -15 m   too long")
        print("Fibre           margin +435 m  within budget")

    elif stage == 9:
        print("Trunk UP  Allowed IDs: [10]")
        print("PC1 -> PC2: delivered")
        print("PC3 -> PC4: filtered on trunk")

    elif stage == 10:
        print("Allowed IDs: [10, 20]")
        print("PC1 -> PC2   delivered")
        print("PC3 -> PC4   delivered")
        print("PC1 -> PC4   separate VLANs")

        print("\nRESULT — Restoring VLAN 20 repaired the second path.")
        print("S3 used S2 after the link failure.")
        print("With two active members the bundle carried 1,220 Mbit/s,")
        print("compared with 1,000 Mbit/s after a member failed.")

    else:
        print("Invalid stage. Enter a number from 1 to 10.")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python skill18.py Name Stage")
    else:
        student_name = sys.argv[1]
        try:
            stage_number = int(sys.argv[2])
            run_skill(student_name, stage_number)
        except ValueError:
            print("Stage must be a number from 1 to 10.")
