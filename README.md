# baptisteohanes.github.io

Source for <https://baptisteohanes.github.io>, served by GitHub Pages from the `main` branch root.

| Path               | Page                                                                                                                                     |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| `/`                | Landing page                                                                                                                             |
| `/knowbeforeyougo` | Know before you go briefing, published from [multi-agent-trade-finance-examination](https://github.com/baptisteohanes/multi-agent-trade-finance-examination/tree/main/KnowBeforeYouGo) |

The `.nojekyll` file tells GitHub Pages to serve the files as they are, without a Jekyll build.

The published briefing keeps only parts 01 to 03. Parts 04 (The design) and 05 (Before you go, including the glossary) are removed from the site copy.

To update the briefing, copy `KnowBeforeYouGo/know-before-you-go.html` from the source repository to `knowbeforeyougo/index.html` and copy its `assets/` folder. Then make these edits:

* Rewrite the two relative Markdown links so they point to GitHub.
* Remove parts 04 and 05, their links in the top navigation, their labels in the part dividers, and the glossary filter script.
