# API de chamados

**Nome completo:** Vitória Cavalcante Souza

## Objetivo

API Flask para cadastrar, listar e consultar chamados. Os dados ficam em
memória e são perdidos quando o servidor reinicia.

## Instalação

Com o [uv](https://docs.astral.sh/uv/) instalado, sincronize o ambiente e as
dependências do projeto:

```bash
uv sync --locked
```

## Como executar

Na raiz do projeto, inicie a aplicação:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Endpoints

- `GET /` — confirma que a API está em funcionamento.
- `POST /chamados` — cadastra um chamado e retorna o registro criado com
  status HTTP `201`.
- `GET /chamados` — lista todos os chamados (retorna `[]` quando não houver).
- `GET /chamados/<id>` — consulta um chamado pelo identificador; retorna HTTP
  `404` com `{"mensagem": "Chamado não encontrado"}` quando não existir.

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```

O registro retornado contém os campos enviados, além do `id` e do status
inicial `"aberto"`. Use o ID retornado para consultar esse chamado:

```bash
curl -i http://localhost:5000/chamados/1
```

Para listar os chamados:

```bash
curl -i http://localhost:5000/chamados
```

Para acessar a rota inicial:

```bash
curl -i http://localhost:5000/
```
