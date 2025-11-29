#include <iostream>
#include <vector>
#include <climits>
using namespace std;

#define INF INT_MAX

// Simple station structure
struct Station {
    string name;
    string location;
    int available;
    int total;
};

// Dijkstra's Algorithm
vector<int> dijkstra(int graph[][10], int n, int start) {
    vector<int> dist(n, INF);
    vector<bool> visited(n, false);
    
    dist[start] = 0;
    
    for (int i = 0; i < n; i++) {
        // Find minimum distance node
        int minDist = INF, u = -1;
        for (int j = 0; j < n; j++) {
            if (!visited[j] && dist[j] < minDist) {
                minDist = dist[j];
                u = j;
            }
        }
        
        if (u == -1) break;
        visited[u] = true;
        
        // Update distances
        for (int v = 0; v < n; v++) {
            if (graph[u][v] != 0 && !visited[v]) {
                if (dist[u] != INF && dist[u] + graph[u][v] < dist[v]) {
                    dist[v] = dist[u] + graph[u][v];
                }
            }
        }
    }
    
    return dist;
}

