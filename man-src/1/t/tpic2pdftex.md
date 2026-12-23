---

title: "tpic2pdftex(1)"
name: "tpic2pdftex"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpic2pdftex/"
description: "tpic2pdftex – convert tpic \\specials for use by pdftex"
---

<p>tpic2pdftex – convert tpic \specials for use by pdftex</p>
 <h2>SYNOPSIS</h2>
<p>pic -t somefile.pic | tpic2pdftex &gt; somefile.tex</p><p>Process somefile.tex by pdftex/pdflatex.</p><h2>DESCRIPTION</h2>
<p>Experimental <b>awk</b> script for conversion of <b>tpic</b> \specials as produced by <b>(groff-)pic</b> into <b>pdfTeX</b> \pdfliteral sections for further processing by <b>pdftex.</b></p>
 <h2>NOTES</h2>
<p>Current version: 1.97.</p>
<p><b>tpic</b> \special description see e. g.: Goossens, Rahtz, Mittelbach: The LaTeX Graphics Companion, Addison-Wesley, 1997, pp. 464.</p>
 <h2>BUGS</h2>
<p>Spline curve shapes not fully authentic (unknown algorithm). Bounding box does not care for line thickness (groff pic feature). Splines might be outside bounding box. Fill color does not work correctly for arrowheads (pic limitation).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pic/">pic</a></b>(1), <b>grap</b>(1), <b><a href="/docs/linux/man/1-groff/">groff</a></b>(1), <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1), <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1).</p>
