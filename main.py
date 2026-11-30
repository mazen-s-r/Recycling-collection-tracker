#Class 1: stores one recycling collection record
class CollectionRecord:
    def __init__(self, rec_id, group, material, weight, week):
        self.rec_id = rec_id
        self.group = group
        self.material = material
        self.weight = weight
        self.week = week
# checks if the new values are valid before changing the record
    def update(self, group, material, weight, week):
        if group == "" or material == "" or weight <= 0 or week < 1 or week > 52:
            return False
        self.group = group
        self.material = material
        self.weight = weight
        self.week = week
        return True
#Class 2: stores a group's collection goal and calculates progress
class GroupTarget:
    def __init__(self, group, target):
        self.group = group
        self.target = target
# returns percentage completed and weight left (0 if already met)
    def calc_progress(self, collected):
        percent = round((collected / self.target) * 100, 2)
        needed = round(self.target - collected, 2)
        if needed < 0:
            needed = 0.0
        return percent, needed

# Class 3 : holds all records and targets and runs the 4 main features
class RecyclingTracker:
    def __init__(self):
        self.records = {}  # stores records using ID as the key
        self.targets = {}  # stores targets using group name as the key
        
#add a new record after checking all inputs
    def add_record(self, rec_id, group, material, weight, week):
        if rec_id == "" or group == "" or material == "":
            return "ID, group, and material cannot be empty."
        if rec_id in self.records:
            return "This ID already exists."
        if weight <= 0 or week < 1 or week > 52:
            return "Weight must be positive and week must be 1 to 52."
        self.records[rec_id] = CollectionRecord(rec_id, group, material, weight, week)
        return "Record added."
#edit an existing record without changing it if input is bad 
    def edit_record(self, rec_id, group, material, weight, week):
        if rec_id not in self.records:
            return "ID not found."
        if not self.records[rec_id].update(group, material, weight, week):
            return "Invalid input. Record was not changed."
        return "Record updated."
# delete a record by ID
    def delete_record(self, rec_id):
        if rec_id not in self.records:
            return "ID not found."
        del self.records[rec_id]
        return "Record deleted."
#search records by any field (empty keyword shows all)
    def search_records(self, word):
        word = word.lower()
        found = []
        for r in self.records.values():
            if word == "" or word in r.rec_id.lower() or word in r.group.lower() or word in r.material.lower() or word == str(r.week):
                found.append(r)
        return found
#totals by group and material, sorteh high to low, with ties
    def week_summary(self, start_w, end_w):
        if start_w < 1 or end_w > 52 or start_w > end_w:
            return None
        groups = {}
        materials = {}
#here we loop thru records and only sum the ones inside the week range
        for r in self.records.values():
            if start_w <= r.week <= end_w:
                groups[r.group] = groups.get(r.group, 0) + r.weight
                materials[r.material] = materials.get(r.material, 0) + r.weight
#put [total,group] in a list so sort(reverse=True) puts highest first 
        ranked = []
        for g in groups:
            ranked.append([round(groups[g], 2), g])
        ranked.sort(reverse=True)
#save or update a pos target for a grp
        top = []
        if len(ranked) > 0:
            highest = ranked[0][0]
            for item in ranked:
                if item[0] == highest:
                    top.append(item[1])
        return ranked, materials, top
#calculate prog % and weight needed for each ggrp
    def set_target(self, group, target):
        if group == "" or target <= 0:
            return "Group cannot be empty and target must be greater than 0."
        self.targets[group] = GroupTarget(group, target)
        return "Target saved."
#compare 2 weeks by grp (0 if missing) and overall
    def target_progress(self, start_w, end_w):
        if start_w < 1 or end_w > 52 or start_w > end_w:
            return None
        totals = {}
        for r in self.records.values():
            if start_w <= r.week <= end_w:
                totals[r.group] = totals.get(r.group, 0) + r.weight
#class 4: saves n loads records and targets using a txt file
        rows = []
        for g in self.targets:
            collected = round(totals.get(g, 0), 2)
            pct, needed = self.targets[g].calc_progress(collected)
            rows.append([g, collected, self.targets[g].target, pct, needed])
        return rows
#writes each record n target as 1 com-sep line
    def compare_weeks(self, w1, w2):
        if w1 < 1 or w1 > 52 or w2 < 1 or w2 > 52:
            return None
        t1, t2 = {}, {}
        groups = []
        for r in self.records.values():
            if r.week == w1:
                t1[r.group] = t1.get(r.group, 0) + r.weight
                if r.group not in groups:
                    groups.append(r.group)
            if r.week == w2:
                t2[r.group] = t2.get(r.group, 0) + r.weight
                if r.group not in groups:
                    groups.append(r.group)

        rows = []
        sum1, sum2 = 0, 0
        for g in groups:
            v1 = round(t1.get(g, 0), 2)
            v2 = round(t2.get(g, 0), 2)
            sum1 += v1
            sum2 += v2
            rows.append([g, v1, v2, round(v2 - v1, 2)])
        return rows, round(sum1, 2), round(sum2, 2), round(sum2 - sum1, 2)


