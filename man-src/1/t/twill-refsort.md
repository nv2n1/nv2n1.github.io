---
title: "twill-refsort(1)"
name: "twill-refsort"
section: "1"
letter: "t"
url: "/docs/linux/man/1-twill-refsort/"
description: "twill, twill-refsort – translate a literate programming WEB to TeX with mini-indexes"
---

<p>twill, twill-refsort – translate a literate programming WEB to TeX with mini-indexes</p> <h2>SYNOPSIS</h2>
<p>twill [-x] webfile[.web] [{changefile[.ch]|-} [outfile[.tex]]]</p><p>twill-refsort &lt; reffile.ref &gt; sreffile.sref</p><h2>DESCRIPTION</h2>
<p>The <b>twill</b> program is used to create a TeX file for viewing a literate program written in WEB. The output TeX file name is formed by adding <i>.tex</i> to the root of the WEB file name.</p>
<p><b>twill</b> is like <b><a href="/docs/linux/man/1-weave/">weave</a></b>(1), but also supplies cross-reference information in the form of `mini-indexes' for each spread of pages, for identifiers used on that spread, and a `master index' at the end that it gathers automatically.</p>
<p>You need to run <b>twill</b> twice, once to prime the pump and once to get decent answers. Moreover, you must run the output twice through TeX.</p>
<p>For a program <i>foo.web</i>, after a first <i>tex foo</i> you will have output that looks like final pages except that the entries of mini-indexes will not be alphabetized. The first run produces an auxiliary file named <i>foo.ref</i>. <br/> Run <i>twill-refsort &lt;foo.ref &gt;foo.sref</i> and then another <i>tex foo</i> will produce alphabetized output.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing, and <b><a href="/docs/linux/man/1-weave/">weave</a></b>(1) for options accepted.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable WEBINPUTS is used to search for the input files, If it is not set, it uses the system default. See the Kpathsea manual at https://tug.org/kpathsea for the details of the searching.</p> <h2>BUGS</h2>
<p>The table of contents file, <i>CONTENTS.tex</i>, is generated but ignored (unless macros in <i>twimac-web.tex</i> are redefined).</p> <h2>FILES</h2>
<dl> 
<dt><i>$TEXMFMAIN/tex/plain/cweb/cwebbin/twimac-web.tex</i></dt> 
<dd>TeX macros used by <b>twill</b> output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tangle/">tangle</a></b>(1) for references, authors, and other information about WEB in general.</p>
<p>Donald E. Knuth, Mini-indexes for literate programs, Software-Concepts and Tools, 15(1):2-11, 1994. <br/> https://arxiv.org/abs/cs/9401102</p>
<p>CTWILL program source, section 287: <br/> https://mirror.ctan.org/info/knuth-pdf/cweb/ctwill.pdf <br/> (Not all features described there are available in the older <b>twill</b> system, but you will get the gist.)</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
