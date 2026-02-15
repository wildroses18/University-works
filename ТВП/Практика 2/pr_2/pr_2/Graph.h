#include <iostream>
using namespace std;

class Graph
{
private:
	int n;
	int g[10][10];
public:
	Graph(int x);
	void displayAdjacencyMatrix();
	void addEdge(int x, int y);	void addVertex();
	void removeVertex(int x);
};