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






    


