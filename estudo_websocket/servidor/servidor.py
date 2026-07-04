import asyncio
from websockets.asyncio.server import serve


async def receber(websocket):   #async def quer dizer q essa funcao pode parar de executar enquanto estiver esperando por algo
    print("Um cliente acabou de conectar!")
    async for mensagem in websocket: #async for modifica o for pra q ele possa iterar no em um objeto assincrono, o  websocket n é um iterador comum como listas e dicionarios, quer dizer q ele pode ficar esperando por uma nova mensagem. e sempre q tiver uma nova mensagem ele vai rodar o for 
        print(f"Recebido: {mensagem}")

        await websocket.send(f"Voce envou {mensagem} para o servidor") #o await aqui serve pra n ficar esperando a mensagem ser enviada , pq ela n vai instantaneao. entao o codigo pode seguir e depois voltar aqui quando a mensagem for enviada



async def main(): # criando a funcao async main
    async with serve(receber, "localhost", 8765): #async modifica o with para q ele possa usar um objeto assincrono
        # argumento:
        #ao passar a funcao receber como uma "variavel" em vez de receber() quer dizer q ela pode ser executada a qualquer momento, só quando for nescessaria em nao agora
        #localhost quer dizer só aceite conexoes vindas do proprio computador
        #8765 é a porta 
        print("Servidor iniciado em ws://localhost:8765")
        await asyncio.Future()  # roda para sempre, faz com q o with n termine pra n fechar o servidor


asyncio.run(main())


# iniciar servidor:
#python servidor.py     no terminal
# comandos cmd:  cd nome,cd ..,  dir