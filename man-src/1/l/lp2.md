---
title: "lp2(1)"
name: "lp2"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp2/"
description: "lp2 – print duplex on non duplex printers"
---

<p>lp2 – print duplex on non duplex printers</p> <h2>SYNOPSIS</h2>
<pre><code>lp2 [OPTIONS] FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Print a file duplex on a simplex printer.n First print the odd pages, then prompt the user to put the printed pages back in, then print the even pages in reverse order.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>-f</b>, <b>--front</b></dt> 
<dd>print only the front pages (recto)</dd> 
<dt><b>-b</b>, <b>--back</b></dt> 
<dd>print only the back pages (verso)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Reuben Thomas.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-a2ps@gnu.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Reuben Thomas Based on fixps, copyright (c) 1998-2000 Akim Demaille <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-a2ps/">a2ps</a></b>(1), <b><a href="/docs/linux/man/1-card/">card</a></b>(1), <b><a href="/docs/linux/man/1-fixps/">fixps</a></b>(1), <b><a href="/docs/linux/man/1-pdiff/">pdiff</a></b>(1).</p>
<p>The full documentation for <b>lp2</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lp2</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lp2</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
