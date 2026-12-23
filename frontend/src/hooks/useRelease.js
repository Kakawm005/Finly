import { useState, useEffect } from "react";
import { apiGet } from "../api/api";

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
                const data = await apiGet(
                    `/releases/releases/${id}/${filters ? `?${filters}` : ""}`,
                    { signal: controller.signal },
                );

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

        if (id) buscarLancamentos();

        return () => controller.abort();

    }, [id, filters]);

    return { dados, erro, carregando };
}
