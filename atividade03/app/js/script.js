const BASE_URL = "http://127.0.0.1:8000/api/";
const page = document.body.dataset.page;

/* ================= INDEX ================= */
if (page === "index") {
    console.log("Página inicial carregada");
}

/* ================= FUNÇÕES GENÉRICAS ================= */
function listar(endpoint, listaId, template) {
    fetch(BASE_URL + endpoint + "/")
        .then(res => res.json())
        .then(data => {
            const lista = document.getElementById(listaId);
            if (!lista) return;

            lista.innerHTML = "";
            data.forEach(item => {
                const li = document.createElement("li");
                li.innerHTML = template(item);
                lista.appendChild(li);
            });
        })
        .catch(err => console.error("Erro ao listar:", err));
}

function criar(endpoint, dados, callback) {
    fetch(BASE_URL + endpoint + "/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(dados)
    })
    .then(res => res.json())
    .then(callback)
    .catch(err => console.error("Erro ao criar:", err));
}

/* ================= LIVROS ================= */
if (page === "livros") {

    const templateLivro = l =>
        `<strong>${l.titulo}</strong> - ${l.autor} (${l.ano_publicacao})`;

    listar("livros", "lista-livros", templateLivro);

    document.getElementById("form-livro")
        .addEventListener("submit", e => {
            e.preventDefault();

            criar("livros", {
                titulo: titulo.value,
                autor: autor.value,
                genero: genero.value,
                ano_publicacao: ano.value
            }, () => {
                e.target.reset();
                listar("livros", "lista-livros", templateLivro);
            });
        });
}

/* ================= AUTORES ================= */
if (page === "autores") {

    const templateAutor = a =>
        `${a.nome} - ${a.nacionalidade}`;

    listar("autores", "lista-autores", templateAutor);

    document.getElementById("form-autor")
        .addEventListener("submit", e => {
            e.preventDefault();

            criar("autores", {
                nome: nome.value,
                data_nascimento: data_nascimento.value,
                nacionalidade: nacionalidade.value,
                email: email.value,
                resumo_biografico: resumo.value
            }, () => {
                e.target.reset();
                listar("autores", "lista-autores", templateAutor);
            });
        });
}

/* ================= EDITORAS ================= */
if (page === "editoras") {

    const templateEditora = e =>
        `${e.nome} - ${e.contato}`;

    listar("editoras", "lista-editoras", templateEditora);

    document.getElementById("form-editora")
        .addEventListener("submit", e => {
            e.preventDefault();

            criar("editoras", {
                nome: nome.value,
                endereco: endereco.value,
                cnpj: cnpj.value,
                contato: contato.value
            }, () => {
                e.target.reset();
                listar("editoras", "lista-editoras", templateEditora);
            });
        });
}
