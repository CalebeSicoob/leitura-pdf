import PyPDF2

from pathlib import Path

# Usando Path para lidar melhor com caminhos de arquivo
arquivo_pdf = str(Path(r"c:\Users\calebeh1000_00\Documents\automação leituraPDF.pdf"))


def abrirArquivo():
    try:
        print(f"Tentando abrir o arquivo: {arquivo_pdf}")
        with open(arquivo_pdf,"rb") as arquivo:
            print("Arquivo aberto com sucesso")
            leitor_pdf = PyPDF2.PdfReader(arquivo)
            print(f"Número de páginas: {len(leitor_pdf.pages)}")
            texto = ""
            for i, pagina in enumerate(leitor_pdf.pages):
                print(f"Lendo página {i+1}")
                # Tenta extrair o texto com diferentes parâmetros
                texto_pagina = pagina.extract_text(extraction_mode="layout")
                if not texto_pagina:
                    texto_pagina = pagina.extract_text(extraction_mode="raw")
                texto += texto_pagina or ""
                print(f"Conteúdo encontrado na página {i+1}: {len(texto_pagina or '') > 0}")
            return texto
    except FileNotFoundError:
        return f"Erro: O arquivo {arquivo_pdf} não foi encontrado."
    except Exception as e:
        return f"Erro ao ler o arquivo: {str(e)}"

print("conteudo do arquivo PDF:")
print(abrirArquivo())