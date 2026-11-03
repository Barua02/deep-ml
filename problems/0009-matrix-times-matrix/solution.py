def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:


              m1 = len(a)
              n1 = len(a[0])
              m2 = len(b)
              n2 = len(b[0])

              if n1 != m2 :
                return -1
            
              ans = [[0 for j in range(n2)]for i in range(m1)]

              for i in range(m1):
                for j in range(n2):
                    total = 0
                    for k in range(n1):
                        total += a[i][k]*b[k][j]
                    ans[i][j]=total
              return ans