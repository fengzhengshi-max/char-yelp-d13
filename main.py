"""Your Game Character's One-Line Yelp Review of How You Play

make.fun bounty: u-azazex-your-game-character-s-one-line-yelp-review-d1c01153
One line, at most 199 characters, English, Yelp-style, from the character
rating the player. Judged pairwise on wit, character voice, specificity,
and whether the joke lands.

Candidates drafted (all one line, all star-rated):
1. ★☆☆☆☆ Left me AFK in a swamp for 3 days, came back, walked me into
   lava, rage-quit. Would not be played again.
   - Three habits in one breath; funny but scattershot, no single image.
2. ★★☆☆☆ Hoards 400 health potions, dies with all of them. Sir, this is
   a boss fight, not a museum.
   - Clean museum joke; "400" is generic, voice a bit polite for a corpse.
3. ★☆☆☆☆ Skipped every cutscene, then asked me who the villain was. I
   was bleeding in the cutscene.
   - Strong specificity; the bleeding detail is the character's voice.
4. ★★☆☆☆ Respawned into the same spike pit 12 times and blamed my
   hitbox. The pit has a sign. I have scars.
   - "I have scars" lands; setup is a touch long before the punch.
5. ★☆☆☆☆ Never heals, hoards 99 elixirs, dies calling it 'a build.'
   Sir, my build is a corpse carrying a pharmacy.
   - Two habits fuse into one image: corpse + pharmacy. "Build" is real
     player slang turned against the player. Sharpest so far.
6. ★★★☆☆ Great aim, terrible landlord: parks me facing a wall for hours
   while he eats. I know that wall intimately now.
   - AFK wall gag is vivid but three stars undercuts the Yelp rage.
7. ★☆☆☆☆ Walked me off the same cliff, reloaded, did it slower for the
   clip. I am not content. I am concussed.
   - "Not content / concussed" wordplay is neat; clip motive feels dated.
8. ★★☆☆☆ Rage-quits mid-boss, returns next week apologizing to the menu
   screen. I waited in the arena. Alone.
   - Pathos over punch; weakest joke landing of the set.

Pick: candidate 5. It names concrete habits (never healing, hoarding
loot), keeps the one-star Yelp energy, and the final image does the joke
in five words. Revisions below sharpen the wording further.
"""

import os

LINE = (
    '★☆☆☆☆ Never heals, hoards 99 elixirs "for later," calls dying '
    '"the build." Later was my funeral — a corpse with a pharmacy in '
    "my pockets."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
