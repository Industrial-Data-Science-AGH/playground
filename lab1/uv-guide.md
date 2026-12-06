# Poradnik korzystania z `uv`

Narzędzie `uv` automatycznie pobiera wymaganą wersję Pythona, tworzy izolowane środowisko `.venv` i synchronizuje zależności na podstawie istniejącego pliku `pyproject.toml`. <br>
Na ten moment najważniejsze są dla was kroki 1,2,3.

---

## 1. Instalacja `uv`

Wybierz komendę odpowiednią dla swojego systemu operacyjnego.

### Linux i macOS
Oficjalny skrypt instalacyjny:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
*Alternatywnie przez menedżery pakietów:* `sudo dnf install uv` (Fedora) lub `brew install uv` (macOS).

### Windows (PowerShell)
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
*Alternatywnie przez WinGet:* `winget install --id=astral-sh.uv -e`

> **Ważne:** Po instalacji zamknij i otwórz ponownie terminal, a następnie zweryfikuj instalację:
> ```bash
> uv --version
> ```

---

## 2. Synchronizacja projektu z `pyproject.toml`

Przejdź do katalogu głównego projektu (tam, gdzie znajduje się plik `pyproject.toml`) i uruchom synchronizację:

```bash
cd sciezka/do/projektu
uv sync
```

Komenda wykonuje trzy operacje jednocześnie:
1. Pobiera odpowiednią wersję Pythona (jeśli brakuje jej w systemie).
2. Tworzy lokalny folder środowiska wirtualnego `.venv`.
3. Instaluje wszystkie zależności i generuje plik `uv.lock` gwarantujący powtarzalność instalacji.

### Przydatne flagi:
* `uv sync --no-dev` — instaluje tylko pakiety produkcyjne (pomija grupę `dev`).
* `uv sync --locked` — instaluje dokładnie wersje zapisane w `uv.lock` (zalecane w CI/CD oraz na produkcji).

---

## 3. Uruchamianie kodu i narzędzi

Nie musisz ręcznie aktywować środowiska `.venv`. Używaj prefiksu `uv run`, który automatycznie wykonuje polecenia w kontekście środowiska projektu:

```bash
uv run python main.py
uv run pytest
```

### Ręczna aktywacja środowiska (zalecane)
Jeśli zewnętrzne narzędzie lub IDE wymaga klasycznej aktywacji `.venv`:
* **Linux / macOS:** `source .venv/bin/activate`
* **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`
* **Windows (CMD):** `.venv\Scripts\activate.bat`

---

## 4. Dodawanie, usuwanie i aktualizacja pakietów 

Nie edytuj ręcznie sekcji zależności w `pyproject.toml` — zarządzaj nimi z poziomu terminala, aby `uv` na bieżąco aktualizował zarówno `pyproject.toml`, jak i `uv.lock`:

* **Dodanie pakietu:**
  ```bash
  uv add requests fastapi
  ```
* **Dodanie pakietu deweloperskiego (np. linter, testy):**
  ```bash
  uv add --dev ruff pytest
  ```
* **Usunięcie pakietu:**
  ```bash
  uv remove requests
  ```
* **Aktualizacja pakietów do najnowszych dozwolonych wersji:**
  ```bash
  uv lock --upgrade
  uv sync
  ```

---

## 5. Zarządzanie wersją Pythona w projekcie

Jeśli projekt wymaga konkretnej wersji interpretera, zainstaluj ją i przypnij za pomocą `uv`:

```bash
uv python install 3.12
uv python pin 3.12
```

Komenda `pin` tworzy plik `.python-version`, dzięki czemu każdy kolejny `uv sync` lub `uv run` użyje dokładnie tej wersji Pythona.