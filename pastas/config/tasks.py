# config/tasks.py
from crewai import Task

# Few-shot examples (curtos) para orientar o modelo
EXAMPLES = [
    {
        "text": "[Página 2]\nFornecedor: ACME Indústria LTDA\nModelo: ACME-2000\n",
        "json": {
            "nome_do_arquivo": "exemplo1.pdf",
            "nome_do_fornecedor": "ACME Indústria LTDA",
            "modelo_da_maquina": "ACME-2000",
            "source_page": 2,
            "confidence": 0.98
        }
    },
    {
        "text": "[Página 1]\nManufacturer: Siemens\nModel: SINAMICS G120\n",
        "json": {
            "nome_do_arquivo": "exemplo2.pdf",
            "nome_do_fornecedor": "Siemens",
            "modelo_da_maquina": "SINAMICS G120",
            "source_page": 1,
            "confidence": 0.95
        }
    }
]

def extraction_task(agent, text, filename):
    examples_txt = ""
    for ex in EXAMPLES:
        examples_txt += f"EXEMPLO TEXTO:\n{ex['text']}\nEXEMPLO JSON:\n{ex['json']}\n\n"

    prompt = f"""
Você é um extrator que retorna APENAS JSON válido. NÃO invente dados.
Você receberá trechos do documento com indicação de página.
Use os exemplos para formatar a resposta.

{examples_txt}

Agora, com cuidado, gere um JSON com os campos:
- nome_do_arquivo (string)
- nome_do_fornecedor (string | null)
- modelo_da_maquina (string | null)
- source_page (int | null)  # página em que encontrou a informação
- confidence (float entre 0 e 1)  # estimativa da confiança

Se a informação NÃO estiver explícita, coloque null para o campo e confidence 0.0.

Arquivo: {filename}

Texto:
{text}

RESPONDA APENAS COM UM JSON VÁLIDO.
    """

    return Task(
        agent=agent,
        description=prompt,
        expected_output="JSON"
    )
