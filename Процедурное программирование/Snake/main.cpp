#include <iostream>
#include <conio.h>
#include <windows.h>
#include <fstream>
#include <vector>
#include <algorithm>
using namespace std;
bool gameover;
const int width = 20;
const int height = 10;
int slp;
int x, y, fruitX, nfruitX, fruitY, nfruitY, score, cni;
string current_name;
int tailX[100], tailY[100];
int nTail;
enum eDirection {STOP=0, LEFT, RIGHT, UP, DOWN};
eDirection dir;
void setup() 
{
    gameover=false;
    dir=STOP;
    x=width/2;
    y=height/2;
    fruitX=rand()%width;
    fruitY=rand()%height;
	nfruitX=rand()%width;
	nfruitY=rand()%height;
    score=0;
    nTail=0;
	slp=100;
}

void draw() {
    system("cls");
    for (int i=0; i<width+2; i++)
        cout << "#";
    cout << endl;
    for (int i=0; i<height; i++) 
	{
        for (int j=0; j<width; j++) 
		{
            if (j==0)
                cout << "#";
            if (i==y && j==x)
                cout << "O";
            else if (i==fruitY && j==fruitX)
                cout << "F";
            else if (i==nfruitY && j==nfruitX && score>=50)
				cout << "N";
            else 
			{
                bool printTail = false;
                for (int k=0; k<nTail; k++) 
                    if (tailX[k]==j && tailY[k]==i) 
					{
                        cout << "o";
                        printTail = true;
                    }
                if (!printTail)
                    cout << " ";
            }
            if (j==width-1)
                cout << "#";
        }
        cout << endl;
    }

    for (int i=0; i<width+2; i++)
        cout << "#";
    cout << endl;
    cout << "Score: " << score << endl;
    cout << "Your name: " << current_name << endl;
}
void input() 
{
    if (_kbhit()) 
	{
        switch (_getch()) 
		{
        case 'a':
            dir=LEFT;
            break;
        case 'd':
            dir=RIGHT;
            break;
        case 'w':
            dir=UP;
            break;
        case 's':
            dir=DOWN;
            break;
        case 'x':
            gameover=true;
            break;
        }
    }
}

void algorithm() 
{
    int prevX=tailX[0];
    int prevY=tailY[0];
    int prev2X, prev2Y;
    tailX[0]=x;
    tailY[0]=y;
    for (int i=1; i<nTail; i++) 
	{
        prev2X=tailX[i];
        prev2Y=tailY[i];
        tailX[i]=prevX;
        tailY[i]=prevY;
        prevX=prev2X;
        prevY=prev2Y;
    }
    switch (dir) 
	{
    case LEFT:
        x--;
        break;
    case RIGHT:
        x++;
        break;
    case UP:
        y--;
        break;
    case DOWN:
        y++;
        break;
    default:
        break;
    }
    if (x>=width)
        x=0;
    else if (x<0)
        x=width-1;
    if (y>=height)
        y=0;
    else if (y<0)
        y=height-1;
    for (int i=0; i<nTail; i++)
        if (tailX[i]==x && tailY[i]==y)
            gameover=true;
    if (x==fruitX && y==fruitY) 
	{
        score+=10;
        fruitX=rand()%width;
        fruitY=rand()%height;
		nfruitX=rand()%width;
		nfruitY=rand()%height;
		if (slp>10)
			slp-=10;
		nTail++;
	}	
	if (x==nfruitX && y==nfruitY && score>=50)
		gameover=true;
}

void game()
{
	setup();
	while (!gameover) 
	{
		draw();
		input();
		algorithm();
		Sleep(slp);
	}
}

int main() {
	while(1)
	{
		string s;
		int s1;
		int ind=0,i,vybor;
		vector <string> name(100);
		vector <int> name_ind(100);
		ifstream in;
		in.open("leaderboard.txt");
		while (in>>s)
		{
			in >> s1;
			name[ind]=s;
			name_ind[ind]=s1;
			ind++;
		}
		in.close();
		cout << "Vvedyte imya: ";
		cin >> current_name;
		int flag=0;
		for (i=0;i<ind;i++)
			if (name[i]==current_name)
			{
				cni=i;
				flag=1;
				break;
			}
		
		if (flag==0)
		{
			name[ind]=current_name;
			cni=ind;
			ind++;
		}
		name.resize(ind);
		name_ind.resize(ind);
		game();
		if (flag=0)
			name_ind[cni]=score;
		else
			if (name_ind[cni]<score)
				name_ind[cni]=score;
		while (1)
		{
			flag=0;
			for (i=0;i<name_ind.size()-1;i++)
			{
				if (name_ind[i]<name_ind[i+1])
				{
					swap(name_ind[i],name_ind[i+1]);
					swap(name[i],name[i+1]);
					flag=1;
					break;
				}
			}
			if (flag==0)
				break;
		}
		ofstream out;
		out.open("leaderboard.txt");
		for(i=0;i<ind;i++)
			out << name[i] << " " << name_ind[i] << endl;
		out.close(); 
		cout << "Vvedyte 2 chtoby igrat zanovo ili 1 chtoby vyvesti spisok liderov ili 0 chtoby zakonchit: ";
		cin >> vybor;
		if (vybor==2)
			continue;
		if (vybor==1)
			for(i=0;i<ind;i++)
				cout << name[i] << " " << name_ind[i] << endl; 
		if (vybor==0)
			break;
	}
}