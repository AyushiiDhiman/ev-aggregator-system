#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
using namespace std;

struct Station {
    int id;
    string name;
    string location;
    int availableSlots;
    float pricePerKWh;
};


void addStation() {
    Station s;
    ofstream file("stations.txt", ios::app);

    if (!file) {
        cout << "Error opening file!\n";
        return;
    }

    cout << "\nEnter Station ID: ";
    cin >> s.id;
    cout << "Enter Station Name: ";
    cin.ignore();
    getline(cin, s.name);
    cout << "Enter Location: ";
    getline(cin, s.location);
    cout << "Enter Available Slots: ";
    cin >> s.availableSlots;
    cout << "Enter Price per kWh: ";
    cin >> s.pricePerKWh;

    file << s.id << " " << s.name << " " << s.location << " "
         << s.availableSlots << " " << s.pricePerKWh << endl;

    file.close();
    cout << "\nStation added successfully!\n";
}


void displayStations() {
    ifstream file("stations.txt");
    Station s;
    bool found = false;

    if (!file) {
        cout << "\nNo station records found!\n";
        return;
    }

    cout << "\n--------------- STATION LIST ---------------\n";
    cout << left << setw(10) << "ID"
         << setw(20) << "Name"
         << setw(20) << "Location"
         << setw(15) << "Slots"
         << setw(10) << "Price" << endl;
    cout << "--------------------------------------------\n";

    while (file >> s.id >> s.name >> s.location >> s.availableSlots >> s.pricePerKWh) {
        cout << left << setw(10) << s.id
             << setw(20) << s.name
             << setw(20) << s.location
             << setw(15) << s.availableSlots
             << setw(10) << s.pricePerKWh << endl;
        found = true;
    }

    if (!found)
        cout << "No stations available.\n";

    file.close();
}


void searchStation() {
    ifstream file("stations.txt");
    Station s;
    int id;
    bool found = false;

    if (!file) {
        cout << "No station records found!\n";
        return;
    }

    cout << "\nEnter Station ID to search: ";
    cin >> id;

    while (file >> s.id >> s.name >> s.location >> s.availableSlots >> s.pricePerKWh) {
        if (s.id == id) {
            cout << "\nStation Found!\n";
            cout << "ID: " << s.id
                 << "\nName: " << s.name
                 << "\nLocation: " << s.location
                 << "\nAvailable Slots: " << s.availableSlots
                 << "\nPrice per kWh: " << s.pricePerKWh << endl;
            found = true;
            break;
        }
    }

    if (!found)
        cout << "Station not found!\n";

    file.close();
}


void updateStation() {
    ifstream fin("stations.txt");
    ofstream fout("temp.txt");
    Station s;
    int id;
    bool found = false;

    if (!fin) {
        cout << "No station records found!\n";
        return;
    }

    cout << "\nEnter Station ID to update: ";
    cin >> id;

    while (fin >> s.id >> s.name >> s.location >> s.availableSlots >> s.pricePerKWh) {
        if (s.id == id) {
            cout << "Enter new details:\n";
            cout << "Name: ";
            cin.ignore();
            getline(cin, s.name);
            cout << "Location: ";
            getline(cin, s.location);
            cout << "Available Slots: ";
            cin >> s.availableSlots;
            cout << "Price per kWh: ";
            cin >> s.pricePerKWh;
            found = true;
        }
        fout << s.id << " " << s.name << " " << s.location << " "
             << s.availableSlots << " " << s.pricePerKWh << endl;
    }

    fin.close();
    fout.close();

    remove("stations.txt");
    rename("temp.txt", "stations.txt");

    if (found)
        cout << "\nStation updated successfully!\n";
    else
        cout << "\nStation ID not found!\n";
}


void deleteStation() {
    ifstream fin("stations.txt");
    ofstream fout("temp.txt");
    Station s;
    int id;
    bool found = false;

    if (!fin) {
        cout << "No station records found!\n";
        return;
    }

    cout << "\nEnter Station ID to delete: ";
    cin >> id;

    while (fin >> s.id >> s.name >> s.location >> s.availableSlots >> s.pricePerKWh) {
        if (s.id != id)
            fout << s.id << " " << s.name << " " << s.location << " "
                 << s.availableSlots << " " << s.pricePerKWh << endl;
        else
            found = true;
    }

    fin.close();
    fout.close();

    remove("stations.txt");
    rename("temp.txt", "stations.txt");

    if (found)
        cout << "\nStation deleted successfully!\n";
    else
        cout << "\nStation ID not found!\n";
}


void stationMenu() {
    int choice;
    do {
        cout << "\n========== STATION MANAGEMENT ==========\n";
        cout << "1. Add Station\n";
        cout << "2. Display Stations\n";
        cout << "3. Search Station\n";
        cout << "4. Update Station\n";
        cout << "5. Delete Station\n";
        cout << "6. Exit Module\n";
        cout << "Enter your choice: ";
        cin >> choice;

        switch (choice) {
            case 1: addStation(); break;
            case 2: displayStations(); break;
            case 3: searchStation(); break;
            case 4: updateStation(); break;
            case 5: deleteStation(); break;
            case 6: cout << "Exiting Station Management...\n"; break;
            default: cout << "Invalid choice! Please try again.\n";
        }
    } while (choice != 6);
}

