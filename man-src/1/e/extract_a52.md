---

title: "extract_a52(1)"
name: "extract_a52"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extract_a52/"
description: "extract_a52 – extract ATSC A/52 audio from a MPEG stream."
---

<p>extract_a52 – extract ATSC A/52 audio from a MPEG stream.</p> <h2>SYNOPSIS</h2>
<pre><code>extract_a52 [-h] [-s [track]] [-t pid] [file]</code></pre><h2>DESCRIPTION</h2>
<p>`extract_a52' extracts ATSC A/52 audio from a MPEG stream. Input is from stdin if no file is given.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>display help</dd> 
<dt><b>-s track</b></dt> 
<dd>set track number (0-7 or 0x80-0x87)</dd> 
<dt><b>-t pid</b></dt> 
<dd>use transport stream demultiplexer, pid 0x10-0x1ffe</dd>
</dl> <h2>AUTHORS</h2>
<p>Michel Lespinasse &lt;walken@zoy.org&gt; <br/> Aaron Holtzman &lt;aholtzma@ess.engr.uvic.ca&gt; <br/> And many others on the net.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;liba52-devel@lists.sourceforge.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2002 Michel Lespinasse <br/> Copyright © 1999-2000 Aaron Holtzman <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-a52dec/">a52dec</a></b>(1)</p>
