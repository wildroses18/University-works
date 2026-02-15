#include <iostream>
#include <conio.h>
using namespace std;
bool gameOver;
const int width=20;
const int height=20;
int x,y,fruitX,fruitY,nfruitX,nfruitY,score;
int tailX[1000],tailY[1000];
int nTail;
enum eDirection{STOP=0,LEFT,RIGHT,UP,DOWN};
eDirection dir;
void Setup()
{
	gameOver=false;
	dir=STOP;
	x=width/2-1;
	y=height/2-1;
	fruitX=rand()%width;
	fruitY=rand()%height;
	nfruitX=rand()%width;
	nfruitY=rand()%height;
	score=0;
}
void Draw()
{
	system("cls");
	for (int i=0;i<width+1;i++)
		cout << "#";
	cout << endl;
	for (int i=0;i<height;i++)
	{
		for (int j=0;j<width;j++)
		{
			if (j==0 || j==width-1)
				cout << "#";
			if (i==y && j==x)
				cout << "0";
			else if(i==fruitY && j==fruitX)
				cout << "F";
			else if(i==nfruitY && j==nfruitX && score>=50)
				cout << "N";
			else
			{
				bool print=false;
				for (int k=0;k<nTail;k++)
				{
					if (tailX[k]==j && tailY[k]==i)
					{
						print=true;
						cout <<"o";
					}
				}
				if(!print)
					cout << " ";
			}
		}
		cout << endl;
	}
	for (int i=0;i<width+1;i++)
		cout << "#";
	cout << endl;
	cout << "Score:" << score << endl;
}
void Input()
{
	if (_kbhit())
	{
		switch(_getch())
		{
			case 'a':
				dir=LEFT;
				break;
			case 75:
				dir=LEFT;
				break;
			case 'd':
				dir=RIGHT;
				break;
			case 77:
				dir=RIGHT;
				break;
			case 's':
				dir=DOWN;
				break;
			case 80:
				dir=DOWN;
				break;
			case 'w':
				dir=UP;
				break;
			case 72:
				dir=UP;
				break;
			case 'x':
				gameOver=true;
				break;
		}
	}
}
void Logic()
{
	int prevX=tailX[0];
	int prevY=tailY[0];
	int prev2X,prev2Y;
	tailX[0]=x;
	tailY[0]=y;
	for (int i=1;i<nTail;i++)
	{
		prev2X=tailX[i];
		prev2Y=tailY[i];
		tailX[i]=prevX;
		tailY[i]=prevY;
		prevX=prev2X;
		prevY=prev2Y;
	}
	switch(dir)
	{
		case DOWN:
			y++;
			break;
		case UP:
			y--;
			break;
		case LEFT:
			x--;
			break;
		case RIGHT:
			x++;
			break;
	}
	if (x>=width-1)
		x=0;
	if (x<0)
		x+=(width-1);
	if (y>=height)
		y-=height;
	if (y<0)
		y+=height;
	for (int i=0;i<nTail;i++)
	{
		if (tailX[i]==x && tailY[i]==y)
			gameOver=true;
	}
	if (x==fruitX && y==fruitY)
	{
		score+=10; 
		fruitX=rand()%width;
		fruitY=rand()%height;
		nfruitX=rand()%width;
		nfruitY=rand()%height;
		nTail++;
	}	
	if (x==nfruitX && y==nfruitY)
		gameOver=true;
}
int main() 
{
	Setup();
	
	while (!gameOver)
	{
		Draw();
		Input();
		Logic();
	}
}