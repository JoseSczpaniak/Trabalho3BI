import requests
import json

# URL base da API (altere para a URL da Vercel em produção)
BASE_URL = "http://localhost:8000"

def test_api():
    print("🧪 Testando API FastAPI")
    print("=" * 50)
    
    # Testar rota raiz
    print("1. Testando rota raiz...")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"✅ Status: {response.status_code}")
        print(f"✅ Resposta: {response.json()}")
    except Exception as e:
        print(f"❌ Erro: {e}")
    
    print("\n" + "=" * 50)
    
    # Testar cadastro de usuário
    print("2. Testando cadastro de usuário...")
    user_data = {
        "email": "teste@exemplo.com",
        "password": "senha123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        if response.status_code == 200:
            print("✅ Usuário criado com sucesso!")
            user = response.json()
            print(f"✅ ID: {user['id']}, Email: {user['email']}")
        elif response.status_code == 400:
            print("⚠️  Usuário já existe, tentando login...")
        else:
            print(f"❌ Erro: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"❌ Erro: {e}")
    
    print("\n" + "=" * 50)
    
    # Testar login
    print("3. Testando login...")
    try:
        response = requests.post(f"{BASE_URL}/auth/login", json=user_data)
        if response.status_code == 200:
            print("✅ Login realizado com sucesso!")
            token_data = response.json()
            access_token = token_data["access_token"]
            print(f"✅ Token: {access_token[:50]}...")
            
            # Testar listagem de produtos
            print("\n4. Testando listagem de produtos...")
            headers = {"Authorization": f"Bearer {access_token}"}
            response = requests.get(f"{BASE_URL}/products", headers=headers)
            print(f"✅ Status: {response.status_code}")
            products = response.json()
            print(f"✅ Produtos encontrados: {len(products)}")
            
            # Testar criação de produto
            print("\n5. Testando criação de produto...")
            product_data = {
                "name": "Produto Teste",
                "price": 99.90,
                "description": "Produto criado durante teste"
            }
            response = requests.post(f"{BASE_URL}/products", json=product_data, headers=headers)
            if response.status_code == 200:
                product = response.json()
                print("✅ Produto criado com sucesso!")
                print(f"✅ ID: {product['id']}, Nome: {product['name']}, Preço: R${product['price']}")
                
                # Testar atualização de produto
                print("\n6. Testando atualização de produto...")
                update_data = {
                    "name": "Produto Atualizado",
                    "price": 149.90,
                    "description": "Produto atualizado durante teste"
                }
                response = requests.put(f"{BASE_URL}/products/{product['id']}", json=update_data, headers=headers)
                if response.status_code == 200:
                    updated_product = response.json()
                    print("✅ Produto atualizado com sucesso!")
                    print(f"✅ Novo nome: {updated_product['name']}, Novo preço: R${updated_product['price']}")
                else:
                    print(f"❌ Erro na atualização: {response.status_code} - {response.text}")
                    
            else:
                print(f"❌ Erro na criação: {response.status_code} - {response.text}")
                
        else:
            print(f"❌ Erro no login: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"❌ Erro: {e}")
    
    print("\n" + "=" * 50)
    print("✅ Testes concluídos!")

if __name__ == "__main__":
    test_api()
