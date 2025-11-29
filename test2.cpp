#include <iostream>
#include <fstream>
using namespace std;

void generateBill() {
    string user, station;
    float rate, units;

    cout << "\nEnter User Name: ";
    cin >> user;

    cout << "Enter Station Name: ";
    cin >> station;

    cout << "Enter Rate per kWh: ";
    cin >> rate;

    cout << "Enter Units Consumed (kWh): ";
    cin >> units;

    float amount = rate * units;
    float tax = amount * 0.18;     // 18% GST
    float total = amount + tax;

    ofstream fout("bills.txt", ios::app);
    fout << "User: " << user
         << " | Station: " << station
         << " | Units: " << units
         << " | Amount: " << amount
         << " | Tax: " << tax
         << " | Total: " << total << endl;
    fout.close();

    cout << "\n----- BILL GENERATED -----\n";
    cout << "Amount: " << amount << endl;
    cout << "Tax (18%): " << tax << endl;
    cout << "Total Payable: " << total << endl;
}

void viewBills() {
    ifstream fin("bills.txt");
    string line;

    cout << "\n----- ALL BILLS -----\n";
    while (getline(fin, line)) {
        cout << line << endl;
    }
    fin.close();
}

