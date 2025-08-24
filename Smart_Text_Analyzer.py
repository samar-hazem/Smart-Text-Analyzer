# مكتبة لمعالجة الأحرف والرموز
import string  

print("Welcome to The Intelligent Text Processor!")
print("Please enter your text. Type '$$END_TEXT$$' on a new line when you are finished:")

# --------------------------------------------------------------------------------------
# القائمة التفاعلية التي تعرض الأدوات للمستخدم
# Interactive menu

def menu(text):
    undo_stack = []                    # لحفظ التعديلات السابقة
    history_list = [text]              # المحفوظات الكاملة
    text = preprocess_text(text)       # تنظيف النص
    trie = Trie()                      # إنشاء الشجرة
    for word in text.split():
        trie.insert(word)              # إدخال الكلمات للشجرة

     # كلمات للمشاعر
    positive_words = {
    "good", "happy", "great", "excellent", "awesome", "love", "fantastic", "amazing", "wonderful",
    "pleasant", "joyful", "delightful", "cheerful", "brilliant", "positive", "favorable", "nice",
    "glad", "optimistic", "enjoy", "smile", "success", "best", "friendly", "beautiful", "comfort"
}
    negative_words = {
    "bad", "sad", "terrible", "horrible", "awful", "hate", "worst", "poor", "disappointing",
    "angry", "upset", "annoyed", "depressed", "unhappy", "negative", "pain", "ugly", "fear",
    "worse", "fail", "problem", "stress", "hurt", "cry", "difficult", "dislike", "trouble"
}


    while True:
        print("\nWhat would you like to do?")                          # ما الذي ترغب بفعله
        print("1. Word statistics")                                    # احصائيات الكلمات
        print("2. Character statistics")                               # احصائيات الاحرف
        print("3. Search in text")                                     # البحث في النص
        print("4. Replace words")                                      # استبدال الكلمات
        print("5. Undo last change")                                   # التراجع عن التعديل الاخير
        print("6. Show previous history")                              # عرض المحفوظات السابقة
        print("7. Autocomplete a word")                                # الاكمال التلقائي للكلمه
        print("8. Sentiment analysis")                                 # تحليل المشاعر
        print("9. Keyword extraction (most important words)")          # استخراج الكلمات المفتاحية الكلمات الاكثر اهمية
        print("10. Exit the program")                                  # الخروج من البرنامج

        choice = input("Please choose a number from the menu: ").strip()   

        if choice == "1":
            Word_Statistics(text)
        elif choice == "2":
            Character_Statistics(text)
        elif choice == "3":
            search_in_text(text)
        elif choice == "4":
            undo_stack.append(text)
            new_text = word_replacement(text)
            if new_text != text:
                text = preprocess_text(new_text)  
                history_list.append(text)
                trie = Trie()
                for word in text.split():
                    trie.insert(word)
        elif choice == "5":
            text = undo_last_change(undo_stack, text)
            trie = Trie()
            for word in text.split():
                trie.insert(word)
        elif choice == "6":
            show_history(history_list)
        elif choice == "7":
            text_autocomplete(trie)
        elif choice == "8":
            sentiment_analysis(positive_words, negative_words)
        elif choice == "9":
            Keyword_Extraction(text)
        elif choice == "10":
            print("Program terminated. Goodbye!")             # تم انهاء البرنامج الى اللقاء
            break
        else:
            print("Invalid input. Please try again.")# ادخال غير صالح . حاول مرة اخرى

# --------------------------------

# إدخال النص من المستخدم حتى يكتب $$END_TEXT$$
def get_user_input():
    lines = []
    while True:
        line = input()
        if line.strip() == "$$END_TEXT$$":
            break
        lines.append(line)
    full_text = "\n".join(lines)
    return preprocess_text(full_text)

