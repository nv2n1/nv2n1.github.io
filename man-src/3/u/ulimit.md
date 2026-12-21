---
title: "ulimit(3)"
name: "ulimit"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ulimit/"
description: "ulimit – get and set user limits"
---

<p>ulimit – get and set user limits</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ulimit.h&gt;
[[deprecated]] long ulimit(int cmd, long newlimit);</code></pre><h2>DESCRIPTION</h2>
<p>Warning: this routine is obsolete. Use <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2), and <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3) instead. For the shell command <b>ulimit</b>, see <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1).</p>
<p>The <b>ulimit</b>() call will get or set some limit for the calling process. The <i>cmd</i> argument can have one of the following values.</p>
<dl> 
<dt><b>UL_GETFSIZE</b></dt> 
<dd>Return the limit on the size of a file, in units of 512 bytes.</dd> 
<dt><b>UL_SETFSIZE</b></dt> 
<dd>Set the limit on the size of a file.</dd> 
<dt><b>3</b></dt> 
<dd>(Not implemented for Linux.) Return the maximum possible address of the data segment.</dd> 
<dt><b>4</b></dt> 
<dd>(Implemented but no symbolic constant provided.) Return the maximum number of files that the calling process can open.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>ulimit</b>() returns a nonnegative value. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>An unprivileged process tried to increase a limit.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ulimit ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>SVr4, POSIX.1-2001. POSIX.1-2008 marks it as obsolete.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3)</p>
