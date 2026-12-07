from datetime import date

userBorn = date(int(input("Para responder as perguntas a seguir, use apenas números:\nDigite o ano do seu nascimento:\n-> ")), int(input("Digite o mês do seu nascimento:\n-> ")), int(input("Digite o dia do seu nascimento:\n-> ")))
currentDay = date.today()
contDays = (currentDay - userBorn).days
print ("Você possui %d dias de vida, se contarmos desde o dia do seu nascimento até hoje." %contDays)