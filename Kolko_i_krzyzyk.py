# Tic Tac Toe – komputer (X) zaczyna i gra optymalnie
# Komentarze są po chłopsku, żebyś mógł czytać i ogarniać

# Funkcja drukuje planszę
def print_board(board):
    # Lecimy po trzech wierszach: 0,1,2
    for row in range(3):
        # Zaczynamy pustą linię, będziemy doklejać znaki
        line = ""
        # W każdym wierszu są trzy kolumny: 0,1,2
        for col in range(3):
            # Liczymy indeks pola w liście board
            # wiersz 0 → pola 0,1,2
            # wiersz 1 → pola 3,4,5
            # wiersz 2 → pola 6,7,8
            cell = board[row * 3 + col]
            # Jeśli pole jest puste (None) – pokaż "-"
            if cell is None:
                line += "-"
            else:
                # Jak jest X albo O – doklej ten znak
                line += cell
        # Po zbudowaniu linii, drukujemy ją
        print(line)


# Funkcja sprawdza, czy ktoś wygrał
def check_winner(board):
    # Wszystkie możliwe linie wygrywające – trójki indeksów
    winning_lines = [
        (0, 1, 2),  # rząd górny
        (3, 4, 5),  # rząd środkowy
        (6, 7, 8),  # rząd dolny
        (0, 3, 6),  # kolumna lewa
        (1, 4, 7),  # kolumna środkowa
        (2, 5, 8),  # kolumna prawa
        (0, 4, 8),  # przekątna główna
        (2, 4, 6),  # przekątna druga
    ]
    # Sprawdzamy każdą linię po kolei
    for a, b, c in winning_lines:
        # Jeśli pierwsze pole nie jest puste
        # i wszystkie trzy pola mają ten sam znak
        if board[a] is not None and board[a] == board[b] == board[c]:
            # Zwracamy zwycięzcę: "X" albo "O"
            return board[a]
    # Jak żadna linia nie spełnia warunku – nikt nie wygrał
    return None


# Funkcja sprawdza, czy plansza jest pełna
def is_full(board):
    # Przechodzimy po wszystkich polach
    for cell in board:
        # Jak znajdziemy puste – plansza nie jest pełna
        if cell is None:
            return False
    # Jak nie było pustego pola – plansza pełna
    return True


# Zwraca listę wolnych pól (indeksy 0..8)
def available_moves(board):
    moves = []  # tutaj zbierzemy wolne miejsca
    # Idziemy po wszystkich 9 indeksach
    for i in range(9):
        # Jak pole jest puste – dodajemy ten indeks
        if board[i] is None:
            moves.append(i)
    return moves


# Serce sztucznej inteligencji – minimax
def minimax(board, maximizing):
    """
    minimizing/maximizing:
    - jak maximizing == True → tura komputera (X), chcemy jak najlepszy wynik
    - jak maximizing == False → tura człowieka (O), zakładamy że gra najlepiej przeciwko nam
    """

    # Najpierw sprawdzamy, czy ktoś już wygrał
    winner = check_winner(board)
    if winner == "X":
        # Komputer wygrał – dla niego super: +1
        return 1, None
    if winner == "O":
        # Człowiek wygrał – dla kompa źle: -1
        return -1, None
    # Jak nie ma zwycięzcy, ale plansza pełna – remis
    if is_full(board):
        return 0, None

    # Jeśli teraz ruch komputera (X)
    if maximizing:
        # Ustawiamy bardzo słaby wynik na start
        best_score = -2
        best_move = None
        # Sprawdzamy każdy możliwy ruch
        for move in available_moves(board):
            # Symulujemy: komputer stawia X na danym polu
            board[move] = "X"
            # Teraz kolej człowieka – wywołujemy minimax dla niego
            score, _ = minimax(board, False)
            # Cofamy ruch (sprzątamy po symulacji)
            board[move] = None
            # Jak wynik po tym ruchu jest lepszy niż dotychczasowy
            if score > best_score:
                best_score = score
                best_move = move
        # Zwracamy najlepszy wynik i najlepszy ruch
        return best_score, best_move
    else:
        # Teraz tura człowieka (O) – on chce nam zaszkodzić,
        # czyli my traktujemy jego ruch jak minimalizację wyniku
        best_score = 2
        best_move = None
        for move in available_moves(board):
            # Symulujemy: człowiek stawia O
            board[move] = "O"
            # Teraz znowu będzie kolej komputera
            score, _ = minimax(board, True)
            # Cofamy symulację
            board[move] = None
            # Człowiek wybierze dla nas najgorszy wynik,
            # więc tutaj szukamy najmniejszego score
            if score < best_score:
                best_score = score
                best_move = move
        return best_score, best_move


# Komputer wykonuje ruch
def computer_move(board):
    # Wołamy minimax – pytamy: jaki ruch jest najlepszy dla X?
    _, move = minimax(board, True)
    # Wstawiamy X na wybrane pole
    board[move] = "X"


# Ruch użytkownika
def user_move(board):
    # Pętla, dopóki nie poda poprawnego ruchu
    while True:
        # Pokazujemy aktualną planszę
        print_board(board)
        # Pytamy o numer pola (1-9)
        user_input = input("Podaj numer pola (1-9) i naciśnij Enter: ")
        # Spróbujemy zamienić tekst na liczbę
        try:
            field_id = int(user_input)
        except ValueError:
            # Jak się nie da – ktoś wpisał np. literę – błąd
            print("Błąd")
            continue

        # Sprawdzamy zakres – musi być od 1 do 9
        if field_id < 1 or field_id > 9:
            print("Błąd")
            continue

        # Zamieniamy numer pola (1–9) na indeks listy (0–8)
        index = field_id - 1
        # Jeśli pole jest już zajęte – błąd
        if board[index] is not None:
            print("Błąd")
            continue

        # Jak wszystko ok – stawiamy O
        board[index] = "O"
        # Wychodzimy z pętli – ruch wykonany
        break


# Główna pętla gry
def main():
    # Tworzymy pustą planszę – 9 pól, każde None (puste)
    board = [None] * 9

    # Pętla dopóki gra się nie skończy
    while True:
        # Najpierw ruch komputera (X)
        computer_move(board)

        # Sprawdzamy, czy komputer wygrał
        winner = check_winner(board)
        if winner == "X":
            print_board(board)
            print("Przegrana")  # Ty przegrałeś
            break

        # Sprawdzamy, czy mamy remis (plansza pełna)
        if is_full(board):
            print_board(board)
            print("Remis")
            break

        # Teraz Twój ruch (O)
        user_move(board)

        # Sprawdzamy, czy użytkownik wygrał
        winner = check_winner(board)
        if winner == "O":
            print_board(board)
            print("Wygrana użytkownika")
            # teoretycznie nie powinno się udać, jeśli AI gra idealnie
            break

        # Sprawdzamy ponownie remis po Twoim ruchu
        if is_full(board):
            print_board(board)
            print("Remis")
            break


# Standardowy „start programu” w Pythonie
if __name__ == "__main__":
    main()