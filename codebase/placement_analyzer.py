import pandas as pd
import matplotlib.pyplot as plt

# Function to load CSV data
def load_data():
    try:
        df = pd.read_csv("placement.csv")
        df = df.drop_duplicates()

        df["Package_LPA"] = pd.to_numeric(
            df["Package_LPA"], errors="coerce"
        )

        df = df.dropna()

        return df

    except FileNotFoundError:
        print("Placement file not found!")
        return None


# Function to display placement summary
def placement_summary(df):
    print("\n----- PLACEMENT SUMMARY -----")

    print("Total Students:", len(df))
    print("Average Package:",
          round(df["Package_LPA"].mean(), 2), "LPA")

    print("Highest Package:",
          df["Package_LPA"].max(), "LPA")

    print("Lowest Package:",
          df["Package_LPA"].min(), "LPA")

    top_student = df.loc[df["Package_LPA"].idxmax()]

    print("Top Student:", top_student["Student"])
    print("Company:", top_student["Company"])


# Function for branch analysis
def branch_analysis(df):
    print("\n----- BRANCH ANALYSIS -----")

    print("\nStudents in Each Branch:")
    print(df["Branch"].value_counts())

    print("\nAverage Package by Branch:")
    print(df.groupby("Branch")["Package_LPA"].mean().round(2))

    print("\nStudents Above 7 LPA:")
    selected = df[df["Package_LPA"] > 7]

    if not selected.empty:
        print(selected)
    else:
        print("No students found.")


# Function to display charts
def show_charts(df):
    branch_avg = df.groupby("Branch")["Package_LPA"].mean()

    plt.figure(figsize=(7, 5))
    branch_avg.plot(kind="bar")
    plt.title("Average Package by Branch")
    plt.xlabel("Branch")
    plt.ylabel("Package in LPA")
    plt.tight_layout()
    plt.show()

    branch_count = df["Branch"].value_counts()

    plt.figure(figsize=(6, 6))
    branch_count.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Branch-wise Placement Distribution")
    plt.ylabel("")
    plt.show()


# Main function
def main():
    df = load_data()

    if df is None:
        return

    if df.empty:
        print("No placement data available!")
        return

    while True:
        print("\n===== PLACEMENT DATA ANALYZER =====")
        print("1. Placement Summary")
        print("2. Branch-wise Analysis")
        print("3. Display Charts")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            placement_summary(df)

        elif choice == "2":
            branch_analysis(df)

        elif choice == "3":
            show_charts(df)

        elif choice == "4":
            print("Thank you for using the project!")
            break

        else:
            print("Invalid choice! Try again.")


# Start the program
if __name__ == "__main__":
    main()