# --------------------------------
# تنظيف النص: إزالة علامات الترقيم وتحويله لأحرف صغيرة
def preprocess_text(text):
    text = text.lower()
    punctuation_to_remove = string.punctuation.replace('!', '').replace('?', '')        # بشيل كل علامات الترقيم لكن التعجب والاستفهام بحذفهم ما بشيلهم
    text = text.translate(str.maketrans('', '', punctuation_to_remove))
    text = ' '.join(text.split())                                                       # تقسم النص الى قائمة من الكلمات وتتجاهل الفراغات الزائدة تقريبا text.split()
#                                                                                       # يعيد تجميع الكلمات بسطر واحد مع وجود فراغ واحد فقط بين كل كلمتين ' '.join(...)
    return text
#--------------------------------

# حساب عدد الكلمات والكلمات الفريدة وتكرار الكلمات
def Word_Statistics(text):
    words = text.split()                                                                  # split() تجزئة النص إلى كلمات باستخدام 
    total_words = len(words)                                                              # حساب عدد الكلمات الكلي
    unique_words = []                                                                     # ليتم التخزين بداخلها الكلمات غير المكررة عن طريق التحقق بلوب unique_wordsانشاء قائمة
    for word in words:
        if word not in unique_words:
            unique_words.append(word)
    num_unique = len(unique_words)
    word_freq = {}                                                                        #  لتخزين كل كلمه كمفتاح وعدد تكرارتها كقيمة word_freq انشاء دكشنري باسم
    for word in words:
        if word in word_freq:
            word_freq[word] += 1
        else:
            word_freq[word] = 1
    sorted_freq = sorted(word_freq.items(), key=lambda item: item[1], reverse=True)       # مع ترتيب تنازلي حسب قيمة التكرار sorted تم استخدام دالة
  
    print(f"\n Total number of words: {total_words}")  # طباعة عدد الكلمات الكلي
    print(f" Number of unique words: {num_unique}")    # عدد الكلمات الفريدة
    for word, freq in sorted_freq[:5]:                 # أكثر 5 كلمات تكرارًا مع عدد مرات ظهورها.
        print(f"   • '{word}': {freq} times")

# --------------------------------
# حساب عدد الأحرف وتكرار كل حرف
def Character_Statistics(text):
    cleaned_text = "".join(ch for ch in text if ch != " ")               # joinال قمت بإزالة جميع الفراغات من النص باستخدام
    total = len(cleaned_text)                                            # لحساب عدد الاحرف بعد ازالة الفراغات
    print(f"\n Number of characters (excluding spaces): {total}")        # طباعة عدد الاحرف , رسالة لاعلام المستخدم
    freq = {}                                                            # value دكشنري لتخزين كل حرف كمفتاح وعدد مرات ظهوره كقيمة 
    for ch in cleaned_text:
        freq[ch] = freq.get(ch, 0) + 1
    print(" Frequency of each character:")
    for ch in sorted(freq):                                              # لترتيب الحروف بشكل ابجدي sorted(freq)
        print("Character " + ch + " appears " + str(freq[ch]) + " times")  

# --------------------------------
# البحث عن كلمة داخل النص
def search_in_text(text):
    # إزالة علامات الترقيم لتسهيل البحث
    punctuation_to_remove = ['.', ',', '!', '?', ':', ';', '"', "'", '(', ')', '[', ']', '{', '}', '…', '/', '\\']
    clean_text = text
    for p in punctuation_to_remove:
        clean_text = clean_text.replace(p, ' ')
    
    sentences = clean_text.split()                                                        # تحويل النص إلى كلمات منفصلة
    query = input("\n Enter the word or phrase you want to search for: ").lower().strip() # ادخال الكلمه مع تحويلها لحروف صغيرة وازالة الفراغات
    found = False
    for i, word in enumerate(sentences):                                                  #  البحث عن تطابق تام
        if query == word:
            print(f"\n Found '{query}' at word position: {i + 1}")                        # إذا وجدنا الكلمة، نعرض رقم موقعها في النص
            found = True
    if not found:
        print(f"\n '{query}' was not found in the text.")                                 # رسالة في حالة لم يتم ايجاد الكلمة

