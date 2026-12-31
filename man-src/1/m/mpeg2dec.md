---

title: "mpeg2dec(1)"
name: "mpeg2dec"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpeg2dec/"
description: "mpeg2dec – decode MPEG and MPEG2 video streams"
---

<p>mpeg2dec – decode MPEG and MPEG2 video streams</p> <h2>SYNOPSIS</h2>
<pre><code>mpeg2dec [-h] [-s [track]] [-t pid] [-c] [-o mode] [file]</code></pre><h2>DESCRIPTION</h2>
<p>`mpeg2dec' displays MPEG1 and MPEG2 video stream. Input is from stdin if no file is given.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>display help and available video modes</dd> 
<dt><b>-s</b></dt> 
<dd>use program stream demultiplexer, track 0-0xf or 0xe0-0xef</dd> 
<dt><b>-t pid</b></dt> 
<dd>use transport stream demultiplexer, pid 0x10-0x1ffe</dd> 
<dt><b>-c</b></dt> 
<dd>use c implementation, disables all accelerations</dd> 
<dt><b>-o</b> <i>mode</i></dt> 
<dd>use video output driver `mode'. <br/> A list of modes is available using the <b>-h</b> option.</dd>
</dl> <h2>AUTHORS</h2>
<p>Michel Lespinasse &lt;walken@zoy.org&gt; <br/> Aaron Holtzman &lt;aholtzma@ess.engr.uvic.ca&gt; <br/> And many others on the net.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;libmpeg2-devel@lists.sourceforge.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2003 Michel Lespinasse <br/> Copyright © 1999-2000 Aaron Holtzman <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-extract_mpeg2/">extract_mpeg2</a></b>(1)</p>
