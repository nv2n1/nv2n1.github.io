---
title: "bibhva(1)"
name: "bibhva"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibhva/"
description: "bibhva – A BibTeX wrapper for use with HeVeA"
---

<p>bibhva – A BibTeX wrapper for use with HeVeA</p> <h2>SYNOPSIS</h2>
<pre><code>bibhva [bibtex-options] &lt;basename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bibhva</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p>This command is a simple wrapper for calling <b>bibtex</b> for use with <b>hevea.</b> Calling <i>bibhva basename</i> runs <b>bibtex</b> on the input file <i>basename.haux</i> with output sent to the file <i>basename.hbbl.</i></p>
<p>All options are forwarded to <b>bibtex.</b></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1), <b>hevea</b>(1)</p>
<p>The HeVeA documentation can be found on the HeVeA home page <i> http://hevea.inria.fr/</i>. On a Debian system it can also be accessed at <i>/usr/share/doc/hevea-doc/html</i> or through the Debian help system, provided the package <i>hevea-doc</i> is installed.</p>
 <h2>AUTHOR</h2>
<p><b>Bibhva</b> is written by Luc Maranget &lt;Luc.Maranget@inria.fr&gt;.</p>
<p>This manual page was written by Ralf Treinen &lt;treinen@debian.org&gt;.</p>
