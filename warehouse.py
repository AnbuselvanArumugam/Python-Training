items=int(input("Enter items :"))
capacity=int(input("Enter Capacity :"))
box=items//capacity
if items%capacity!=0:
    box+=1

print(box)