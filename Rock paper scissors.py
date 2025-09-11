import random

user = str(input('Rock, Paper or Scissors?'))

rps = ['Rock', 'Paper', 'Scissors']

rps1 = random.choice(rps)

print('Computer Decision:', rps1)

if rps1 == 'Rock' and user == 'Paper':
    print('Paper covers Rock, You Win!')
elif rps1 == 'Rock' and user == 'Scissors':
    print('Rock smashes Scissors. You Lose')
elif rps1 == 'Paper' and user == 'Scissors':
    print('Scissors cut Paper, You Win')
elif rps1 == 'Paper' and user == 'Rock':
    print('Paper covers Rock, You Lose!')
elif rps1 == 'Scissors' and user == 'Rock':
    print('Rock smashes Scissors. You Win')
elif rps1 == 'Scissors' and user == 'Paper':
    print('Scissors cut Paper, You Lose')
else:
    print('Its a Tie, run again to go for another game')