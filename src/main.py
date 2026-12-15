from storage import Storage
from errors import FileProblemError

try:
    storage=Storage()
    storage.print_storage()
except FileProblemError as e:
    print(f'Nie da się uruchomić pliku {e}')