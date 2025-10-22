print('hui hui')
# sentiment analysis 

from textblob import TextBlob
'''from newspaper import Article
import nltk
nltk.download('punkt')

url='https://en.wikipedia.org/wiki/Jack_the_Ripper'

article=Article(url)

article.download()# to downlload
article.parse()# to convert it into readable condition
#article.nlp()

text=article.text# extracts the text from the article'''

with open('mytext.txt','r') as f :
  text= f.read()


blob=TextBlob(text)# now we wrap the text around textblob object now it contains capabilities like sentiment analysis,Part-of-speech tagging
#Noun phrase extraction
#Translation, etc.

print(blob.sentiment)# .sentiment tells us sentiment score