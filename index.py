superscript = str.maketrans("0123456789x", "⁰¹²³⁴⁵⁶⁷⁸⁹ˣ");

constant = int(input());
variable = input();
power = int(input());

constantQues = str(constant);
powerQues = str(power).translate(superscript);
constant2 = constant*power;
power2 = power - 1;
powersub = str(power2).translate(superscript );
print("Question = "+constantQues,variable,powerQues, sep="");
print(f"Answer =  {constant2}{variable}{powersub}");