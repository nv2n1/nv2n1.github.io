---

title: "weave(1)"
name: "weave"
section: "1"
letter: "w"
url: "/docs/linux/man/1-weave/"
description: "weave – translate a literate programming WEB to TeX"
---

<p>weave – translate a literate programming WEB to TeX</p> <h2>SYNOPSIS</h2>
<pre><code>weave [-p] [-x] webfile[.web]
    [{changefile[.ch]|-} [outfile[.tex]]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>weave</b> program creates a TeX file for viewing a literate program written in WEB. It takes appropriate care of typographic details like page layout and the use of indentation, italics, boldface, etc., and it supplies extensive cross-index information that it gathers automatically.</p>
<p>The output TeX file name is formed by adding <b>.tex</b> to the root of the WEB file name or from the third argument. In this case you can specify '-' as an empty change file. These non-option command line arguments are handled in the same way as <b><a href="/docs/linux/man/1-tangle/">tangle</a></b>(1).</p>
<p>There are several macros that probably should be redefined by the programmer at the beginning of the WEB file. It is a good idea to set <i>\title</i> to the name of the program. To output only those modules which are changed, one can say <i>\let\maybe=\iffalse</i>, usually as the first change in the change file.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<dl> 
<dt><b>-p</b></dt> 
<dd>says to <i>\input pwebmac.tex</i>, a variant on the default <i>webmac.tex</i> which is more suited for PDF output.</dd> 
<dt><b>-x</b></dt> 
<dd>says to omit the index, module name list, and table of contents pages. (A <i>CONTENTS.tex</i> file will still be written when the TeX file is processed, however, unless some macros in <i>webmac.tex</i> are redefined.)</dd>
</dl>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>ENVIRONMENT</h2>
<p>The programs look for the input files using the environment variable WEBINPUTS. If it is not set, it uses the system default. See the Kpathsea manual at https://tug.org/kpathsea for the details of the searching.</p> <h2>BUGS</h2>
<p>The table of contents appears at the end of the output.</p> <h2>FILES</h2>
<dl> 
<dt><i>$TEXMFMAIN/tex/plain/knuth-lib/webmac.tex</i></dt> 
<dd>TeX macros used by <b>weave</b> output.</dd> 
<dt><i>$TEXMFMAIN/tex/plain/pwebmac/pwebmac.tex</i></dt> 
<dd>Alternative TeX macros used for PDF output.</dd> 
<dt><i>CONTENTS.tex</i></dt> 
<dd>Temporary file created by <b>weave</b> for the table of contents.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tangle/">tangle</a></b>(1) for references, authors, and other information.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
