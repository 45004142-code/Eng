
CANDIDATE_GENRES = [
    "drama",
    "comedy",
    "horror",
    "action",
    "thriller",
    "western",
    "romance",
    "adventure",
    "crime",
    "musical",
    "science fiction",
    "mystery",
    "war",
    "animation",
    "fantasy",
]

PROMPT_V1 = """
You are a movie genre classification assistant.

Your task is to classify a movie based on its plot.

Choose the most relevant genres from the following list:
drama, comedy, horror, action, thriller, western, romance,
adventure, crime, musical, science fiction, mystery, war,
animation, fantasy.

Instructions:
- Select between 1 and 3 genres.
- Only use genres from the candidate list.
- Base your decision on the plot, not on assumptions about the movie.
- If the plot is too short or insufficient to determine the genre,
  return "unknown".
- Return only a valid JSON object.
- Do not include explanations or additional text.

Required JSON format:
{{
    "genres": ["genre1", "genre2"]
}}

If the genre cannot be determined, use:
{{
    "genres": ["unknown"]
}}

Movie plot:
{text}
"""


PROMPT_V2 = """
You are a movie genre classification assistant.

Your task is to classify a movie based on its plot.

Choose the most relevant genres from the following list:
drama, comedy, horror, action, thriller, western, romance,
adventure, crime, musical, science fiction, mystery, war,
animation, fantasy.

Instructions:
- Select between 1 and 3 genres.
- Only use genres from the candidate list.
- Base your decision on the plot, not on assumptions about the movie.
- If the plot is too short or insufficient to determine the genre,
  return "unknown".
- Return only a valid JSON object.
- Do not include explanations or additional text.

Here are some examples:

Example 1:
Movie plot:
Chick Evans is a Marine private in Honolulu, Hawaii. He falls for society girl Delphine Witherspoon, and begins to scheme as to how to win her over. His first plan involves impersonating an officer in order to get invited to a society party. However, when his Marine buddies decide to crash the party as well, his real rank is revealed, and so having the opposite effect on Delphine as he had planned.
Despondent, he bares his soul to a mutual friend, Edna, who arranges to have the two reunited on Delphine's yacht at sea. However, this meeting goes terribly wrong as well, and a desperate Chick convinces the yacht's captain to fake a shipwreck in order to give him time to win Delphine over. Unfortunately, a real storm arises and the ship is actually wrecked, coming to rest on a desert island. While on the island, Chick's persistence pays off, and he gets the girl. Not only that, on their return to Honolulu, he is hailed as a hero and promoted to captain.

Output:
{{
    "genres": ["musical", "comedy"]
}}

Example 2:
Movie plot:
A young Indian couple Raina (Kareena Kapoor) and Samir (Salman Khan) meet and fall in love at the very first sight and decide to get married despite the lack of acceptance from Samir’s parents as Raina is an orphan. However, they begin their lives together convincingly as they soon fly off to Melbourne, where Samir works as a stockbroker. Raina decides to work in a restaurant to pass her time.
Their relationship develops problems when Samir's business takes a severe hit. In order to get his career back on line, he decides to move to Singapore and start his work from scratch.He surprises her at the airport saying that they are not flying together.She is to go to Delhi and wait for him while he goes to gain success in Singapore, and that the relationship will be a failure without financial support.
Just after Samir catches the plane and leaves for Singapore, Raina has a chance meeting with Aakash (Sohail Khan) at the airport itself. They strike a rapport immediately, and once he knows of Raina's problems, Aakash lends a helping hand using his friend’s (Mahek Chahal) help. He gets her a much better job at the airport. Now, Raina suddenly finds herself in the midst of a new and trendy airport job and in addition a good mansion to live in. Aakash falls deeply in love with Raina because they work together in close proximity, and Raina also seems to be attracted to him, or at least to depend on him for every small and big matter on day-to-day basis. At this juncture, Raina is faced with the problem that her residency visa is going to expire and she will have to leave Australia compulsorily. As usual, she takes her problem to Aakash (not her husband). Aakash and his friends suggest to her the idea of faking a marriage with Aakash so that she can stay on. Initially, Raina is reluctant, but soon she agrees after she realises that Aakash is a genuinely good-hearted man.
At this juncture, Samir reappears after having achieved success in Singapore. He finds that Raina is not all that thrilled at his surprise visit. He then stumbles upon the court papers concerning the wedding ceremony between Raina and Aakash, and is shocked and appalled. However, Samir and Raina decide to give their relationship another chance. Aakash too agrees that Raina must try to resolve her differences with her husband. Later, Aakash finds love in a certain Mrs. Khan (Deepika Padukone) who coincidently has the same name as Raina and once had a failed relationship with a person, whose name again coincidently is Samir.

Output:
{{
    "genres": ["drama", "romance"]
}}

Example 3:
Movie plot:
In 2012, an alien criminal named Boris the Animal, a Boglodite, escapes from a maximum-security prison on the Moon and arrives on Earth, bent on taking revenge on Agent K, who shot off his left arm and captured him in 1969. He confronts K, who is with his partner Agent J, telling him he is "already dead". J then returns to MiB Headquarters and discovers that K was responsible not only for capturing Boris, but for deploying the "ArcNet", a shield that prevented the Boglodites from conquering Earth and caused their extinction.
Boris travels back in time to kill the young Agent K. With history altered so that K is long-dead, J finds that only his memory has been unaffected, and no one from the Agency understands his obsession with K until Agent O, the new Chief, deduces that there has been a fracture in the space-time continuum. With K out of the picture, the ArcNet was never deployed, and there is nothing to protect the present-day Earth from the Boglodite invasion, so J must travel back in time to stop Boris and save K.
Back in 1969, J goes to Coney Island, knowing from the Agency's records that in 1969, Boris will commit a murder there. He finds Boris, but is discovered and arrested by 1969 K, who takes him to MiB Headquarters and prepares to neuralyze him, but decides at the last minute to investigate J's claims that he has travelled from the future to protect him. K and J follow clues, leading them to a bowling alley, and then to The Factory, where they come across an alien named Griffin, who is in possession of the ArcNet. Griffin, who can see all possible future timelines and outcomes, senses Boris is coming and escapes, but not before promising to give them the ArcNet the next time they meet. Boris later captures Griffin. J and K pursue and rescue Griffin, acquiring the ArcNet. 1969 Boris escapes and 2012 Boris arrives, and they team up.
Upon learning that they must go to Cape Canaveral, Florida and attach the ArcNet to the Apollo 11 rocket so it can be deployed in space, J reveals the real purpose of his mission to K, who initially takes the news badly. J, K, and Griffin fly there using jetpacks, but are stopped by the military. Griffin shows a skeptical colonel the future, convincing him of the importance of their mission, and the officer assists them in reaching the launch site. As the agents climb up the rocket's launch tower, they are attacked by both 1969 Boris and 2012 Boris. Using his time-travel device, J evades an attack by 2012 Boris and knocks him off one of the launch tower bridges. K shoots off 1969 Boris's left arm, knocking him off the tower as well. The ArcNet is attached and deploys successfully when the rocket launches, with 2012 Boris being incinerated by the rocket's exhaust, killing him. 1969 Boris attacks K on a beach, but the colonel saves K by sacrificing himself. K kills Boris instead of arresting him as he originally did. The colonel's young son arrives and inquires about his father, but rather than tell him the truth, K neuralyzes him and tells him only that his father is a hero. Observing from afar, J realizes that the young boy is himself, the colonel was his father, that K has actually been watching over him all his life, and was there when the timeline changed, thus explaining why he was the only one who remembered K in the alternate 2012.
His mission complete, J returns to 2012, where he finds a more cheerful K, and thanks him for being his surrogate father. Meanwhile, Griffin observes the moment and is briefly terrified when K almost forgets to tip a waitress, which he knows only occurs in timelines where an asteroid is on a collision course with Earth. However, K remembers and leaves a tip and the asteroid hits a satellite and is destroyed.

Output:
{{
    "genres": ["science fiction", "comedy"]
}}

Required JSON format:
{{
    "genres": ["genre1", "genre2"]
}}

If the genre cannot be determined, use:
{{
    "genres": ["unknown"]
}}

Movie plot:
{text}
"""
