---
title: "nup(1)"
name: "nup"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nup/"
description: "nup – multiple pages per sheet with dvi2ps"
---

<p>nup – multiple pages per sheet with dvi2ps</p> <h2>SYNOPSIS</h2>
<pre><code>nup [ [ -p paper ] [ -2 ] [ -4 ] [ -8 ] [ -l ] [ -n ] ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nup</b> command. This manual page was written for the Debian GNU/Linux distribution because the original command hadn't manual page. <br/> <i>Nup</i> puts multiple logical pages onto each physical sheet of paper with dvi2ps. The input PostScript file should be of dvi2ps</p>
<p>The <b>-p</b> <i>paper</i> option is to set the paper size which is available with dvi2ps.</p>
<p>The <b>-2</b> option is to put 2 logical pages on each sheet of paper.</p>
<p>The <b>-4</b> option is to put 4 logical pages on each sheet of paper.</p>
<p>The <b>-8</b> option is to put 8 logical pages on each sheet of paper.</p>
<p>The <b>-l</b> option is to surround a page with frame.</p>
<p>The <b>-n</b> option in not to shrink each logical pages.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>to print 2 pages in a sheet:</dt> 
<dd>dvi2ps foo.dvi | nup -2 | lpr</dd> 
<dt>to print 8 pages in a B4 paper:</dt> 
<dd>dvi2ps foo.dvi | nup -8 -p b4 | lpr</dd> 
<dt>to print 4 pages in a letter size paper with frame:</dt> 
<dd>dvi2ps foo.dvi | nup -4 -p letter -l | lpr</dd> 
<dt>to print 2 B5 size pages in a B4 paper:</dt> 
<dd>dvi2ps -o b5 foo.dvi | nup -2 -n -p b4 | lpr</dd>
</dl> <h2>SEE ALSO</h2>
<p>dvi2ps(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Atsuhito Kohda &lt;kohda@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
