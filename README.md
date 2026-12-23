# Study book, Spring 2027

A self-study website for five UGA courses. Choose a course, then read it like a book.

| Course | Name |
|---|---|
| STAT 4220 | Applied Experimental Designs |
| MATH 3300 | Applied Linear Algebra |
| CSCI 2610 | Discrete Mathematics for Computer Science |
| STAT 4365 | Modern Statistical Programming |
| CSCI 3360 | Data Science I |

## Open it

Open `index.html` in any browser. It is one file and works without internet.

- **VI** (top right) adds a Vietnamese line under every text. It is off at the start.
- The **sun or moon** switches between light and dark mode.
- **Progress** is saved in the browser. On the first page you can save it to a file and load it on another computer.
- Sections that several courses share count in all of them.

## Put it online with GitHub Pages

Settings, Pages, Source "Deploy from a branch", branch `main`, folder `/ (root)`.

## Change the content

The text is in `content/`. Each section looks like this:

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

`content/courses.js` lists the chapters of each course.

Build again:

```
npm install
pip install numpy scipy
python3 build.py
```

The build recomputes every answer, checks every formula (also the line under each figure, for many slider positions), and checks that every goal can be reached and is not already reached at the start.

Browser tests (need Playwright and Chrome): `python3 test.py d vi` for a computer screen, `python3 test.py m` for a phone.