# --------------------------------
# استبدال كلمة بكلمة جديدة في النص
def word_replacement(text):                                                               # تمكّن المستخدم من استبدال جميع تكرارات كلمة معينة بكلمة جديدة داخل النص
    old_word = input("\nEnter the word you want to replace: ").lower().strip()
    new_word = input("Enter the new word: ").lower().strip()
    if old_word not in text.split():                                                      # يتم تقسيم النص إلى قائمة كلمات للبحث عن الكلمة المطلوبة
        print(f"\nThe word '{old_word}' does not exist in the text.")                     # في حالة لم ايجاد الكلمة
        return text

    replaced_text = [new_word if word == old_word else word for word in text.split()]     # انشاء قائمة تحتوي على الكلمة الجديدة بدلا من الكلمة القديمة
    new_text = ' '.join(replaced_text)
    print("\nThe text after replacement will be:")
    print(new_text)

    confirm = input("\nDo you want to save this change? (yes/no): ").strip().lower()      # رسالة تاكيد لطلب المستخدم
    if confirm == "yes":
        print(" Change saved.")
        return new_text
    else:
        print(" Change was not saved.")
        return text

# --------------------------------
# التراجع عن آخر تعديل
def undo_last_change(undo_stack, text):                                                 
    if undo_stack:                                                                        # لتخزين الاصدارات السابقة undo_stack يتم استخدام المكدس
        text = undo_stack.pop()                                                           # في حالة كان هناك عناصر داخل المكدس فا بيتم ازالة اخر نسخة من المكدس واسترجاعها كنص حالي
        print("\n Reverted to the last change.")                                          # تم التراجع بنجاح
    else:
        print("\n No changes to undo.")                                                   # لم يتم التراجع اذا المكدس فارغ
    return text

# --------------------------------
# عرض كل الإصدارات السابقة من النص
def show_history(history_list):
    if history_list:                                                                     #  التحقق إذا كانت هناك محفوظات سابقة
        print("\n Previous history:")
        for i, version in enumerate(history_list, 1):                                    # بدءا من واحد لعرض كل نسخة محفوظة مع رقمها enumerate نستخدم
            print(f"\n Text version {i}:")                                               # عرض رقم النخسة
            print(version)                                                               # عرض النسخة
    else:
        print("\n No history available.")                                                # في حال لم يكن هناك محفظات يتم ابلاغ المستخدم
# تستخدم للتكرار على عناصر القائمة enumerate

#-----------------------------------------

# Define the Trie (prefix tree) for autocomplete
class TrieNode:
    def __init__(self):
        self.children = {}                          # قاموس يخزن الأحرف التالية (أبناء العقدة)
        self.is_end_of_word = False                 # هل هذه نهاية كلمة؟

# تعريف شجرة البادئة الكاملة
class Trie:
    def __init__(self):
        self.root = TrieNode()                       # الجذر هو أول عقدة فارغة

    def insert(self, word):                          # إدخال كلمة إلى الشجرة
        node = self.root
        for char in word:
            if char not in node.children:
              node.children[char] = TrieNode()       # إذا الحرف غير موجود، نضيفه كعقدة جديدة
            node = node.children[char]               # ننتقل للعقدة التالية
        node.is_end_of_word = True                   # عند نهاية الكلمة نعلم أن هذه عقدة نهاية كلمة
    
    def starts_with(self, prefix):                   # البحث عن كلمات تبدأ ببادئة معينة
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []                            # إذا الحرف غير موجود، لا توجد كلمات تبدأ بهذا البادئة
            node = node.children[char]               # ننتقل للعقدة التالية
        return self._collect_words(node, prefix)     # نجمع كل الكلمات التي تبدأ بهذا البادئة

    def _collect_words(self, node, prefix):          # جمع الكلمات من عقدة معينة
        words = []
        if node.is_end_of_word:
            words.append(prefix)
        for char, child in node.children.items():
            words.extend(self._collect_words(child, prefix + char))
        return words

