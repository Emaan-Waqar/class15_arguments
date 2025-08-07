def total_calc(billAmount, tip_perc):
#define  functioin to calculate the tip on bill
    total= billAmount*(1 + 0.01 * tip_perc)
    total= round(total, 2)
    print(f"Please pay ${total}")

#specify only bill payment   
# Default value of tip percentage is used 

total_calc(150,20)