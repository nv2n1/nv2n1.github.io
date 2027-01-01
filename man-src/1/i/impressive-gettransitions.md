---
title: "impressive-gettransitions(1)"
name: "impressive-gettransitions"
section: "1"
letter: "i"
url: "/docs/linux/man/1-impressive-gettransitions/"
description: "impressive-gettransitions – Generate Impressive info scripts for LaTeX presentations"
---

<p>impressive-gettransitions – Generate Impressive info scripts for LaTeX presentations</p> <h2>SYNOPSIS</h2>
<pre><code>impressive-gettransitions FILE.tex</code></pre><h2>DESCRIPTION</h2>
<p>A simple script to produce a .info file for use with Impressive, using special comments in a LaTeX/Beamer file. <i>FILE.tex</i> is a file to be parsed into .info file. For each /fullpath/blah.tex /fullpath/blah.pdf.info gets produced.</p> <h2>SYNTAX</h2>
<p>In the LaTeX document, <b>impressive-gettransitions</b> counts the pages to determine the PDF slide number of each one.</p>
<p>The simpler page changes are automatically detected, that is: <br/> \begin{frame} and: <br/> \pause</p>
<p>Other, more elaborated page changes must be noted with a %O comment: <br/> \item&lt;1-&gt; Foo <br/> \item&lt;2-&gt; Bar %O</p>
<p>The transition to apply can be specified in a %O comment: <br/> \begin{frame} %O SlideUp</p> <h2>OPERATION</h2>
<p>When the .info file corresponding to the LaTeX document already exist, <b>impressive-gettransitions</b> does not clear it, but only adds the transitions if finds to it.</p>
<p>Thus, if you modified your document in a way that requires to completely replace the transitions, manually clear the <i>PageProps</i> section of the .info file. This can be done by running the following <b>sed</b> command: <br/> sed -i -e &quot;/^PageProps = {/,/^}/d&quot; <i>FILE.info</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-impressive/">impressive</a></b>(1)</p> <h2>AUTHOR</h2>
<p>impressive-gettransitions (originally gettransitions) has been written by Rob Reid.</p>
<p>This manpage has been originally written by Yaroslav Halchenko &lt;debian@onerussian.com&gt;.</p>
