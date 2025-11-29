#include <iostream>
#include <fstream>
#include <string>
using namespace std;

// ===================== USER ID GENERATOR =====================
string generateUserID() {
    ifstream infile("users.txt");

    string lastID = "UID1000";
    string id, username, password;

    if (!infile) {
        // File doesn't exist yet → first user
        return "UID1001";
    }

    // Read last user entry properly
    while (infile >> id >> username >> password) {
        lastID = id; // keep updating to last ID
    }
    infile.close();

    int num = stoi(lastID.substr(3)); // extract number part
    num++;
    return "UID" + to_string(num);
}

// ====================== REGISTER USER ======================
void registerUser() {
    string username, password;

    cout << "Enter username: ";
    cin >> username;
    cout << "Enter password: ";
    cin >> password;

    string userID = generateUserID();

    ofstream file("users.txt", ios::app);
    if (!file) {
        cout << "Error opening file!" << endl;
        return;
    }

    file << userID << " " << username << " " << password << "\n";
    file.close();

    cout << "User registered successfully! Your User ID is: " << userID << endl;
}

// ======================== LOGIN ==============================
string loginUser() {
    string username, password;

    cout << "\nEnter username: ";
    cin >> username;
    cout << "Enter password: ";
    cin >> password;

    // ---------- CHECK ADMIN ----------
    ifstream adminFile("admin.txt");
    string auser, apass;

    if (adminFile) {
        while (adminFile >> auser >> apass) {
            if (auser == username && apass == password) {
                cout << "\nAdmin Login Successful!\n";
                adminFile.close();
                return "admin";
            }
        }
    }
    adminFile.close();

    // ---------- CHECK USER ----------
    ifstream file("users.txt");
    if (!file) {
        cout << "No users found. Please register first!\n";
        return "none";
    }

    string id, u, p;
    while (file >> id >> u >> p) {
        if (u == username && p == password) {
            cout << "\nUser Login Successful! Welcome " << username << " (" << id << ")\n";
            file.close();
            return "user";
        }
    }

    file.close();
    cout << "Invalid username or password!\n";
    return "none";
}

