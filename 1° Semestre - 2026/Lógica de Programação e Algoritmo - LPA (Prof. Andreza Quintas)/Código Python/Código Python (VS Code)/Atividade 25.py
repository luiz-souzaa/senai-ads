
'''O objetivo deste programa é que:
1. O usuário informe o seu código de identificação.
2. O usuário informe o número de horas que ele trabalhou.
3. O programa deve verificar se o número de horas trabalhadas é superior a 50.
    4. Se o número de horas trabalhadas for superior a 50, o programa deve calcular o salário normal, o salário excedente (excesso) e a soma deles.
    5. Se o número de horas trabalhadas for igual ou inferior a 50, o programa deve calcular apenas o salário normal (que é também o total nesse caso).
6. O programa deve exibir o salário total e o salário excedente (se houver, se não, deve ser exibido como zero).'''


codigo = int(input("Insira o seu código de identificação: "))       #usuário informa o seu código de identificação
horas = int(input("Insira o número de horas trabalhadas: "))        #usuário informa o número de horas que ele trabalhou

#verificar se o número de horas trabalhadas é superior a 50
if horas > 50:      #se o número de horas trabalhadas for superior a 50, calcular o salário normal, o salário excedente (excesso) e a soma deles
    horas_extras = horas - 50
    salario_normal = (horas - horas_extras) * 10
    excesso = horas_extras * 20
    salario_total = salario_normal + excesso

else:       #se o número de horas trabalhadas for igual ou inferior a 50, calcular apenas o salário normal (que é também o total nesse caso)
    salario_total = horas * 10
    horas_extras = 0
    excesso = 0
print("O seu salário total é: R$ ", salario_total, "\n O seu salário excedente é: R$ ", excesso)      #exibir o salário total e o salário excedente (se houver, se não, deve ser exibido como zero)