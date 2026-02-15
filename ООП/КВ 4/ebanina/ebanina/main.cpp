#include <stdlib.h>
#include <stdio.h>
#include "application.h"
#include "Cl_2.h"
#include "Cl_3.h"
#include "Cl_4.h"
#include "Cl_5.h"
#include "Cl_6.h"
#include "application.h"
int main() 
{
	application ob_application(nullptr);
	ob_application.build_tree_objects();
	return (ob_application.exec_app());
}