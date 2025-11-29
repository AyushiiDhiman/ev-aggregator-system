#include <iostream>
#include <fstream>
#include <string>
using namespace std;

void showStations() {
    ifstream fin("stations.txt");
    string line;
    cout << "\n--- Available Charging Stations ---\n";
    while (getline(fin, line)) {
        cout << line << endl;
    }
    fin.close();
}

void bookSlot() {
    string userName, stationName, slotTime;
    cout << "\nEnter your name: ";
    cin >> userName;
    cout << "Enter station name: ";
    cin.ignore();
    getline(cin, stationName);
    cout << "Enter slot time (e.g. 6PM-7PM): ";
    getline(cin, slotTime);

    ofstream fout("bookings.txt", ios::app);
    fout << "User: " << userName 
         << " | Station: " << stationName 
         << " | Slot: " << slotTime << endl;
    fout.close();

    cout << "\n✅ Booking Confirmed!\n";
}

void viewBookings() {
    ifstream fin("bookings.txt");
    string line;
    cout << "\n--- Your Bookings ---\n";
    while (getline(fin, line)) {
        cout << line << endl;
    }
    fin.close();
}

