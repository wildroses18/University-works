#include <iostream>
#include <Windows.h>
#include <ctime>
using namespace std;
void gotoxy(int x,int y)
{
	COORD pos={x,y};
	HANDLE output=GetStdHandle(STD_OUTPUT_HANDLE);
	SetConsoleCursorPosition(output,pos);
}
const int width=24;
const int height=15;
const int maxlen_snake=(width-2)*(height-2);
const int UP=0;
const int DOWN=1;
const int LEFT=2;
const int RIGHT=3;
int snake_dir=UP;
bool isRunning=true;
char map[]=
"########################\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"#                      #\n"
"########################\n";

char snake='0';
int snake_x[maxlen_snake]={0};
int snake_y[maxlen_snake]={0};
int len_snake=1;
int main() 
{
	snake_x[0]=width/2;
	snake_y[0]=height/2;
	int time=clock();
	while(isRunning)
	{
		if (clock()-time/CLOCKS_PER_SEC>=1)
		{
			time=clock();
			for(int i=len_snake-2;i>=0;i--)
			{
				snake_x[i+1]=snake_x[i];
				snake_y[i+1]=snake_y[i];
			}
			if (snake_dir==UP)
			{
				snake_y[0]++;
			}
			if (snake_dir==DOWN)
			{
				snake_y[0]--;
			}
			if (snake_dir==LEFT)
			{
				snake_x[0]--;
			}
			if (snake_dir==RIGHT)
			{
				snake_x[0]--;
			}
			gotoxy(0,0);
			for (int i=0;i<len_snake;i++)
			{
				map[snake_y[i]*width+snake_x[i]]=snake;
			}
			cout << map << endl;
			for (int i=0;i<len_snake;i++)
			{
				map[snake_y[i]*width+snake_x[i]]=' ';
			}
		}
	}
}