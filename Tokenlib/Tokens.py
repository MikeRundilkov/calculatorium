class tokeniser:
    def find_all_chars_positions(self,text):
        result = {}
        for index, char in enumerate(text):
            if char not in result:
                result[char] = []
            result[char].append(index)
        return result

    def check_combination(self,text, combination):
        return combination in text

    def find_combination_positions(self,text, combination):
        positions = []
        start = 0
        while True:
            pos = text.find(combination, start)
            if pos == -1:  # не найдено
                break
            positions.append(pos)
            start = pos + 1  # ищем дальше
        return positions
    def return_bigtokens(self,text,combinations):
        result = []
        for combo in combinations:
            if self.check_combination(text, combo):
                positions = self.find_combination_positions(text, combo)
                print(f" {combo} найдено на позициях: {positions}")
                result.append({"token": combo, "result": positions})
            else:
                print(f" {combo} не найдено")
        return result
    def return_tokens(self,text):

        positions = self.find_all_chars_positions(text)

        print(f"\nТекст: '{text}'")
        print(f"Длина: {len(text)} символов\n")
        result = []
        for char, pos in positions.items():
            pos_str = ', '.join(map(str, pos))
            print(f"Символ '{char}' встречается {len(pos)} раз(а) на позициях: {pos_str}")
            result.append({"token": char, "result": pos_str})
        return result
what=input()
combinations = ["пр", "ра", "ам", "ми", "ро"]
x = tokeniser()
print(str(x.return_tokens(what)))
print(str(x.return_bigtokens(what,combinations)))
