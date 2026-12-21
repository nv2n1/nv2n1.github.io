---

title: "tcflush(3)"
name: "tcflush"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcflush/"
description: "tcflush – discard pending data"
---

<p>tcflush – discard pending data</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;
int tcflush(int fd, int queue_selector);</code></pre><h2>DESCRIPTION</h2>
<p><b>tcflush</b>() discards data written to the object referred to by <i>fd</i> but not transmitted, or data received but not read, depending on the value of <i>queue_selector</i>:</p>
<dl> 
<dt><b>TCIFLUSH</b></dt> 
<dd>flushes data received but not read.</dd> 
<dt><b>TCOFLUSH</b></dt> 
<dd>flushes data written but not transmitted.</dd> 
<dt><b>TCIOFLUSH</b></dt> 
<dd>flushes both data received but not read, and data written but not transmitted.</dd>
</dl> <h2>RETURN VALUE</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success.</dd> 
<dt><b>-1</b></dt> 
<dd>on failure and set <i>errno</i> to indicate the error.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tcflush ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tcsendbreak/">tcsendbreak</a></b>(3), <b><a href="/docs/linux/man/3-tcdrain/">tcdrain</a></b>(3), <b><a href="/docs/linux/man/3-tcflow/">tcflow</a></b>(3), <b>termios</b>(7)</p>
