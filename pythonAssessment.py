def count_specific_word(text, search_word):
    if text == "" or search_word == "":
        return 0


    # makes python case insensitive
    text = text.lower()
    search_word = search_word.lower().strip()

    # split text into a list of words
    words = text.split()

    # counting matching words (engine) -> strips attached punctuation and matches it to the rest
    count = 0 
    index = 0 # (edge case)


    while index < len(words):
        clean_word = words[index].strip(".,!?;:\"'“”’()-")
        if clean_word == search_word:
            count += 1
        else:
            pass
        index += 1  # Move to the next word (prevents an infinite loop!)

    return count


def identify_most_common_word(text):
    # edge case
    if text == "" or text.strip() == "":
        return None

    words = text.lower().split()

    # keeping track of the winning word
    most_common = None
    highest_count = 0

    for word in words:
        clean_word = word.strip(".,!?;:\"'“”’()")
        if clean_word != "":
            current_count = count_specific_word(text, clean_word)
            if current_count > highest_count:
                highest_count = current_count
                most_common = clean_word

                return most_common


def calculate_average_word_length(text):
    # Edge case
    if text == "" or text.strip() == "":
        return 0
    words = text.split()

    total_letters = 0
    valid_word_count = 0
    for word in words:
        #strips punctuation of the word
        clean_word = word.strip(".,!?;:\"'“”’()-")
        if clean_word != "": #ensures extra symbols are not counted as words
            total_letters += len(clean_word) #add the number to the letter count
            valid_word_count += 1

        if valid_word_count == 0:
            return 0
    average = total_letters / valid_word_count
    return average

def count_paragraphs(text):
    if text == "" or text.strip() == "":
        return 1
    lines = text.splitlines()

    paragraph_count = 0
    in_paragraph = False  # Tracks whether we are currently reading a block of text

    for line in lines:
        if line.strip() != "" and not in_paragraph:
            # If we weren't already in a paragraph, count a new one
            paragraph_count += 1
            in_paragraph = True
        else:

  # We hit an empty line, so the current paragraph has ended
            in_paragraph = False

    return paragraph_count

def count_sentences(text):
     # Edge case: an empty string (or only spaces) should return 1
    if text == "" or text.strip() == "":
        return 1

    words = text.split()
    sentence_count = 0

    for word in words:
        clean_word = word.strip("\"'“”’()")

        if clean_word != clean_word.strip(".!?"):
            sentence_count += 1

 # Fallback: if text has words but no ending punctuation, count as 1
    if sentence_count == 0:
        return 1

    return sentence_count


article = """ACME Inc. Unveils Revolutionary Apple Pie Machine, Transforming Baking with Automation

ACME Inc., a leading innovator in culinary technology, has launched a groundbreaking new device that promises to revolutionize the way apple pies are made. Dubbed the “Apple Pie Master,” this machine combines cutting-edge technology with traditional baking techniques to automate the entire pie-making process, ensuring perfect pies every time.

At a press conference held at ACME Inc.'s headquarters in Springfield, the company's CEO, Jane Doe, introduced the Apple Pie Master to an eager audience of journalists, culinary experts, and industry insiders. "Our goal has always been to make cooking and baking accessible and enjoyable for everyone, and with the Apple Pie Master, we are making a giant leap forward," Doe stated.

The Apple Pie Master is designed to simplify the baking process while maintaining the quality and taste of a homemade pie. The machine is equipped with AI-driven sensors that can analyze the quality of ingredients, adjust cooking times, and even replicate intricate baking techniques perfected by master chefs. “This isn't just about saving time; it's about enhancing the baking experience and ensuring consistent results,” Doe explained.

Unpacking the Technology

The heart of the Apple Pie Master lies in its advanced artificial intelligence system. This system is programmed to perform tasks such as peeling and slicing apples, mixing ingredients, and rolling out pie crusts. According to ACME Inc.'s head of product development, Dr. Emily Clark, “The AI not only replicates human actions but learns from each pie made, adjusting its techniques to improve the next one.”

Another innovative feature of the Apple Pie Master is its real-time monitoring capabilities. Cameras and sensors inside the machine provide continuous feedback during the pie-making process, allowing the AI to make micro-adjustments to the temperature and cooking times as needed. This ensures that each pie is baked to golden perfection.

User-Friendly Features

ACME Inc. has designed the Apple Pie Master with user experience in mind. The machine features a sleek, user-friendly interface with pre-programmed settings for different pie recipes. Users can select options for crust type, spice levels, and even the variety of apples they want to use. “We want to cater to all taste preferences, from the traditional to the adventurous,” said marketing director, Tom Nguyen.

The machine also includes a mobile app, allowing users to start the baking process from their smartphones. This app not only controls the machine but also provides users with tips, recipes, and the option to order ingredients directly through ACME Inc.'s partners.

Environmental and Economic Impact

ACME Inc. is also proud of the Apple Pie Master’s environmental credentials. The machine is built from recycled materials and designed to operate with minimal energy consumption. “Sustainability is at the core of all our product designs,” emphasized environmental consultant Lisa Green, who collaborated on the project.

Economically, the Apple Pie Master could have significant implications for both commercial and home bakers. By reducing the time and skill required to make high-quality pies, it opens up new business opportunities for small bakeries and restaurants, and it provides a cost-effective solution for busy consumers who crave homemade desserts without the fuss.

Market Response and Availability

The response to the Apple Pie Master has been overwhelmingly positive. Early adopters and reviewers have praised its ease of use and the quality of the pies it produces. Culinary blogger Mark Spencer commented, “It’s like having a professional baker in your kitchen. The pies are consistently excellent, with perfectly flaky crusts and rich, flavorful fillings.”

ACME Inc. plans to make the Apple Pie Master available online and in select retail stores starting next month. The company has set a competitive price point to make this innovative technology accessible to a broad audience.

The Future of Automated Baking

Looking ahead, ACME Inc. plans to expand its range of automated baking machines. “The Apple Pie Master is just the beginning,” said CEO Jane Doe. “We’re exploring machines for other types of desserts and complex dishes. Our vision is to automate parts of the cooking process without sacrificing the art of cooking.”

The Apple Pie Master from ACME Inc. represents a significant advancement in the field of culinary technology. By automating the process of baking apple pies, this machine not only makes baking more accessible but also sets a new standard for the integration of technology in traditional cooking practices. As more consumers and businesses adopt this technology, it could well redefine our cooking experiences and expectations.

"""
print("Specific word count ('pie'):", count_specific_word(article, "pie"))
print("Most common word:", identify_most_common_word(article))
print("Average word length:", round(calculate_average_word_length(article), 2))
print("Paragraph count:", count_paragraphs(article))
print("Sentence count:", count_sentences(article))





