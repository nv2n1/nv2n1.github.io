---

title: "tcgetattr(3)"
name: "tcgetattr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcgetattr/"
description: "tcgetattr, tcsetattr – get and set terminal attributes"
---

<p>tcgetattr, tcsetattr – get and set terminal attributes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;
int tcgetattr(int fd, struct termios *termios_p);
int tcsetattr(int fd, int optional_actions,
              const struct termios *termios_p);</code></pre><h2>DESCRIPTION</h2>
<p><b>tcgetattr</b>() gets the parameters associated with the object referred by <i>fd</i>, and stores them in the <i>termios</i> structure referenced by <i>termios_p</i>. This function may be invoked from a background process; however, the terminal attributes may be subsequently changed by a foreground process.</p>
<p><b>tcsetattr</b>() sets the parameters associated with the terminal (unless support is required from the underlying hardware that is not available) from the <i>termios</i> structure referred to by <i>termios_p</i>. <i>optional_actions</i> specifies when the changes take effect:</p>
<dl> 
<dt><b>TCSANOW</b></dt> 
<dd>the change occurs immediately.</dd> 
<dt><b>TCSADRAIN</b></dt> 
<dd>the change occurs after all output written to <i>fd</i> has been transmitted. This option should be used when changing parameters that affect output.</dd> 
<dt><b>TCSAFLUSH</b></dt> 
<dd>the change occurs after all output written to the object referred by <i>fd</i> has been transmitted, and all input that has been received but not read will be discarded before the change is made.</dd>
</dl> <h2>RETURN VALUE</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success.</dd> 
<dt><b>-1</b></dt> 
<dd>on failure and set <i>errno</i> to indicate the error.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tcgetattr (), tcsetattr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>CAVEATS</h2>
<p><b>tcsetattr</b>() returns success if <i>any</i> of the requested changes could be successfully carried out. Therefore, when making multiple changes, it may be necessary to follow this call with a further call to <b>tcgetattr</b>() to check that all changes have been performed successfully.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-termios/">termios</a></b>(3type), <b>termios</b>(7)</p>
