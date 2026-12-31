---
title: "texlogfilter(1)"
name: "texlogfilter"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texlogfilter/"
description: "texlogfilter"
---

<h2>texlogfilter</h2> <h3>NAME</h3>
<p>texlogfilter - filter latex engines output or log file</p> <h3>SYNOPSIS</h3>
<pre>    texlogfilter [options] file.log
</pre> <h3>DESCRIPTION</h3>
<p>Filter latex engines output or log file. For latex, pdflatex, lualatex or xelatex output or log file.</p>
<p>Without input file, standard input is used. Use on latex engine output with:</p>

<pre>    latex file.tex &lt; /dev/null | texlogfilter
</pre> <h3>OPTIONS</h3>
<pre>    --help                 : print this help and exit
    --version              : print version and exit
    --box                  : show box warnings
    --no-box               : mask box warnings
    --ref                  : show reference/citation warnings
    --no-ref               : mask reference/citation warnings
    --info                 : show latex info messages
    --no-info              : mask latex info messages
    --filename             : print current file name
    --no-filename          : do not print current file name
    --files-ext=string     : regex pattern used to match files extension (default: tex|sty|cls|bib)
    --skips                : indicate skipped lines
    --no-skips             : mask skipped lines
    --skip-marker=string   : marker used to indicate skipped lines (defaut: ...)
    --add-filter=string    : add user filter pattern (as perl regular expression)
    --full-log             : show full log (don't filter - only colorize latex engine output)
    --errors-color=string
    --warnings-color=string
    --infos-color=string
    --skips-color=string
    --user-color=string    : colors used for errors, warnings, informations and skipped lines
</pre> <h3>ALTERNATIVES</h3>
<ul> <li><b>texlog-extract</b> : &lt;https://www.ctan.org/pkg/texlog-extract&gt;</li> <li><b>texloganalyser</b> : &lt;https://www.ctan.org/pkg/texloganalyser&gt;</li> <li><b>texlogsieve</b> : &lt;https://ctan.org/pkg/texlogsieve&gt;</li>
</ul> <h3>AUTHOR</h3>
<p>Written by Julien Labb�©.</p>
<p>Inspired from a script given by Martin Scharrer on Stack Exchange network (see &lt;https://tex.stackexchange.com/a/10564&gt;).</p> <h3>LICENCE</h3>
<p>This work may be distributed and/or modified under the conditions of the LaTeX Project Public License, either version 1.3 of this license or (at your option) any later version. The latest version of this license is in &lt;http://www.latex-project.org/lppl.txt&gt; and version 1.3 or later is part of all distributions of LaTeX version 2005/12/01 or later.</p> <h3>VERSION</h3>
<p>1.3.1</p> <h3>HISTORY</h3>
<ul> <li>2024, June, versions 1.4: add warning patterns.</li> <li>2024, February, versions 1.3 and 1.3.1: better detect the current file name.</li> <li>2024, February, version 1.2: fix duplicate or missing lines; handle package and class names with hyphen; add info and warning patterns for fonts.</li> <li>2022, March, version 1.1: add --info and --no-info options.</li> <li>2021, November, version 1.0: initial version.</li>
</ul> <h3>DOCUMENTATION</h3>
<p>The documentation is integrated, writtent in Plain Old Documentation (POD) format. Exported versions are available, in the following files:</p>
<ul> <li><i>README</i>: created with perldoc.</li> <li><i>texlogfilter.html</i>: created with pod2html.</li>
</ul>
