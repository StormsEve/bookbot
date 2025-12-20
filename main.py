from stats import count_words, count_chars, output
import sys

def get_book_text(give_file):

	with open(give_file) as f:
		file_contents = f.read()

	return file_contents


def main():

	if len(sys.argv) == 2:
		give_file = sys.argv[1]
		text = get_book_text(give_file)
		word_num = count_words(text)
		letter_num = count_chars(text)
		sortput = output(letter_num)
		print("============ BOOKBOT ============")
		print(f"Analyzing book found at {give_file}...")
		print("----------- Word Count ----------")
		print(f"Found {word_num} total words")
		print("--------- Character Count -------")
		for c_d_item in sortput:
			character = c_d_item["char"]
			count = c_d_item["num"]
			if character.isalpha():
				print(f"{character}: {count}")
		print("============= END ===============")
	else:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)

main()