class DataFile:
    def __init__(self, filename="data.txt"):
        self.filename = filename

    def save(self, tracker, filename):
        if filename == "":
            filename = self.filename
        f = open(filename, "w")
        for r in tracker.records.values():
            f.write(f"R,{r.rec_id},{r.group},{r.material},{r.weight},{r.week}\n")
        for t in tracker.targets.values():
            f.write(f"T,{t.group},{t.target}\n")
        f.close()
        return "Saved to " + filename
#reads the file and recreates CollectionRecord and Grouptarget objects

    def load(self, tracker, filename):
        if filename == "":
            filename = self.filename
        try:
            f = open(filename, "r")
            recs, tgts = {}, {}
            for line in f:
                p = line.strip().split(",")
                if len(p) == 6 and p[0] == "R":
                    recs[p[1]] = CollectionRecord(p[1], p[2], p[3], float(p[4]), int(p[5]))
                elif len(p) == 3 and p[0] == "T":
                    tgts[p[1]] = GroupTarget(p[1], float(p[2]))
            f.close()
            tracker.records = recs
            tracker.targets = tgts
            return f"Loaded {len(recs)} records and {len(tgts)} targets."
        except FileNotFoundError:
            return "File not found."
        except ValueError:
            return "File data is invalid."
#helper funct so bad number input does not do an error
def get_num(prompt, whole=False):
    while True:
        try:
            if whole:
                return int(input(prompt))
            else:
                return float(input(prompt))
        except ValueError:
            print("Invalid number, try again.")
#main console menu
def main():
    tracker = RecyclingTracker()
    df = DataFile()

    while True:
        print("\n1.Add  2.Edit  3.Delete  4.Search/View  5.Week Summary")
        print("6.Set Target  7.Target Progress  8.Compare Weeks  9.Save  10.Load  11.Exit")
        ch = input("Choice: ").strip()

        if ch == "1":
            print(tracker.add_record(input("ID: ").strip(), input("Group: ").strip(),
                  input("Material: ").strip(), get_num("Weight: "), get_num("Week (1-52): ", True)))
        elif ch == "2":
            rid = input("ID to edit: ").strip()
            if rid not in tracker.records:
                print("ID not found.")
            else:
                print(tracker.edit_record(rid, input("New group: ").strip(),
                      input("New material: ").strip(), get_num("New weight: "), get_num("New week (1-52): ", True)))
        elif ch == "3":
            print(tracker.delete_record(input("ID to delete: ").strip()))
        elif ch == "4":
            res = tracker.search_records(input("Search (press Enter for all): ").strip())
            if not res:
                print("No records found.")
            for r in res:
                print(f"{r.rec_id} | {r.group} | {r.material} | {r.weight} kg | Week {r.week}")
        elif ch == "5":
            ans = tracker.week_summary(get_num("Start week: ", True), get_num("End week: ", True))
            if ans is None:
                print("Invalid week range.")
            elif not ans[0]:
                print("No records in this range.")
            else:
                print("Groups (high to low):")
                for w, g in ans[0]:
                    print(f"  {g}: {w} kg")
                print("Top group(s):", ", ".join(ans[2]))
                print("Materials:")
                for m in ans[1]:
                    print(f"  {m}: {round(ans[1][m], 2)} kg")
        elif ch == "6":
            print(tracker.set_target(input("Group: ").strip(), get_num("Target weight: ")))
        elif ch == "7":
            res = tracker.target_progress(get_num("Start week: ", True), get_num("End week: ", True))
            if res is None:
                print("Invalid week range.")
            elif not res:
                print("No targets set.")
            else:
                for row in res:
                    print(f"{row[0]}: {row[1]}/{row[2]} kg ({row[3]}%) - Needed: {row[4]} kg")
        elif ch == "8":
            ans = tracker.compare_weeks(get_num("Week 1: ", True), get_num("Week 2: ", True))
            if ans is None:
                print("Weeks must be 1 to 52.")
            elif not ans[0]:
                print("No records in either week.")
            else:
                for r in ans[0]:
                    tag = "increase" if r[3] > 0 else ("decrease" if r[3] < 0 else "no change")
                    print(f"{r[0]}: W1={r[1]} | W2={r[2]} | Diff={r[3]} ({tag})")
                print(f"Overall: W1={ans[1]} | W2={ans[2]} | Diff={ans[3]}")
        elif ch == "9":
            print(df.save(tracker, input("File (Enter for data.txt): ").strip()))
        elif ch == "10":
            print(df.load(tracker, input("File (Enter for data.txt): ").strip()))
        elif ch == "11":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


main()