# اقتراح كلمات تبدأ بما أدخله المستخدم
def text_autocomplete(trie):
    user_input = input("\n Enter the word or its beginning: ").lower().strip()
    length = len(user_input)
    third = max(1, length // 3)  
    prefix = user_input[:third]

    suggestions = trie.starts_with(prefix)
    if suggestions:
        print(f"\n Suggestions for words starting with '{prefix}':")
        for w in suggestions:
            print(f"  - {w}")
    else:
        print("\n No words found with this prefix.")

# --------------------------------
# تحليل مشاعر الجملة (إيجابي أو سلبي)
def sentiment_analysis(positive_words, negative_words):                                       # تعريف دالة تأخذ مجموعتين: واحدة للكلمات الإيجابية، وأخرى للسلبية.
    sentence = input("\n Enter a sentence to analyze its sentiment: ").lower().strip()
    words = sentence.split()
    positive = 0                                                                             # عداد للكلمات الايجابية
    negative = 0                                                                             # عداد للكلمات السلبية

    for i in range(len(words)):                                                              #  يمر على كل كلمة في الجملة
        word = words[i] 
        if word == "not" and i + 1 < len(words):                                             # ينظر الى الكلمه التي تليها  "not اذا وجد الكلمة 
            next_word = words[i + 1]
            if next_word in positive_words:                                                  # اذا كانت الكلمة التالية ايجابية اذا نعتبر المعنى سلبيا
                negative += 1
                continue
            elif next_word in negative_words:                                                # اذا كانت الكلمة التالية سلبية اذا نعتبر المعنى ايجابي
                positive += 1
                continue
        if word in positive_words: 
            positive += 1   # زيادة العداد
        elif word in negative_words:
            negative += 1   # زيادة العداد

    if "!" in sentence:                                                                     # اذا الجملة فيها تعجب نحسب حسب الاحتمالات
        if positive > negative:                                                             # اذا الغالب ايجابي اذا نزبد بالايجابي
            positive += 1
        elif negative > positive:                                                           # اذا الغالب سلبي نزيد بالسلبي
            negative += 1

    if "?" in sentence:                                                                     # هنا علامة الاستفهام تدل على التوتر او القلق في الغالب 
        if negative >= positive:
            negative += 1

    print("\n Result:")
    if positive > negative:
        print(" Sentiment: Positive")
    else:
        print(" Sentiment: Negative")

# --------------------------------
# استخراج أهم الكلمات في النص
def Keyword_Extraction(text):
    stop_words = {                                                                              # قائمة التوقف يتم تجاهل ما بداخلها عند البحث عن اهم الكلمات
        "the", "is", "in", "and", "a", "an", "to", "of", "on", "for", "with", "that", "this",
        "it", "as", "was", "were", "be", "by", "are", "at", "from", "or", "but", "not"
    }

    words = text.lower().split()  # Normalize text
    filtered_words = [word for word in words if word not in stop_words]                         # قائمة جديدة تحتوي فقط على الكلمات المهمه

    freq = {}                                                                                   # ننشئ قاموس لتخزين عدد تكرارات كل كلمة بعد الفلترة.
    for word in filtered_words:
        freq[word] = freq.get(word, 0) + 1

    sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)                        # نرتب القاموس حسب التكرار من الأعلى إلى الأقل

    try:
        N = int(input("\n How many keywords would you like to display? "))                      # طلب عدد الكلمات المراد عرضها من المستخدم
        print(f"\n Top {N} keywords in the text:")
        for word, count in sorted_freq[:N]:                                                     # نطبع أكثر الكلمات ظهورًا بناءً على الرقم الذي حدده المستخدم
            print(f"   • {word}: {count} times")
    except ValueError:
        print(" You must enter a valid number.")                                                # إذا المستخدم كتب قيمة غير رقمية، نطبع له تنبيه إنه لازم يدخل رقم صحيح



# --------------------------------
# Start the program
text = get_user_input()

# Pass the text only, and the Trie is built inside menu
menu(text)
