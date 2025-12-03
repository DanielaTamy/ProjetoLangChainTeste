from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

# Dados de teste
fornecedores = ['Siemens', 'ABB', 'Schneider Electric', 'Rockwell Automation', 'Mitsubishi']
modelos_maquina = [
    'CNC-2000', 'LATHE-5500', 'PRESS-3000', 'MILL-7200', 'GRINDER-2500',
    'WELDING-4000', 'ROBOT-6000', 'DRILLING-1500', 'SAWING-2200', 'PUNCH-3500'
]
tipos_documento = ['Relatório Técnico', 'Manual de Operação', 'Folha de Especificação', 'Guia de Manutenção', 'Certificado']

# Criar diretório se não existir
os.makedirs('input_docs', exist_ok=True)

# Limpar PDFs antigos
import glob
for pdf in glob.glob('input_docs/documento_*.pdf'):
    os.remove(pdf)

# Gerar 20 PDFs de teste
for i in range(1, 21):
    filename = f'input_docs/documento_{i:02d}.pdf'
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Dados variados para cada documento
    fornecedor = fornecedores[(i - 1) % len(fornecedores)]
    modelo = modelos_maquina[(i - 1) % len(modelos_maquina)]
    tipo_doc = tipos_documento[(i - 1) % len(tipos_documento)]
    nome_doc = f'{tipo_doc} - Máquina {modelo}'
    
    # Cabeçalho
    c.setFont('Helvetica-Bold', 16)
    c.drawString(50, height - 50, f'Documento Técnico #{i:02d}')
    
    # Conteúdo
    c.setFont('Helvetica-Bold', 12)
    y_position = height - 100
    
    # Informações principais a extrair
    c.drawString(50, y_position, 'INFORMAÇÕES DO DOCUMENTO:')
    y_position -= 25
    
    c.setFont('Helvetica', 11)
    c.drawString(50, y_position, f'Nome do Documento: {nome_doc}')
    y_position -= 20
    
    c.drawString(50, y_position, f'Nome Fornecedor: {fornecedor}')
    y_position -= 20
    
    c.drawString(50, y_position, f'Modelo da Máquina: {modelo}')
    y_position -= 20
    
    c.drawString(50, y_position, f'Tipo: {tipo_doc}')
    y_position -= 20
    
    c.drawString(50, y_position, f'Data: 02 de dezembro de 2025')
    y_position -= 25
    
    # Seção adicional
    c.setFont('Helvetica-Bold', 12)
    c.drawString(50, y_position, 'DETALHES TÉCNICOS:')
    y_position -= 25
    
    c.setFont('Helvetica', 11)
    texts = [
        f'Este documento refere-se à máquina modelo {modelo} fornecida por {fornecedor}.',
        'Especificações técnicas: Conforme padrão industrial ISO 9001.',
        f'Número de série: SN-{i:06d}',
        f'Código do fabricante: MFG-{fornecedor[:3].upper()}-{i:03d}',
        'Status: Documento ativo e validado.',
        '',
        'OBSERVAÇÕES:',
        'Este documento contém informações confidenciais.',
        'A reprodução não autorizada é proibida.',
    ]
    
    for text in texts:
        if text:
            c.drawString(50, y_position, text)
        y_position -= 18
    
    c.save()
    print(f'✓ Criado: documento_{i:02d}.pdf - Fornecedor: {fornecedor}, Modelo: {modelo}')

print(f'\n✓ Total de {20} arquivos PDF criados em input_docs/')
