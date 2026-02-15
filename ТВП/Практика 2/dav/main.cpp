#include <iostream>
using namespace std;

class Graph
{
private:
	int n;
	int g[10][10];
public:
	Graph() {}
	Graph(int x)
	{
		n = x;
		for (int i = 0; i < n; i++)
		{
			for (int j = 0; j < n; j++) 
			{
				g[i][j] = 0;
			}
		}
	}
	void displayAdjacencyMatrix()
	{
		for (int i = 0; i < n; i++) 
		{
			for (int j = 0; j < n; j++) 
			{
				cout << " " << g[i][j];
			}
			cout << endl;
		}
	}
	void addEdge(int x, int y)
	{
		if ((x >= n) || (y > n)) 
		{
			cout << "Vertex does not exists!";
		}
		if (x == y) 
		{
			cout << "Same Vertex!";
		}
		else 
		{
			g[y][x] = 1;
			g[x][y] = 1;
		}
	}
	void addVertex()
	{
		n++;
		int i;
		for (i = 0; i < n; i++) 
		{
			g[i][n - 1] = 0;
			g[n - 1][i] = 0;
		}
	}
	void removeVertex(int x)
	{
		if (x > n) 
		{
			cout << "\nVertex not present!";
			return;
		}
		else 
		{
			int i;
			while (x < n) 
			{
				for (i = 0; i < n; i++) 
				{
					g[i][x] = g[i][x + 1];
				}
				for (i = 0; i < n; i++) 
				{
					g[x][i] = g[x + 1][i];
				}
				x++;
			}
			n--;
		}
	}
	
	Graph operator+(const Graph& gr)
	{
		int max_n=n;
		Graph new_gr(max_n);
		for (int i = 0; i < max_n; i++)
			for (int j = 0; j < max_n; j++)
				new_gr.g[i][j] =(gr.g[i][j] || g[i][j]);
		return new_gr;
	}
	
	Graph operator*(const Graph& gr)
	{
		int min_n;
		if (gr.n > n)
			min_n=n;
		else
			min_n=gr.n;
		Graph new_gr(min_n);
		for (int i = 0; i < min_n; i++)
			for (int j = 0; j < min_n; j++)
				new_gr.g[i][j] =(gr.g[i][j] && g[i][j]);
		return new_gr;
	}
};



int main() 
{
	int n1,n2,s=0;
	cout << "Enter the size of the first graph: ";
	cin >> n1;
	Graph graph1(n1);
	for (int i=0;i<n1;i++)
		s+=i;
	int edges1;
	while (1)
	{
		cout << "Enter the number of vertex of the first graph: ";
	    cin >> edges1;
	    if (edges1>s)
	    	cout << "Wrong number, try again" << endl;
	    else
	    	break;
	}
	s=0;
    for (int i = 0; i < edges1; i++) 
	{
        int u, v;
        cout << "Enter the edge (u v): ";
        cin >> u >> v;
        graph1.addEdge(u, v);
    }
    cout << "Adjacency Matrix 1:" << endl;
	graph1.displayAdjacencyMatrix();
	cout << endl;
	cout << "Enter the size of the second graph: ";
	cin >> n2;
	Graph graph2(n2);
	for (int i=0;i<n2;i++)
		s+=i;
	int edges2;
	while (1)
	{
		cout << "Enter the number of vertex of the second graph: ";
	    cin >> edges2;
	    if (edges2>s)
	    	cout << "Wrong number, try again" << endl;
	    else
	    	break;
	}
    for (int i = 0; i < edges2; i++) 
	{
        int u, v;
        cout << "Enter the edge (u v): ";
        cin >> u >> v;
        graph2.addEdge(u, v);
    }
    cout << "Adjacency Matrix 2:" << endl;
	graph2.displayAdjacencyMatrix();
	Graph graph3;
	if (n1>n2)
	{
		Graph graph4=graph2;
		while (n2!=n1)
		{
			graph4.addVertex();
			n2++;
		}
		graph3 = graph1+graph4;
	}
	else
	{
		Graph graph4=graph1;
		while (n2!=n1)
		{
			graph4.addVertex();
			n1++;
		}
		graph3 = graph4+graph2;
	}
	cout << "Unification Matrix:" << endl;
	graph3.displayAdjacencyMatrix();
	graph3=graph1*graph2;
	cout << "Intersection Matrix:" << endl;
	graph3.displayAdjacencyMatrix();
}