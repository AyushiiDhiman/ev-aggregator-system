#ifndef SEARCH_H
#define SEARCH_H

#include <vector>
using namespace std;

struct Station {
    string name;
    string location;
    int available;
    int total;
};

// Find shortest distances using Dijkstra
vector<int> dijkstra(int graph[][10], int n, int start);

// Find nearest stations from a given station
void findNearestStations(Station stations[], int graph[][10], int n, int start, int numResults, bool showAvailableOnly);

// Find shortest path between two stations
void shortestPath(Station stations[], int graph[][10], int n, int from, int to);

// Display all stations
void displayAllStations(Station stations[], int n);

#endif // SEARCH_H
