
from coneccao import Session
from bd import Venda

with Session() as session:
   
    vendas= Venda( carro='BMW x3',valor= 100.000,comissao= 9.000,vendedor_id=1,)


    session.add(vendas)
    session.commit()
    print('vendas resgistradas com sucesso ')


    
