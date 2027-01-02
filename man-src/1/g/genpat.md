---
title: "GenPat(1)"
name: "genpat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genpat/"
description: "GenPat – A program to create patch files in VPatch format."
---

<p>GenPat – A program to create patch files in VPatch format.</p> <h2>SYNOPSIS</h2>
<pre><code>GenPat [-R] [-B=64] [-V] [-O] [-A=500] [source] [target] [patch.pat]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>GenPat</b> command.</p>
<p>This manual page was written for the Debian (TM) distribution because the original program does not have a manual page. Instead, it has documentation in the HTML format; see below.</p>
<p><b>GenPat</b> is a program that creates installer programs for Windows.</p> <h2>OPTIONS</h2>
<p><b>-R</b></p>
<p>Replace a patch with same contents as source silently if it already exists.</p>
<p><b>-B=</b><b></b><i>64</i></p>
<p>Set blocksize (default=64), multiple of 2 is required.</p>
<p><b>-V</b></p>
<p>More verbose information during patch creation.</p>
<p><b>-O</b></p>
<p>Deactivate match limit of the -A switch (sometimes smaller patches).</p>
<p><b>-A=</b><b></b><i>500</i></p>
<p>Maximum number of block matches per block (improves performance). Default is 500, larger is slower. Use -V to see the cut-off aborts.</p> <h2>EXIT STATUS</h2>
<p>0</p>
<p>Success</p>
<p>1</p>
<p>Arguments missing</p>
<p>2</p>
<p>Other error</p>
<p>3</p>
<p>Source file already has a patch in specified patch file (=error)</p> <h2>SEE ALSO</h2>
<p>GenPat is documented more fully in the HTML file /usr/share/doc/nsis/Docs/VPatch/Readme.html.</p> <h2>AUTHOR</h2>
<p><b>Paul Wise</b> &lt;pabs@debian.org&gt;</p>
<p>This manual page was written by Paul Wise &lt;pabs@debian.org&gt; for the Debian (TM) system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 Paul Wise</p>
