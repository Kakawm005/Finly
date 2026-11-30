import { useState, useEffect } from "react";

export function useReleases(id, filters = "") {
    const [dados, setDados] = useState([]);
    const [erro, setErro] = useState(null);
    const [carregando, setCarregando] = useState(true);

    useEffect(() => {
        const controller = new AbortController();

        async function buscarLancamentos() {
            setCarregando(true);
            setErro(null);

            try {
                const response = await fetch(
                    `http://localhost:8050/releases/${id}/?${filters}`,
                );

                if (!response.ok) {
                    throw new Error("Erro ao buscar lançamentos");
                }

                const data = await response.json();

                setDados(data);

            } catch (error) {
                if (error.name !== "AbortError") {
                    setErro(error.message);
                }
            } finally {
                if (!controller.signal.aborted) {
                    setCarregando(false);
                }
            }
        }

        buscarLancamentos();

        return () => controller.abort();

    }, [id, filters]);

    return { dados, erro, carregando };
}