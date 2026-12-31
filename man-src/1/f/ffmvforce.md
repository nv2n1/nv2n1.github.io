---

title: "ffmvforce(1)"
name: "ffmvforce"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffmvforce/"
description: "ffmvforce – force orientation test for force-feedback devices"
---

<p>ffmvforce – force orientation test for force-feedback devices</p> <h2>SYNOPSIS</h2>
<pre><code>ffmvforce &lt;device&gt; [-u &lt;update rate&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>ffmvforce generates a force in a given direction, indicated by the position of the mouse pointer in relation to the center of the tool's window.</p>
<p><b>Beware, the stress test may damage your device!</b></p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;<i>device</i>&gt;</dt> 
<dd>The device to test.</dd> 
<dt><b>-u</b> &lt;<i>update rate</i>&gt;</dt> 
<dd>The update rate in Hz (5 by default).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffcfstress/">ffcfstress</a></b>(1), <b><a href="/docs/linux/man/1-fftest/">fftest</a></b>(1), <b><a href="/docs/linux/man/1-jstest/">jstest</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>ffmvforce</b> was written by Oliver Hamann.</p>
<p>This manual page was written by Stephen Kitt &lt;steve@sk2.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>ffmvforce</b> dated February 15, 2002.</p>
