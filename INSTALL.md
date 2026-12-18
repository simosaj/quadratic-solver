# cloner le repo:
    ```powershell
    git clone https://github.com/simosaj/quadratic-solver.git
    cd quadratic-solver
    ```

# créer et activer le venv:
    ```powershell
    py -m venv .venv
    .venv\Scripts\Activate.ps1
    ```

# crèer le fichier requirements.txt contenant une seule ligne:
    ```powershell
    pytest
    ```
# puis, venv activé:
    ```powershell
    pip install -r requirements.txt
    ```

# pour lancer les tests:
    ```powershell
    pytest -v
    ```
