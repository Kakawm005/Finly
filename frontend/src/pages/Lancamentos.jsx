import Base from '../components/Base'
import dayjs from '../lib/dayjs'

import './lancamentos.css'

import { useState } from "react";
import { useReleases } from "../hooks/useRelease";
import { useParams, useSearchParams } from "react-router-dom";

function Lancamentos() {

    const { id } = useParams();

    const [filters, setFilters] = useSearchParams();

    const { dados, erro, carregando } = useReleases(
        id,
        filters.toString()
    );


    function handleFilter(e) {
        e.preventDefault();

        const formData = new FormData(e.currentTarget);
        const params = new URLSearchParams(formData);

        setFilters(params);
    }


    const mes = () => dayjs().format('MMMM');
    
    return (
        <>
        <Base>
            <nav>
                <h1>Lançamentos</h1>
            </nav>
            <section className='releases'>
                <div className='income'>
                    <h2>Receitas de {mes()}</h2>
                    <p>{dados?.lancamentos?.movement?.total_expenses}</p>
                </div>
                <div className='expense'>
                    <h2>Despesas de {mes()}</h2>
                    <p>{dados?.lancamentos?.movement?.total_despenses}</p>
                </div>
            </section>
            <section className='releases-search'>
                <header>
                    <form onSubmit={handleFilter}>
                        <div className='search'>
                            <h3>Pesquisar</h3>
                            <input type="text" name="search" placeholder='Descrição ou Categoria...'/>                            
                        </div>
                        <h3>Tipo</h3>
                        <div className='releases-type'>
                            <div>
                                <input type="radio" id='Todos' name='releases-type' value="all" defaultChecked/>
                                <label htmlFor="Todos">Todos</label>   
                            </div>
                            <div>
                                <input type="radio" id='Receitas' name='releases-type' value="RE" />
                                <label htmlFor="Receitas">Receitas</label>
                            </div>
                            <div>
                                <input type="radio" id='Despesas'  name='releases-type' value="DE" />
                                <label htmlFor="Despesas">Despesas</label>                                
                            </div>
                        </div>
                        <div className='period-status'>
                            <div>
                                <label htmlFor="period">Período: </label>
                                <select name="period" id="period" defaultValue="month">
                                    <option value="month" >Este mês</option>
                                    <option value="previous">Mês anterior</option>
                                    <option value="90days">Últimos 90 dias</option>
                                    <option value="all">Todo o período</option>
                                </select>                                
                            </div>
                            <div>
                                <label htmlFor="status">Status: </label>
                                <select name="status" id="status" defaultValue="all">
                                    <option value="all" >Todos</option>
                                    <option value="pay">Pago / Recebido</option>
                                    <option value="pending">Pendente</option>
                                </select>                                
                            </div>
                        </div>
                        <div className='period-status'>
                            <button type="submit">Filtrar</button>                            
                        </div>
                    </form>                    
                </header>
                <hr/>
                <section className='releases-result'>

                </section>
            </section>
        </Base>
        </>
    )
}

export default Lancamentos