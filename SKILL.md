---
name: horror-story-script-skill
description: Horror Story Script Skill. Takes the horror stories the user gives (1, 2, 3 or more) and rewrites each one into a ready-to-record narration script in the calm first-person style measured in Mr. Nightmare's videos - same kind of wording, tone, rise and fall, and slow build. Makes exactly as many stories as were given, asks only how many minutes the whole video should be, then divides the time itself, making some stories longer and some shorter. Adds the spoken closing that invites viewers to send their own stories, and the video description. Use whenever the user pastes or attaches a horror or scary story and wants a script, or says "horror story script skill", "is story ki script banao", "ye 2 story hain", "Mr Nightmare style mein likho", "in stories ko 15 minute ki banao", "is kahani ko script bana do", "یہ کہانی اسکرپٹ بناؤ", "इस स्टोरी की स्क्रिप्ट बनाओ", even without naming the skill. If the user has no story and wants new ones written, use horror-script-writer-mujahid-bhai.
---

# Horror Story Script Skill

The user gives finished or rough stories. Turn them into one narration script in the channel's style. Reply to the user in Urdu script; write the script in English unless they ask for another language.

## Step 1: Count the stories, ask one question

Count the stories given. **1 given = 1 written, 2 = 2, 3 = 3.** Never add, drop or merge one. If it is unclear where one ends, decide from the narrator and place, and say how many you counted.

If the user has given no story, ask for it. If they have, ask only this, in Urdu, with AskUserQuestion: how many minutes should the whole video be? (10 / 15 / 20 / 25). Skip even this if they already said it. Ask nothing else; settle the rest yourself and mention it at delivery.

## Step 2: Divide the time

Total words = minutes x 190 (about his pace; use the user's own voice speed if known). Keep about 60 words of that for the closing.

Give each story a share by what it holds, not equally:

- **More time:** several returns of the threat, a long face to face scene, a strong discovery.
- **Less time:** one scare, one place, a quick ending.

Normally a story gets between 0.6 and 1.6 times an equal share. For 15 minutes that gives about 8 + 7 or 9 + 6 for two stories, and about 4 + 5 + 6 for three. In his recent videos a story runs about 8-9 minutes, so with two stories 15-20 minutes is natural.

Order: a strong story first, because it decides who stays; the strongest last. Change the user's order if that helps, and tell them.

## Step 3: Read the style

Read `references/story-style.md` (beats, openings, closings, wording) and `references/voice-and-rhythm.md` (tone, rise and fall, sentence work) before writing. The style lives in these two files, not in memory of the channel.

## Step 4: Rewrite each story

First list for yourself the story's facts: who, where, when, each event in order, the ending. Then write from that list, not sentence by sentence from the original. That is what makes it our script and not a copy, and it lets the build be better than the source.

**Making it longer.** Slow down what is already there: the layout of the place, what the narrator heard and guessed, why they did not leave, the seconds before a door opens. If the user says the story is fiction, new scenes are fine. If it is told as something that happened, do not invent events, injuries, crimes or people, because then "true" stops being true. When an honest version still falls short, write it at its best length and list two or three details the user could ask the writer for.

**Making it shorter.** Cut background, repeated scares and side characters. Keep the first odd thing, the closest moment and the ending.

**Different voices.** Set each narrator's age, work and way of talking, and let sentence length differ between them. Real submissions never sound like one person.

**Own words.** Use the method, never sentences, names or plots from Mr. Nightmare's videos. If a pasted story looks like it is from his or another channel's video, say so and ask for a different one.

## Step 5: Spoken closing

After the last story leave a pause, then two or three calm sentences in the narrator's voice: if something like this has happened to you, and you want us to tell it, send us your true story; the email is in the description. Word it freshly each time. The user wants this spoken in every video. Do not read the email address aloud, do not promise that every story will be used, and keep it under about 60 words, since a long goodbye makes people leave early.

It comes only at the very end. Between stories there is only a title card.

## Step 6: Save and check

Save the user's stories as `source.md` and the script as `script.md`:

```
# Video title
## Story 1
narration...
## Story 2
narration...
## Closing
narration...
```

Run: `python "<this skill's folder>/scripts/check_script.py" script.md --minutes 15 --stories 2 --source source.md`

It checks count, length, time per story, rhythm, fear words, and phrases copied from the source. Treat rhythm numbers as guides: fix what is really weak, leave a good sentence alone. Fix copied phrases always, except short quotes that must stay exact, such as a note or message in the story. Then read it as a listener and cut whatever drags.

## Step 7: Deliver

Give the script file. In Urdu, briefly: total time, minutes for each story and why it got that share, any change of order, any missing details. Then the video description and pinned comment from `references/story-requests.md`.

If the stories came from horror-story-website, there is a `credits.txt` beside `source.md`: put it whole into the description, and keep "TRUE" out of the title, because those stories are fiction. Do not mark the source comments in `source.md` as story text.

If the user has not said where a story is from, add one line: get the writer's permission before publishing, and use "TRUE" in the title only for a real account. Put it once, without blocking the work.
