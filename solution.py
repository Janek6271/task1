import pandas 

def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str):
    df2 = df.copy()
    if all(c.replace("_", "i").isalpha() for c in df2.columns) and new_column.replace("_", "i").isalpha():
        for i in "+-*":
            if i in role:
                x1,x2=role.split(i,1)
                x1=x1.strip()
                x2=x2.strip()
                try:
                    if i=="+":
                        df2[new_column]=df2[x1]+df2[x2]
                    elif i=="-":
                        df2[new_column]=df2[x1]-df2[x2]
                    elif i=="*":
                        df2[new_column]=df2[x1]*df2[x2]
                except Exception:
                    return pandas.DataFrame([])
                  
                return df2
        
                
    return pandas.DataFrame([])





    
import pandas as pd


df = pd.DataFrame([[1, 1,1], [1, 1,1]], columns=["a","label_one", "label_two"], index=["r1","r2"])

df1=add_virtual_column(df,"      a - label_two","label_three.")
print(df,"aha")
print(df1,"aha2")


df2 = add_virtual_column(df, "label&one  +label_two", "label_three")
print(df2,"ok")

