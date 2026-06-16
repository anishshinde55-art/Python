Marks_Science=int(input('Enter your Marks'))
Marks_SST=int(input('Enter your Marks'))
Marks_Maths=int(input('Enter your Marks'))
Totalpercentage=(100)*(Marks_Science+Marks_SST+Marks_Maths)/300

if(Totalpercentage>=40 and Marks_Science>=33 and Marks_SST>=33 and Marks_Maths>=33):
    print("Passed",Totalpercentage)
else:
    print("Failed",Totalpercentage)    
    #total percentage is given here in comma because i also want to see the result means percentage eg 72% etc