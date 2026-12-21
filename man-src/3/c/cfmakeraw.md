---

title: "cfmakeraw(3)"
name: "cfmakeraw"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cfmakeraw/"
description: "cfmakeraw – set terminal raw mode"
---

<p>cfmakeraw – set terminal raw mode</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _DEFAULT_SOURCE  /* See feature_test_macros(7) */
#include &lt;termios.h&gt;
void cfmakeraw(struct termios *termios_p);</code></pre><h2>DESCRIPTION</h2>
<p><b>cfmakeraw</b>() sets the terminal to something like the &quot;raw&quot; mode of the old Version 7 terminal driver: input is available character by character, echoing is disabled, and all special processing of terminal input and output characters is disabled.</p>
<p>The terminal attributes are set as follows:</p>

<pre>termios_p-&gt;c_iflag &amp;= ~(IGNBRK | BRKINT | PARMRK | ISTRIP
                | INLCR | IGNCR | ICRNL | IXON);
termios_p-&gt;c_oflag &amp;= ~OPOST;
termios_p-&gt;c_lflag &amp;= ~(ECHO | ECHONL | ICANON | ISIG | IEXTEN);
termios_p-&gt;c_cflag &amp;= ~(CSIZE | PARENB);
termios_p-&gt;c_cflag |= CS8;
</pre><h2>RETURN VALUE</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success.</dd> 
<dt><b>-1</b></dt> 
<dd>on failure and set <i>errno</i> to indicate the error.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>cfmakeraw ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-termios/">termios</a></b>(3type), <b>termios</b>(7)</p>
