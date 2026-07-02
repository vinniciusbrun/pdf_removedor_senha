import os
import subprocess
import sys
import itertools
import string
import time
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

def install_package(package):
    """Instala pacote automaticamente"""
    print(f"Instalando {package}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package, "--quiet"])
        print(f"✅ {package} instalado com sucesso!")
        return True
    except:
        print(f"❌ Falha ao instalar {package}")
        return False

# Verificação e instalação automática de dependências
print("🔍 Verificando dependências...\n")
dependencies = ["pypdf", "tqdm"]

for dep in dependencies:
    try:
        if dep == "pypdf":
            import pypdf
        elif dep == "tqdm":
            from tqdm import tqdm
    except ImportError:
        install_package(dep)

# Agora importa
from pypdf import PdfReader, PdfWriter
from tqdm import tqdm

def load_progress(progress_file):
    if os.path.exists(progress_file):
        try:
            with open(progress_file, 'r') as f:
                return json.load(f)
        except:
            pass
    return {"current": "", "found": False}

def save_progress(progress_file, current):
    with open(progress_file, 'w') as f:
        json.dump({"current": current}, f)

def main():
    print("\n🔓 PDF Password Cracker v3.1 - Avançado com Auto-Instalação\n")
    
    # PDF
    pdf_files = [f for f in os.listdir('.') if f.lower().endswith('.pdf')]
    if pdf_files:
        print("PDFs encontrados na pasta:")
        for i, f in enumerate(pdf_files, 1):
            print(f"  {i}. {f}")
        choice = input("\nEscolha o número ou digite o nome: ").strip()
        pdf_path = pdf_files[int(choice)-1] if choice.isdigit() else choice
    else:
        pdf_path = input("Nome/caminho do PDF: ").strip()

    if not os.path.exists(pdf_path):
        print("❌ PDF não encontrado!")
        return

    # Máscara
    print("\n💡 Exemplo: 0082????")
    mask = input("Máscara (? = desconhecido): ").strip() or "?" * 8

    # Conjunto de caracteres
    print("\nConjunto para os '?':")
    print("1. Apenas números")
    print("2. Letras minúsculas + números")
    print("3. Letras + números")
    print("4. Completo")
    char_choice = input("Escolha (1-4) [1]: ").strip() or "1"

    if char_choice == "1":
        chars = string.digits
    elif char_choice == "2":
        chars = string.ascii_lowercase + string.digits
    elif char_choice == "3":
        chars = string.ascii_letters + string.digits
    else:
        chars = string.ascii_letters + string.digits + string.punctuation[:10]

    # Progresso
    progress_file = f"{Path(pdf_path).stem}_progress.json"
    progress = load_progress(progress_file)

    # Execução
    start_time = time.time()
    found_password = None
    unknown_count = mask.count('?')
    total = len(chars) ** unknown_count if unknown_count > 0 else 1

    print(f"\n🚀 Total de combinações: {total:,}")
    print(f"Usando {os.cpu_count() or 4} threads\n")

    def test_password(pwd):
        try:
            reader = PdfReader(pdf_path)
            if reader.decrypt(pwd) > 0:
                return pwd
        except:
            pass
        return None

    positions = [i for i, c in enumerate(mask) if c == '?']
    
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 4) as executor:
        futures = []
        for combo in itertools.product(chars, repeat=len(positions)):
            candidate = list(mask)
            for pos, char in zip(positions, combo):
                candidate[pos] = char
            pwd = ''.join(candidate)

            if pwd <= progress.get("current", ""):
                continue

            futures.append(executor.submit(test_password, pwd))

            if len(futures) >= 500:
                for future in as_completed(futures):
                    result = future.result()
                    if result:
                        found_password = result
                        break
                futures.clear()
                save_progress(progress_file, pwd)
                if found_password:
                    break

    # Resultado final
    if found_password:
        print(f"\n✅ SENHA ENCONTRADA: {found_password}")
        output_path = pdf_path.replace(".pdf", "_desbloqueado.pdf")
        
        reader = PdfReader(pdf_path)
        reader.decrypt(found_password)
        writer = PdfWriter()
        for page in reader.pages:
            writer.add_page(page)
        with open(output_path, "wb") as f:
            writer.write(f)
        
        print(f"📄 PDF desbloqueado: {output_path}")
        if os.path.exists(progress_file):
            os.remove(progress_file)
    else:
        print("\n❌ Senha não encontrada.")

    print(f"⏱️ Tempo total: {time.time() - start_time:.1f} segundos")

if __name__ == "__main__":
    main()