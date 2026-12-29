

lista_compras = []


while True:  
 print("======== LISTA DE COMPRAS ========\n")
 print('[I]nserir item\n') 
 print('[R]emover item\n' )
 print('[L]istar itens\n' )
 print('[S]air \n')





 opcao = input("Digite a opcão desejada: ").upper()

 if opcao == 'I':
       
        item = input('Digite o item a ser inserido: ')
        lista_compras.append(item)
        
        print(f'item {item} inserido com sucesso!\n'  )
       

 elif opcao == 'R':
        
        indice_str = input('Digite o indice a ser removido: '
       )


      
        try:
              indice = int(indice_str)
              del lista_compras[indice]
              print(f'item {indice + 1} removido com sucesso!\n'  )
        except ValueError:
            print('Por favor digite número int.')
        except IndexError:
            print('Índice não existe na lista')
        except Exception:
            print('Erro desconhecido')
              
          
           
        
            

 elif opcao == 'L':
        
        print('Itens na listas de compras: ')
        
        for indice, item in enumerate(lista_compras):
            print(indice + 1, item)
           


 elif opcao == 'S':
        print('Saindo do programa...\n')
        break 

 else:
        print('Opcao invalida!\n')


