---
title: "esponja(1)"
name: "esponja"
section: "1"
letter: "e"
url: "/docs/linux/man/1-esponja/"
description: "esponja – Optimize HTML code."
---

<p>esponja – Optimize HTML code.</p> <h2>SYNOPSIS</h2>
<pre><code>esponja [options] files</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>esponja</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>Esponja</b> tries to optimize HTML markup. It is not tolerant against non-valid HTML files. If no <i>file</i> is given then it reads from standard input and writes to standard output. If at least on <i>file</i> is given then it operates by <b>modifying</b> these files.</p>
 <h2>OPTIONS</h2>
<p>A summary of options are included below.</p>
<dl> 
<dt><b>-u</b></dt> 
<dd>Output html files at intermediate stages of the optimization.</dd> 
<dt><b>-v</b></dt> 
<dd>Switch on verbose mode. Can be iterated to increase the verbosity.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not modify files. Instead, the output of processing <i>file</i> is written to <i>file</i>.esp. This option switches the <b>-v</b> on.</dd> 
<dt><b>-help, --help</b></dt> 
<dd>Show usage information.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hevea</b>(1).</p>
<p>The HeVeA documentation can be found on the HeVeA home page <i> http://hevea.inria.fr</i>. On a Debian system it can also be accessed at <i>/usr/share/doc/hevea-doc/html</i> or through the Debian help system, provided the package <i>hevea-doc</i> is installed.</p>

 <h2>AUTHOR</h2>
<p><b>Esponja</b> is part of HeVeA, written by Luc Maranget &lt;Luc.Maranget@inria.fr&gt;.</p>
<p>This manual page was compiled by Ralf Treinen &lt;treinen@debian.org&gt; from the HeVeA documentation for the Debian GNU/Linux system (but may be used by others).</p>
