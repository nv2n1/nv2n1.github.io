---

title: "a52dec(1)"
name: "a52dec"
section: "1"
letter: "a"
url: "/docs/linux/man/1-a52dec/"
description: "a52dec – decode ATSC A/52 audio streams"
---

<p>a52dec – decode ATSC A/52 audio streams</p> <h2>SYNOPSIS</h2>
<pre><code>a52dec [-h] [-s [track]] [-t pid] [-c] [-r] [-o mode] [file]</code></pre><h2>DESCRIPTION</h2>
<p>`a52dec' plays ATSC A/52 audio streams. Input is from stdin if no file is given.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>display help and available audio modes</dd> 
<dt><b>-s</b></dt> 
<dd>use program stream demultiplexer, track 0-7 or 0x80-0x87</dd> 
<dt><b>-t pid</b></dt> 
<dd>use transport stream demultiplexer, pid 0x10-0x1ffe</dd> 
<dt><b>-c</b></dt> 
<dd>use c implementation, disables all accelerations</dd> 
<dt><b>-r</b></dt> 
<dd>disable dynamic range compression</dd> 
<dt><b>-o</b> <i>mode</i></dt> 
<dd>use audio output driver `mode'. <br/> A list of modes is available using the <b>-h</b> option.</dd>
</dl> <h2>AUTHORS</h2>
<p>Michel Lespinasse &lt;walken@zoy.org&gt; <br/> Aaron Holtzman &lt;aholtzma@ess.engr.uvic.ca&gt; <br/> And many others on the net.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;liba52-devel@lists.sourceforge.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2002 Michel Lespinasse <br/> Copyright © 1999-2000 Aaron Holtzman <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-extract_a52/">extract_a52</a></b>(1)</p>
