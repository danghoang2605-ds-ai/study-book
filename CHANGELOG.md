# Changes

## 27 December 2026

- Two open tabs no longer overwrite each other's progress, stars and notes. Each tab takes over what the other one saved.
- Review: when more than 20 questions are due, the page says how many are left and lets you go on.
- Whole-number answers have to be exact. Before, 968 was accepted for 969.
- Answers may be typed as `1 1/2`, `2.5e-04` or `x = 3`.
- Endless practice doesn't give you the same problem again right away.
- My notes: typing a note no longer causes an error when the lesson isn't loaded.
- The VI button works again after the glossary was open on another page.
- Back closes a large figure or the glossary. Before, the page could stay locked.
- A page that stays open overnight shows the questions of the new day.
- Printing a course: all figures are drawn, always in light colors, and nothing covers the text.
- Load a file: it says whether the file was loaded, and refuses files that aren't progress files.
- If the browser can't save, the first page says so.
- The first page still opens when a saved lesson is no longer in the course, and in browsers without popovers.
- One Python example showed 7.7 where Python prints 7.700000000000001. The example has new numbers.

Each point has a check in `test_bugs.py`.
