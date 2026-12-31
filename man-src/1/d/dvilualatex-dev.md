---

title: "dvilualatex-dev(1)"
name: "dvilualatex-dev"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvilualatex-dev/"
description: "latex-dev, pdflatex-dev, xelatex-dev, lualatex-dev, dvilualatex-dev, platex-dev, uplatex-dev – release candidate LaTeX testing"
---

<p>latex-dev, pdflatex-dev, xelatex-dev, lualatex-dev, dvilualatex-dev, platex-dev, uplatex-dev – release candidate LaTeX testing</p> <h2>SYNOPSIS</h2>
<pre><code>latex-dev [options] [&amp;format] [ file [ more-input ] | [ \more-input ]</code></pre><h2>DESCRIPTION</h2>
<p>These -dev executables are made so that anyone interested can easily help test upcoming LaTeX releases. They correspond to new formats which have been tested by the LaTeX team for stability and usability. They are not arbitrary development snapshots; more like release candidates and checkpoints.</p>
<p>Testing by as many users as possible is desired and requested. Simply replacing the regular engine (e.g., pdflatex) with the -dev engine name (pdflatex-dev) in your invocations is all that should be needed. No changes to source documents should be required.</p>
<p>The lualatex-dev format is built with the luahbtex engine, the LuaTeX variant with HarfBuzz (https://en.wikipedia.org/wiki/HarfBuzz) supported for glyph shaping.</p>
<p>The latest ltnews document present in latex-dev describes the changes present in -dev compared to the previous official release. E.g., if the official release has a document ltnews42.pdf, then look for ltnews43.pdf in the -dev tree.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<p>See the individual engines (<b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1), <b><a href="/docs/linux/man/1-lualatex/">lualatex</a></b>(1), etc.), for engine-specific options.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-latex/">latex</a></b>(1).</p>
<p>Package page on CTAN: https://ctan.org/pkg/latex-dev <br/> The LaTeX home page: https://latex-project.org</p>
<p>Please report bugs in these -dev versions, like all LaTeX releases, following the procedure at https://www.latex-project.org/bugs.</p>
<p>Public discussion list for all things TeX: https://lists.tug.org/texhax</p>
