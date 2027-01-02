---
title: "gfsplit(1)"
name: "gfsplit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfsplit/"
description: "gfsplit – split a file into a number of shares"
---

<p>gfsplit – split a file into a number of shares</p> <h2>SYNOPSIS</h2>
<pre><code>gfsplit [OPTIONS] INPUTFILE [OUTPUTSTEM]</code></pre><h2>DESCRIPTION</h2>
<p>Generate an <i>N</i>-of-<i>M</i> share of the <i>INPUTFILE</i>.</p>
<dl> 
<dt><b>-n</b> <i>N</i></dt> 
<dd>the threshold for recombination</dd> 
<dt><b>-m</b> <i>M</i></dt> 
<dd>the number of shares to generate</dd>
</dl>
<p>The <i>OUTPUTSTEM</i> if omitted will default to the name of the <i>INPUTFILE</i>. The program defaults to a 3-of-5 share if not otherwise instructed.</p> <h2>AUTHOR</h2>
<p>Written by Daniel Silverstone.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs against the libgfshare product on www.launchpad.net.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006 Daniel Silverstone. <br/> This is free software. You may redistribute copies of it under the terms of the MIT licence (the COPYRIGHT file in the source distribution). There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>gfcombine(1), libgfshare(3), gfshare(7)</p>
