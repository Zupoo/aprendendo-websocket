//parte de conexao com o servidor, ainda n sei oq é 
const socket = new WebSocket("ws://localhost:8765");//cria um objeto do tipo websocket, agora a "variavel"socket é um objeto e pode usar funçoes do websocket //igual quando tem umca classe e gera um objeto da classe
//ws://localhost:8765 é endereço
//e ao criar o objeto socket ele ja tenta conectar ao endereço q passa como parametro
socket.onopen = () => {    // coloca a funçao dentro de socket.open pra quando o navegador rodar socket.onopen() rodar a funcao
    console.log("Conectado ao servidor!"); 
    const mensagem_usuario = prompt("Digite alguma coisa:");
    socket.send(mensagem_usuario);
};

socket.onmessage = (evento) => {        
    // O navegador executa esta função quando uma mensagem chega do servidor por causa do .onmessage
    console.log("Servidor respondeu:", evento.data);    //coloca essa funçao dentro do socket.onmessage e evento é o parametro, 
                                                            //nesse caso evento.data é a mensagem q vou enviada la do servidor.py   websocket.send                                                                          
};