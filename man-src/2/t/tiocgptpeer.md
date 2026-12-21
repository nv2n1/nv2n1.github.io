---
title: "TIOCGPTPEER(2)"
name: "tiocgptpeer"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocgptpeer/"
description: "TIOCPKT, TIOCGPKT, TIOCSPTLCK, TIOCGPTLCK, TIOCGPTPEER – pseudoterminal ioctls"
---

<p>TIOCPKT, TIOCGPKT, TIOCSPTLCK, TIOCGPTLCK, TIOCGPTPEER – pseudoterminal ioctls</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOC* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCPKT, const int *mode);
int ioctl(int fd, TIOCPKT, int *mode);
int ioctl(int fd, TIOCSPTLCK, const int *lock);
int ioctl(int fd, TIOCGPTLCK, int *lock);
int ioctl(int fd, TIOCGPTPEER, int flags);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>TIOCPKT</b></dt> 
<dd>Enable (when *<i>mode</i> is nonzero) or disable packet mode. Can be applied to the master side of a pseudoterminal only (and will return <b>ENOTTY</b> otherwise). In packet mode, each subsequent <b><a href="/docs/linux/man/2-read/">read</a></b>(2) will return a packet that either contains a single nonzero control byte, or has a single byte containing zero ('\0') followed by data written on the slave side of the pseudoterminal. If the first byte is not <b>TIOCPKT_DATA</b> (0), it is an OR of one or more of the following bits:</dd>
<dd> <table> <tr> <td><b>TIOCPKT_FLUSHREAD</b></td> <td>The read queue for the terminal is flushed.</td> </tr> <tr> <td><b>TIOCPKT_FLUSHWRITE</b></td> <td>The write queue for the terminal is flushed.</td> </tr> <tr> <td><b>TIOCPKT_STOP</b></td> <td>Output to the terminal is stopped.</td> </tr> <tr> <td><b>TIOCPKT_START</b></td> <td>Output to the terminal is restarted.</td> </tr> <tr> <td><b>TIOCPKT_DOSTOP</b></td> <td>The start and stop characters are ^S / ^Q .</td> </tr> <tr> <td><b>TIOCPKT_NOSTOP</b></td> <td>The start and stop characters are not ^S / ^Q .</td> </tr> </table> </dd> 
 
<dd>While packet mode is in use, the presence of control status information to be read from the master side may be detected by a <b><a href="/docs/linux/man/2-select/">select</a></b>(2) for exceptional conditions or a <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) for the <b>POLLPRI</b> event.</dd> 
 
<dd>This mode is used by <b><a href="/docs/linux/man/1-rlogin/">rlogin</a></b>(1) and <b>rlogind</b>(8) to implement a remote-echoed, locally <b>^S</b>/<b>^Q</b> flow-controlled remote login.</dd></dl>
<dl> 
<dt><b>TIOCGPKT</b></dt> 
<dd>Return the current packet mode setting in the integer pointed to by <i>mode</i>.</dd> 
<dt><b>TIOCSPTLCK</b></dt> 
<dd>Set (if <i>*lock</i> is nonzero) or remove (if <i>*lock</i> is zero) the lock on the pseudoterminal slave device. (See also <b><a href="/docs/linux/man/3-unlockpt/">unlockpt</a></b>(3).)</dd> 
<dt><b>TIOCGPTLCK</b></dt> 
<dd>Place the current lock state of the pseudoterminal slave device in the location pointed to by <i>lock</i>.</dd> 
<dt><b>TIOCGPTPEER</b></dt> 
<dd>Given a file descriptor in <i>fd</i> that refers to a pseudoterminal master, open (with the given <b><a href="/docs/linux/man/2-open/">open</a></b>(2)-style <i>flags</i>) and return a new file descriptor that refers to the peer pseudoterminal slave device. This operation can be performed regardless of whether the pathname of the slave device is accessible through the calling process's mount namespace.</dd>
<dd>Security-conscious programs interacting with namespaces may wish to use this operation rather than <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with the pathname returned by <b><a href="/docs/linux/man/3-ptsname/">ptsname</a></b>(3), and similar library functions that have insecure APIs. (For example, confusion can occur in some cases using <b><a href="/docs/linux/man/3-ptsname/">ptsname</a></b>(3) with a pathname where a devpts filesystem has been mounted in a different mount namespace.)</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOTTY</b></dt> 
<dd></dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>TIOCGPKT</b></dt> 
<dd>Linux 3.8.</dd> 
<dt><b>TIOCGPTLCK</b></dt> 
<dd>Linux 3.8.</dd> 
<dt><b>TIOCGPTPEER</b></dt> 
<dd>Linux 4.13.</dd>
</dl>
<p>The BSD ioctls <b>TIOCSTOP</b>, <b>TIOCSTART</b>, <b>TIOCUCNTL</b>, and <b>TIOCREMOTE</b> have not been implemented under Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)</p>
