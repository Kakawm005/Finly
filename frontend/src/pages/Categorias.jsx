
import Base from "../components/Base";
import "./categorias.css";

import { useState } from "react";
import { useCategory } from "../hooks/useCategory";
import { useParams } from "react-router-dom";

const initialCategory = {
  name: "",
  description: "",
  type: ""
};

function Categorias() {
  const { id } = useParams();
  const { dados, erro, carregando } = useCategory(id);

  // Controla somente a abertura do modal
  const [modalOpen, setModalOpen] = useState(false);

  // Armazena os dados da categoria
  const [newCategory, setNewCategory] = useState(initialCategory);

  const [enviando, setEnviando] = useState(false);
  const [erroEnvio, setErroEnvio] = useState("");

  function handleChange(e) {
    const { name, value } = e.target;

    setNewCategory((prev) => ({
      ...prev,
      [name]: value,
    }));
  }

  function fecharModal() {
    setModalOpen(false);
    setNewCategory({ ...initialCategory });
    setErroEnvio("");
  }

  async function handleSubmit(e) {
    e.preventDefault();

    setEnviando(true);
    setErroEnvio("");

    try {
      const response = await fetch(
        `http://127.0.0.1:8050/category/${id}/`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            ...newCategory, 
            account: Number(id)
        }),
        });

      if (!response.ok) {
        const errorData = await response.text();
        throw new Error(errorData);
      }

      const data = await response.json();

      console.log("Categoria criada:", data);

      fecharModal();

      // Atualize os dados do dashboard aqui

    } catch (error) {
      console.error("Erro:", error);
      setErroEnvio("Não foi possível cadastrar a categoria.");
    } finally {
      setEnviando(false);
    }
  }

  return (
    <Base>
      <nav>
        <h1>Categorias</h1>
      </nav>

      <section className="categories">
        <header>
          <h2>Organize receitas e despesas</h2>

          <button onClick={() => setModalOpen(true)}>
            + Nova
          </button>
        </header>

        {modalOpen && (
          <div className="modal-overlay">
            <div className="modal">
              <h2>Cadastrar categoria</h2>

              <form onSubmit={handleSubmit}>
                <div>
                  <label htmlFor="name">Nome:</label>
                  <input
                    id="name"
                    name="name"
                    type="text"
                    placeholder="Nome da categoria"
                    value={newCategory.name}
                    onChange={handleChange}
                    required
                  />
                </div>

                <div>
                  <label htmlFor="description">
                    Descrição:
                  </label>

                  <input
                    id="description"
                    name="description"
                    type="text"
                    placeholder="Descrição da categoria"
                    value={newCategory.description}
                    onChange={handleChange}
                  />
                </div>

                <div>
                  <label htmlFor="type">Tipo:</label>

                  <select
                    id="type"
                    name="type"
                    value={newCategory.type}
                    onChange={handleChange}
                    required
                  >
                    <option value="">
                      Selecione o tipo
                    </option>

                    <option value="RE">
                      Receita
                    </option>

                    <option value="DE">
                      Despesa
                    </option>
                  </select>
                </div>

                {erroEnvio && (
                  <p role="alert">{erroEnvio}</p>
                )}

                <div>
                  <button
                    type="button"
                    onClick={() => {
                      setNewCategory((prev) => ({ ...prev, id }));
                      fecharModal();
                    }}
                  >
                    Cancelar
                  </button>

                  <button
                    type="submit"
                    disabled={enviando}
                  >
                    {enviando ? "Enviando..." : "Enviar"}
                  </button>
                </div>
              </form>
            </div>
          </div>
        )}

        <section className="categories-content">
          <div>
            <h4>{dados?.categorias_despensas}</h4>
            <p>Despesas</p>
          </div>

          <div>
            <h4>{dados?.categorias_receitas}</h4>
            <p>Receitas</p>
          </div>

          <div>
            <h4>{dados?.total_categorias}</h4>
            <p>Total</p>
          </div>
        </section>

        <hr />
        <section></section>
      </section>
    </Base>
  );
}

export default Categorias;
