---

title: "tcflow(3)"
name: "tcflow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcflow/"
description: "tcflow – suspect transmission or reception of data"
---

<p>tcflow – suspect transmission or reception of data</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;
int tcflow(int fd, int action);</code></pre><h2>DESCRIPTION</h2>
<p><b>tcflow</b>() suspends transmission or reception of data on the object referred to by <i>fd</i>, depending on the value of <i>action</i>:</p>
<dl> 
<dt><b>TCOOFF</b></dt> 
<dd>suspends output.</dd> 
<dt><b>TCOON</b></dt> 
<dd>restarts suspended output.</dd> 
<dt><b>TCIOFF</b></dt> 
<dd>transmits a STOP character, which stops the terminal device from transmitting data to the system.</dd> 
<dt><b>TCION</b></dt> 
<dd>transmits a START character, which starts the terminal device transmitting data to the system.</dd>
</dl>
<p>The default on open of a terminal file is that neither its input nor its output is suspended.</p> <h2>RETURN VALUE</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success.</dd> 
<dt><b>-1</b></dt> 
<dd>on failure and set <i>errno</i> to indicate the error.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tcflow ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tcsendbreak/">tcsendbreak</a></b>(3), <b><a href="/docs/linux/man/3-tcdrain/">tcdrain</a></b>(3), <b><a href="/docs/linux/man/3-tcflush/">tcflush</a></b>(3), <b>termios</b>(7)</p>
