#include <iostream>
#include <ctime>
using namespace std;
const int width=40;
const int height=40;
const int size=width*size;
int size2[1600]={0};
int difficult;
int z,z1;
void dvizh()
{
	int v,v1;
//	do
//	{
		srand(time(NULL));
		v=rand()%(width-2)+1;
		v1=rand()%(height-2)+1;
//	}while(size[v+v1*height]!=0);
	size2[v+v1*height]=100;
}
char field3(int q5)
{
	if (q5==-1)
		return 'O';
	if (q5==1)
		return 'o';
	if (q5==100)
		return 'f';
	else return ' ';
}
void field2()
{
	for (int i=0;i<width;i++)
	{
		for (int j=0;j<height;j++)
		{
			cout << field3(size2[i+j*width]);
		}
		cout << endl;
	}
	
}
void field()
{
	z=width/2;
	z1=height/2;
	size2[z+z1*width]=1;
	for (int i=0;i<width;i++)
	{
		size2[i]=-1;
		size2[i+(height-1)*width]=-1;
	}
	for (int i=0;i<width;i++)
	{
		size2[0+i*height]=-1;
		size2[(width-1)+i*width]=-1;
	}
}
int main()
{
	cout << "Kuzya loh" << endl;
	field();
	dvizh();
	field2();
}