---

title: "tcdrain(3)"
name: "tcdrain"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcdrain/"
description: "tcdrain – block until output is transmitted"
---

<p>tcdrain – block until output is transmitted</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;
int tcdrain(int fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>tcdrain</b>() waits until all output written to the object referred to by <i>fd</i> has been transmitted.</p> <h2>RETURN VALUE</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success.</dd> 
<dt><b>-1</b></dt> 
<dd>on failure and set <i>errno</i> to indicate the error.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tcdrain ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tcsendbreak/">tcsendbreak</a></b>(3), <b><a href="/docs/linux/man/3-tcflush/">tcflush</a></b>(3), <b><a href="/docs/linux/man/3-tcflow/">tcflow</a></b>(3), <b>termios</b>(7)</p>
