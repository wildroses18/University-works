#include "Graph.h"
#include <iostream>
using namespace std;

Graph::Graph(int x)
{
	n = x;
	for (int i = 0; i < n; ++i) 
	{
		for (int j = 0; j < n; ++j) 
		{
			g[i][j] = 0;
		}
	}
}

void Graph::displayAdjacencyMatrix()
{
	cout << "\n\n Adjacency Matrix:";
	// displaying the 2D array
	for (int i = 0; i < n; ++i) 
	{
		cout << "\n";
		for (int j = 0; j < n; ++j) 
		{
			cout << " " << g[i][j];
		}
	}
}

void Graph::addEdge(int x, int y)
{
	if ((x >= n) || (y > n)) 
	{
		cout << "Vertex does not exists!";
	}
	// checks if the vertex is connecting to itself
	if (x == y) 
	{
		cout << "Same Vertex!";
	}
	else 
	{
	// connecting the vertices
		g[y][x] = 1;
		g[x][y] = 1;
	}
}

void Graph::addVertex()
{
	n++;
	int i;
	// initializing the new elements to 0
	for (i = 0; i < n; ++i) 
	{
		g[i][n - 1] = 0;
		g[n - 1][i] = 0;
	}
}

void Graph::removeVertex(int x)
{
	if (x > n) 
	{
		cout << "\nVertex not present!";
		return;
	}
	else 
	{
		int i;
		// removing the vertex
		while (x < n) 
		{
			// shifting the rows to left side
			for (i = 0; i < n; ++i) 
			{
				g[i][x] = g[i][x + 1];
			}
			// shifting the columns upwards
			for (i = 0; i < n; ++i) 
			{
				g[x][i] = g[x + 1][i];
			}
			x++;
		}
		// decreasing the number of vertices
		n--;
	}
}