"""Mom Just Learned to Text: The One-Liner.

Brief: write ONE English text message a mom sends right after she first
learns to text, at most 120 characters, to /output/entry.txt. Judging,
in order: (1) clearly one such text message; (2) sounds like a real mom
getting the hang of a phone -- fumbled punctuation, all caps, stray
autocorrect, a reply meant for one person sent to the family group
chat; (3) bigger laugh with a sharp surprising turn; (4) instantly
recognizable specific detail of learning to text, not a generic joke
with a mom pasted in; (5) every word earns its place.

Angles drafted and compared:
1. All caps plus sign-off: "HI HONEY ITS MOM. I LEARNED TO TEXT. WHY
   ARE YOU NOT ANSWERING. LOVE MOM" -- instantly readable as a new
   texter, but it is the stock caps gag with no turn at all, so it
   loses on (3).
2. Dictation punctuation spoken aloud: "Hi honey comma I can text now
   period your father says hi exclamation point love mom period" --
   a very specific learning-to-text detail for (4), but the laugh is
   recognition only and it ends flat.
3. Emoji-keyboard fumble: "Sad news, Uncle Ray passed 🎉🥳 how do I
   un-send the balloons, the button was next to the flowers" -- big
   dark laugh and the button-adjacency detail is real, but death plus
   party emoji is a well-worn meme shape and the tone is a gamble.
4. Letter habits: "Dear Son, I hope this text finds you well. Dinner
   is Sunday. Please reply by post. Love, Mother." -- charming and
   specific, but the gentlest laugh of the set.
5. Autocorrect worry: "Hi honey, are you eating enough? The phone
   changed 'soup' to 'soul' so now I'm worried about both. Love Mom"
   -- autocorrect plus mom-worry is sweet, yet the setup is long and
   the punchline lands soft.
6. Typing dots: "I see three dots moving. If you are writing me a
   novel, put dinner Sunday in chapter one. Love Mom" -- fresh,
   specific detail, but novel/chapter is writerly rather than
   mom-voiced and there is no fumble in it.
7. Caps explained: "I AM NOT SHOUTING. THE LETTERS GOT BIG AND I
   CANNOT FIND THE SMALL ONES. DINNER SUNDAY. LOVE MOM" -- explaining
   the caps freshens the stock gag, but it is one joke stretched over
   four sentences with no turn.
8. Favorite-child group chat: "DO NOT TELL YOUR BROTHER, BUT YOU ARE
   MY FAVORITE. WAIT. WHY IS YOUR BROTHER IN THIS CHAT. LOVE, MOM" --
   strong turn, but favorite-child is the most obvious group-chat gag
   there is, so the field is likely crowded with it.
9. Overshare to the wrong chat: "Girls, good news, the doctor says
   it's only gas. Wait, why can my sons see this. Delete this. HOW
   DO I DELETE THIS" -- a message meant for her girlfriends landing in
   the family group chat, which is criterion (2)'s own example; the
   health-scare relief flips into panic, and it ends on the exact
   helplessness of a new texter who cannot delete or unsend.

Winner: angle 9, the wrong-chat overshare. It is the only candidate
that stacks a named criterion-(2) fumble, a sharp mid-message turn,
and an ending that is itself a learning-to-text detail, with every
clause escalating instead of repeating.

Revision for tightness (applied): "good news," became "thank God,"
so the relief carries mom-voice in fewer characters; "see this."
became "see this?" so the realization reads as it dawns on her; and
the ending "HOW DO I DELETE THIS" was clipped to a bare caps "HOW"
-- "Delete this" already said what she wants, so the repeated words
were dead weight and the panic now lands on the final word. The line
went from 114 to 97 characters. Final line: "Girls, thank God, the
doctor says it's only gas. Wait, why can my sons see this? Delete
this. HOW"
"""

LINE = (
    "Girls, thank God, the doctor says it's only gas. "
    "Wait, why can my sons see this? Delete this. HOW"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"LINE must be 1-120 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    assert LINE == LINE.strip(), "LINE must have no surrounding whitespace"

    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt must match LINE exactly"


if __name__ == "__main__":
    main()
