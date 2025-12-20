def count_words(text):

	split_text = text.split()
	num_words = len(split_text)

	return num_words


def count_chars(text):
	letters = {}
	for char in text:
		char = char.lower()
		if char in letters:
			letters[char] += 1
		else:
			letters[char] = 1
		
	return letters


def helper(letters):
	return letters["num"]


def output(letters):
	sorted_list = []
	for letter, number in letters.items():
		char_data = {"char": letter, "num": number}
		sorted_list.append(char_data)
	sorted_list.sort(reverse=True, key=helper)
	return sorted_list