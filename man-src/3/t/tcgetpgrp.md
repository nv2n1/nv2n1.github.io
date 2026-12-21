---
title: "tcgetpgrp(3)"
name: "tcgetpgrp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcgetpgrp/"
description: "tcgetpgrp, tcsetpgrp – get and set terminal foreground process group"
---

<p>tcgetpgrp, tcsetpgrp – get and set terminal foreground process group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t tcgetpgrp(int fd);
int tcsetpgrp(int fd, pid_t pgrp);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>tcgetpgrp</b>() returns the process group ID of the foreground process group on the terminal associated to <i>fd</i>, which must be the controlling terminal of the calling process.</p>
<p>The function <b>tcsetpgrp</b>() makes the process group with process group ID <i>pgrp</i> the foreground process group on the terminal associated to <i>fd</i>, which must be the controlling terminal of the calling process, and still be associated with its session. Moreover, <i>pgrp</i> must be a (nonempty) process group belonging to the same session as the calling process.</p>
<p>If <b>tcsetpgrp</b>() is called by a member of a background process group in its session, and the calling process is not blocking or ignoring <b>SIGTTOU</b>, a <b>SIGTTOU</b> signal is sent to all members of this background process group.</p> <h2>RETURN VALUE</h2>
<p>When <i>fd</i> refers to the controlling terminal of the calling process, the function <b>tcgetpgrp</b>() will return the foreground process group ID of that terminal if there is one, and some value larger than 1 that is not presently a process group ID otherwise. When <i>fd</i> does not refer to the controlling terminal of the calling process, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>When successful, <b>tcsetpgrp</b>() returns 0. Otherwise, it returns -1, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>pgrp</i> has an unsupported value.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd>The calling process does not have a controlling terminal, or it has one but it is not described by <i>fd</i>, or, for <b>tcsetpgrp</b>(), this controlling terminal is no longer associated with the session of the calling process.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>pgrp</i> has a supported value, but is not the process group ID of a process in the same session as the calling process.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tcgetpgrp (), tcsetpgrp ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>These functions are implemented via the <b>TIOCGPGRP</b> and <b>TIOCSPGRP</b> ioctls.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>The ioctls appeared in 4.2BSD. The functions are POSIX inventions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-setpgid/">setpgid</a></b>(2), <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>
