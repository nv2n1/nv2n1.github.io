---
title: "gfcombine(1)"
name: "gfcombine"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfcombine/"
description: "gfcombine – combine a number of shares to form the original file"
---

<p>gfcombine – combine a number of shares to form the original file</p> <h2>SYNOPSIS</h2>
<pre><code>gfcombine [-o OUTPUTFILE] INPUTFILE...</code></pre><h2>DESCRIPTION</h2>
<p>Combine a set of files (as produced by <b>gfsplit</b>) to produce the original file by interpolating the shares on the commandline.</p>
<dl> 
<dt><b>-o</b> <i>OUTPUTFILE</i></dt> 
<dd>The name of the file to write out.</dd>
</dl>
<p>All <i>INPUTFILE</i>s should be called <b>something</b><i>.NNN</i> where the <i>.NNN</i> is the share number. (The <b>gfsplit tool will</b> <b>output files named appropriately).</b> <b>The </b><i>OUTPUTFILE</i> if omitted will default to the name of the first <i>INPUTFILE</i> with the .NNN removed.</p> <h2>AUTHOR</h2>
<p>Written by Daniel Silverstone.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs against the libgfshare product on www.launchpad.net.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006 Daniel Silverstone. <br/> This is free software. You may redistribute copies of it under the terms of the MIT licence (the COPYRIGHT file in the source distribution). There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>gfsplit(1), libgfshare(3), gfshare(7)</p>
