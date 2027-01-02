---
title: "caspar-typesetting(7)"
name: "caspar-typesetting"
section: "7"
letter: "c"
url: "/docs/linux/man/7-caspar-typesetting/"
description: "caspar-typesetting – Makefile snippets for common typesetting tasks"
---

<p>caspar-typesetting – Makefile snippets for common typesetting tasks</p> <h2>SYNOPSIS</h2>
<p>In a Makefile, write</p><pre><code>  include caspar/mk/docbook.mk
</code></pre><p>or</p><pre><code>  include caspar/mk/pod.mk
</code></pre><p>or</p><pre><code>  include caspar/mk/markdown.mk
</code></pre><p>.</p><h2>DESCRIPTION</h2><p>The caspar <i>docbook.mk</i>, <i>pod.mk</i> and <i>markdown.mk</i> files are Makefile snippets for common typesetting tasks, like typesetting LaTeX (see [3]), DocBook XML, DocBook SGML (see [2]), POD (see [1]) and Markdown (see [4]) documents. You just have to type make<i>, instead of stuff like openjade -t tex -d</i> <i>caspar/print.dsl /usr/share/sgml/declaration/xml.dcl foobar.dbx</i>.</p> <h2>USAGE</h2><p>In a directory where you maintain .dbx (Docbook XML) or .tex (LaTeX) files, do</p>

<pre>   $ echo include caspar/mk/docbook.mk &gt; Makefile
   $ vi karenina.dbx
   $ make karenina.view
   $ make karenina.print
   $ vi svejk.tex
   $ make svejk.view
   $ make svejk.print
   $ make
   $ make clean</pre>
<p>Other targets: filename.ps<i>, filename.pdf</i>, filename.2ps<i>, filename.html</i>, filename.printbig<i>, filename.dvi</i>.</p>
<p>Variables you might like to set in your Makefile: XMLDCL<i> (default is</i> <i>/usr/share/sgml/declaration/xml.dcl</i>; if you're not on a Debian GNU/Linux system, you'll likely have to adjust this), HTML_DSL<i>, PRINT_DSL</i>.</p>
<p>In a directory where you maintain .pod files, do</p>

<pre>   $ echo include caspar/mk/pod.mk &gt; Makefile
   $ vi lire.pod
   $ perldoc ./lire.pod
   $ make lire.pdf
   $ make
   $ less lire.overstrike-txt
   $ make clean</pre>
<p>Other targets: filename.ps<i>, filename.html</i>, filename.txt<i>, ...</i> <i>(Similar to the ones supplied by </i><i>docbook.mk</i><i>).</i></p>
<p>In a directory where you maintain CommonMark .md files, do</p>

<pre>   $ echo include caspar/mk/markdown.mk &gt; Makefile
   $ vi lire.md
   $ make lire.html
   $ make
   $ make clean</pre>
<p>.</p> <h2>EXAMPLES</h2><p>Some examples: Overriding the caspar-supplied DSSSL files: Create your own print.dls and html.dsl, in the same directory as your Docbook XML files. Your Makefile should read:</p>

<pre> PRINT_DSL = print.dsl
 HTML_DSL = html.dsl
 include caspar/mk/docbook.mk</pre>
<p>Overriding the standard html-to-text convertor:</p>

<pre> $ W3M=lynx make svejk.txt</pre>
<p>.</p> <h2>FILES</h2><p><i>caspar/mk/docbook.mk</i>, <i>caspar/mk/pod.mk</i>, <i>caspar/mk/markdown.mk</i>.</p> <h2>ENVIRONMENT</h2><p>For <i>docbook.mk</i>: files: XMLDCL<i>, HTML_DSL</i>, PRINT_DSL<i>;</i> <i>utilities: JADE</i>, PDFJADETEX<i>, PDFLATEX</i>, JADETEX<i>, LATEX</i>, W3M<i>, DVIPS</i>, PSNUP<i>, LPR</i>, GV<i>; settings:</i> <i>JADE_MAXERRORS</i>. These variables can get adjusted in Makefile, as well as in the shell environment.</p>
<p>The files <i>pod.mk</i> and <i>markdown.mk</i> use no environment variables.</p> <h2>AUTHOR</h2><p>Joost van Baal-Ilić</p> <h2>SEE ALSO</h2><p><b>caspar(7)</b> [1] <a href="/docs/linux/man/1-perlpod/">perlpod</a>(1) about Perl's Plain Old Documentation format</p>
<p>[2] <i>DocBook: The Definitive Guide</i> on http://docbook.org/,</p>
<p>[3] The LaTeX Project Homepage on http://www.latex-project.org/.</p>
<p>[4] John Gruber's Markdown homepage on https://daringfireball.net/projects/markdown/.</p>
<p>Some comments on advanced usage are in the files <i>docbook.mk</i> and <i>pod.mk</i> itself.</p>
