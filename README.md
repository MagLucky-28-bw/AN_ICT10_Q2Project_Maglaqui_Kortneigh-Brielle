# ICT 10 - Student Showcase 2026

**Student:** Kortneigh-Brielle Maglaqui  
**Quarter:** Second Quarter  
**Suggested repository:** `AN_ICT10_Q2Project_Maglaqui_Kortneigh-Brielle`

This website combines four ICT activities using HTML, CSS, Python and PyScript.

## Pages

| Page | File | Python file | Activity |
| --- | --- | --- | --- |
| Home | `index.html` | `main.py` | Seatwork 1 - Club Member Checker |
| Element Checker | `element.html` | `element.py` | Skills Test - Non-metal elements |
| School Club Members | `clubs.html` | `clubs.py` | Drill 2 - Set operators |
| Meet the Creator | `creator.html` | `creator.py` | Personal information |

`style.css` is shared by all four webpages. Each Python file uses simple
variables, lists, dictionaries, tuples, sets or functions. No Python `if`
statements or `for` / `while` loops are used.

## Run the project

Extract the ZIP. Open a terminal inside the folder containing `index.html`
and run:

```sh
python -m http.server 8000
```

Open `http://localhost:8000` in a browser. The website needs internet access
to load PyScript 2025.2.2. Wait for the buttons to become enabled.
Opening files directly via `file://` may prevent Python from loading.

## Test examples

- Home: Joseph Reto should be found; John Smith should not be found.
- Element Checker: `O` should display Oxygen, 8 and 15.999. `he` should
  display Helium. `Na` should show Element not found because sodium is a metal.
- School Club Members: adding John Smith should give 15 unique members;
  adding the existing Dominic Toretto should give 14. Each submission combines
  the original four grade sets with the current name, as in Drill 2.
- Meet the Creator: confirm that the favorite color, fruits and travel
  destinations are correct. Add other interests, dreams or a favorite quote
  in `creator.py` only when the student supplies them.
- Open all four navigation links and check the layout on mobile.

## Publish using GitHub Pages

1. Sign in to the student's GitHub account.
2. Create a new repository named `AN_ICT10_Q2Project_Maglaqui_Kortneigh-Brielle`
   (confirm the required campus prefix with the teacher).
3. Upload the contents of this folder into the repository root. Make sure
   `index.html` is in the root, not inside an extra folder. Commit the files.
4. Open Settings > Pages. Under Build and deployment, choose Deploy from a
   branch. Select `main` and `/ (root)`, then save.
5. Once the deployment finishes, open the live link shown in Settings > Pages.
   Verify the activities work and submit the repository URL as instructed.

## Source notes

Seatwork 1 and Drill 2 retain the original club lists and set membership
logic. Their page layout and DOM output are updated to share the same design.
The personal details come from the earlier Things About Me activity; private
or unnecessary personal details are not included. The Element Checker is a
newly written non-metal dictionary lookup, not a recovered copy of the
student's original Skills Test. Confirm its required list and fields with
the original assignment before submitting.

- [Original Seatwork 1](https://github.com/MagLucky-28-bw/AN_ICT10_Q2Seatwork1_Maglaqui_Kortneigh-Brielle)
- [Original Drill 2](https://github.com/MagLucky-28-bw/AN_ICT10_Q2Drill2_Maglaqui_Kortneigh)
- [Original Things About Me](https://github.com/MagLucky-28-bw/AN_ICT10_Q1Seatwork1_Maglaqui_Kortneigh-Brielle)

The website has not yet been published to the student's GitHub account.
