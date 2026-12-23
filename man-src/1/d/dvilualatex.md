---

title: "dvilualatex(1)"
name: "dvilualatex"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvilualatex/"
description: "latex, pdflatex, xelatex, lualatex, dvilualatex, cslatex, pdfcslatex, platex, uplatex, lamed – structured text formatting and typesetting"
---

<p>latex, pdflatex, xelatex, lualatex, dvilualatex, cslatex, pdfcslatex, platex, uplatex, lamed – structured text formatting and typesetting</p> <h2>SYNOPSIS</h2>
<pre><code>latex [options] [&amp;format] [
    file [ more-input ] | [ \more-input ]</code></pre><h2>DESCRIPTION</h2>
<p>LaTeX is a TeX macro package (format), not a modification to the compiled TeX programs, so see <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of the command line invocation.</p>
<p>The LaTeX macros encourage writers to think about the content of their documents, rather than the form. The ideal, very difficult to realize, is to have no formatting commands (like ``switch to italic'' or ``skip 2 picas'') in the document, but to use generic markup instructions: ``emphasize'', ``start a section''. The LaTeX language is described in the books and documents mentioned below, among others.</p>
<p>The primary source of documentation for LaTeX is the LaTeX manual referenced below.</p>
<p><b>lualatex</b>, <b>pdflatex</b>, <b>pdfcslatex</b>, <b>xelatex</b> are LaTeX formats based on the respective engines. These all output PDF by default. The lualatex format is built with the luahbtex engine, the LuaTeX variant with HarfBuzz (https://en.wikipedia.org/wiki/HarfBuzz) supported for glyph shaping. <br/> <b>platex</b>, <b>uplatex</b> are Japanese LaTeX formats based on e-pTeX and e-upTeX (DVI output). <br/> <b>lamed</b> is the Aleph-based LaTeX format (DVI output). <br/> <b>dvilualatex</b> is LuaTeX-based and outputs DVI. <br/> <b>cslatex</b> is csTeX-based (primitives integrated into pdfTeX) and outputs DVI.</p>
<p>On some systems, the commands <b>latex209</b> and <b>slitex</b> may still be available for compatibility with older versions of LaTeX. These should not be used for new documents.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-amstex/">amstex</a></b>(1), <b><a href="/docs/linux/man/1-luatex/">luatex</a></b>(1), <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1), <b><a href="/docs/linux/man/1-ptex/">ptex</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), <b><a href="/docs/linux/man/1-xetex/">xetex</a></b>(1).</p>
<p>Leslie Lamport, <i>LaTeX:</i>A<i>Document</i>Preparation<i>System</i>. <br/> Frank Mittelbach with Ulrike Fischer, <i>The</i>LaTeX<i>Companion</i>, Addison-Wesley, 2024, ISBN 0-13-811578-8 (3rd edition). https://tug.org/l/tlc3</p>
<p>Package pages on CTAN: https://ctan.org/pkg/latex, https://ctan.org/pkg/latex-base <br/> LaTeX tutorial topic on CTAN: https://ctan.org/topic/tut-latex <br/> LaTeX reference topic on CTAN: https://ctan.org/topic/ref-latex</p>
<p>The LaTeX home page: https://latex-project.org <br/> Online interactive tutorial: https://learnlatex.org <br/> Getting started page: https://tug.org/begin</p>
<p>Please report bugs in LaTeX following the procedure at https://www.latex-project.org/bugs.</p>
<p>Public discussion list for all things TeX and LaTeX: https://lists.tug.org/texhax</p>
