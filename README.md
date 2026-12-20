# Hello World Printer

Aplikacja Flask wyświetla powitanie w wybranym formacie. Podstawowe zapytanie do `/` zwraca `Alan Hello World!`. Lista obsługiwanych formatów jest dostępna pod adresem `/outputs`.

## Uruchomienie w Git Bash na Windows

Potrzebujesz Pythona 3, narzędzia Make i programu curl. Do budowania obrazów i uruchamiania kontenerów potrzebny jest również Docker.

```bash
git clone https://github.com/tetrich23/2026_I_N_INFih_LA.git
cd 2026_I_N_INFih_LA
python -m venv .venv
source .venv/Scripts/activate
make deps
make run
```

Jeśli masz już projekt i środowisko, zacznij w katalogu projektu od aktywacji środowiska. W systemie Linux lub macOS użyj `source .venv/bin/activate`.

Zostaw serwer w pierwszym oknie i otwórz drugie okno terminala.

```bash
curl --fail 'http://127.0.0.1:5000/'
curl --fail 'http://127.0.0.1:5000/outputs'
curl --fail 'http://127.0.0.1:5000/?output=json'
curl --fail 'http://127.0.0.1:5000/?output=xml'
curl --fail 'http://127.0.0.1:5000/?name=apolonia&output=json'
```

Parametr `name` zmienia imię w pojedynczej odpowiedzi. Jeśli go pominiesz lub podasz pustą wartość, serwer użyje imienia Alan. Parametr `output` przyjmuje wartości `plain`, `plain_uppercase`, `plain_lowercase`, `json` i `xml`. Domyślnie serwer zwraca zwykły tekst.

Serwer zatrzymasz skrótem Ctrl+C. Polecenie `deactivate` wyłączy środowisko wirtualne.

## Polecenia Makefile

Wykonuj polecenia w głównym katalogu projektu. W każdym nowym terminalu aktywuj środowisko przed uruchomieniem narzędzi Pythona.

| Polecenie | Działanie |
| --- | --- |
| `make deps` | Instaluje zależności aplikacji i testów. |
| `make lint` | Sprawdza kod aplikacji i testów za pomocą Flake8. |
| `make run` | Uruchamia lokalny serwer Flask na porcie 5000. |
| `make test` | Uruchamia testy za pomocą pytest. |
| `make test_smoke` | Sprawdza, czy działający serwer odpowiada na żądanie do `/`. |
| `make docker_build` | Buduje obraz `hello-world-printer` na podstawie Dockerfile. |
| `make docker_run` | Buduje obraz i uruchamia kontener `hello-world-printer-dev` na porcie 5000. |
| `make docker_push` | Publikuje zbudowany obraz w Docker Hub. |

Przed użyciem `make docker_run` zwolnij port 5000. Jeśli kontener o podanej nazwie już istnieje i jest zatrzymany, możesz go wznowić poleceniem `docker start hello-world-printer-dev`.

## CircleCI, Docker Hub i Azure

Plik `.circleci/config.yml` definiuje dwa zadania. `build-and-test` instaluje zależności, uruchamia linter oraz testy i buduje obraz. Na gałęzi `master` to zadanie widnieje jako `build-and-publish` i dodatkowo publikuje obraz w [Docker Hub](https://hub.docker.com/r/tetrich23/hello-world-printer/tags) z tagami `latest` i SHA commita.

Po udanej publikacji `deploy` loguje się do Azure przez OIDC i aktualizuje aplikację w Azure Container Apps. Test HTTPS porównuje zawartość `/static/build-sha.txt` z SHA wdrażanego commita i sprawdza kod HTTP 200 na stronie głównej. Plik identyfikujący wersję powstaje w CircleCI podczas budowania obrazu.

Publikacja korzysta z kontekstu `dockerhub`. Zmienne `USERNAME`, `DOCKER_PASSWORD` i `TAGNAME` oznaczają odpowiednio nazwę użytkownika, token Docker Hub i pełną nazwę obrazu z tagiem. Dane logowania przechowuj poza repozytorium. Kontekst `azure` zawiera identyfikatory klienta, dzierżawy i subskrypcji.
