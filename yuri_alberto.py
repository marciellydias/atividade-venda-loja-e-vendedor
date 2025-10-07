from coneccao import Session

from bd import Loja

with Session() as session:
    loja = Loja(nome='maria',endereco='bras',gerente='yuri alberto')
    session.add(loja)
    session.commit()
    print('deu certo')