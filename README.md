# Study book, Spring 2027

An interactive book for five UGA courses: STAT 4220, MATH 3300, CSCI 2610, STAT 4365, CSCI 3360.

**Read it here: https://danghoang2605-ds-ai.github.io/study-book/**

- One idea per lesson, with a figure you can move, a goal to reach, and a quick check. Every option says why it is right or wrong.
- **Review** brings each question back after 1, 3, 7, 21 and 60 days. A miss comes back the next day.
- **Endless practice** makes problems with new numbers and a worked solution.
- **Mixed test** draws from the chapters you choose and marks everything when you hand in.
- **Cheat sheet** (formulas and code, printable), **Words**, and search with `/`.
- Steps and choices are numbered or named buttons, so two of them are easy to compare. Every figure can fill the screen.
- A star and a note for every lesson, collected on **My notes**.
- The contents on the left can be closed (button or `[`). `n` and `p` go to the next and previous lesson.
- When a newer version is online, a button appears at the bottom to load it. Progress stays.
- Lessons shared by several courses are finished once and count everywhere.
- **VI** shows a Vietnamese line under every text. The moon button switches light and dark.

`index.html` is one file and also works offline. Progress is saved in your browser (localStorage) and is not sent anywhere. On another device, use "Save to a file" and "Load a file" on the first page.

The book follows the topics in the UGA Bulletin and the course notes. It does not replace the syllabus on eLC.

## Change something

```
npm install                                   # once: KaTeX and the fonts
pip install numpy scipy playwright            # once
python3 build.py                              # builds index.html and checks every answer
python3 test.py d && python3 test.py m vi     # every goal, question and problem in Chrome
python3 test_tools.py                         # review, practice, test, search, saved progress
python3 test_bugs.py                          # bugs that were fixed and must not come back
```

| Folder | What is in it |
|---|---|
| `content/*.txt` | lessons and problems, one block per lesson (`## id | title | Vietnamese title`) |
| `content/courses.js` | which lesson sits in which chapter |
| `quiz/*.txt` | quick-check questions (`# lesson id`, `? question`, `+ right :: reason`, `- wrong :: reason`) |
| `content/words.list`, `formulas.list`, `videos.list` | glossary, cheat sheet, links, one line each |
| `content/refs.list` | the section of the course book that belongs to a lesson |
| `src/drills.js` | the generators behind Endless practice |
| `src/scenes*.js` | the figures |

A lesson looks like this:

```
## id | English title | Vietnamese title
An English paragraph with $math$.
~ The Vietnamese line.
>trap A common mistake.
| Table | head |
| one | row |
~| Bảng | tiêu đề |
~| một | dòng |
@fig scene {v:{...}}
>g A goal for the figure.
>w Why it works.
?? A problem.
= label | answer | python expression that must give the same answer
! The solution.
```

In all text files ` ~ ` separates English from Vietnamese. A line starting with `=!` in a quiz file, and the third part of an answer line in a lesson, is Python that must agree with the answer, or the build reports it. Add new quick-check questions at the end of a lesson's list: saved reviews refer to their position.
