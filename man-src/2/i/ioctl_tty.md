---

title: "ioctl_tty(2)"
name: "ioctl_tty"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_tty/"
description: "ioctl_tty – ioctls for terminals and serial lines"
---

<p>ioctl_tty – ioctls for terminals and serial lines</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, int op, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) call for terminals and serial ports accepts many possible operation arguments. Most require a third argument, of varying type, here called <i>argp</i> or <i>arg</i>.</p>
<p>Use of <b>ioctl</b>() makes for nonportable programs. Use the POSIX interface described in <b>termios</b>(7) whenever possible.</p> <h3>Get and set terminal attributes</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-tcgets/">TCGETS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcsets/">TCSETS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcsetsw/">TCSETSW</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcsetsf/">TCSETSF</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcgets2/">TCGETS2</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcsets2/">TCSETS2</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcsetsw2/">TCSETSW2</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcsetsf2/">TCSETSF2</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcgeta/">TCGETA</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcseta/">TCSETA</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcsetaw/">TCSETAW</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcsetaf/">TCSETAF</a></b>(2const)</dt> 

</dl> <h3>Locking the termios structure</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-tiocglcktrmios/">TIOCGLCKTRMIOS</a></b>(2const)</dt> 
 
<dt><b>TIOCSLCKTRMIOS</b>(2const)</dt> 

</dl> <h3>Get and set window size</h3>
<dl> 
<dt><b>TIOCGWINSZ</b>(2const)</dt> 
 
<dt><b>TIOCSWINSZ</b>(2const)</dt> 

</dl> <h3>Sending a break</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-tcsbrk/">TCSBRK</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcsbrkp/">TCSBRKP</a></b>(2const)</dt> 
 
<dt><b>TIOCSBRK</b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tioccbrk/">TIOCCBRK</a></b>(2const)</dt> 

</dl> <h3>Software flow control</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-tcxonc/">TCXONC</a></b>(2const)</dt> 

</dl> <h3>Buffer count and flushing</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-fionread/">FIONREAD</a></b>(2const)</dt> 
 
<dt><b>TIOCINQ</b>(2const)</dt> 
 
<dt><b>TIOCOUTQ</b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tcflsh/">TCFLSH</a></b>(2const)</dt> 
 
<dt><b>TIOCSERGETLSR</b>(2const)</dt> 

</dl> <h3>Faking input</h3>
<dl> 
<dt><b>TIOCSTI</b>(2const)</dt> 

</dl> <h3>Redirecting console output</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-tioccons/">TIOCCONS</a></b>(2const)</dt> 

</dl> <h3>Controlling terminal</h3>
<dl> 
<dt><b>TIOCSCTTY</b>(2const)</dt> 
 
<dt><b>TIOCNOTTY</b>(2const)</dt> 

</dl> <h3>Process group and session ID</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-tiocgpgrp/">TIOCGPGRP</a></b>(2const)</dt> 
 
<dt><b>TIOCSPGRP</b>(2const)</dt> 
 
<dt><b>TIOCGSID</b>(2const)</dt> 

</dl> <h3>Exclusive mode</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-tiocexcl/">TIOCEXCL</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tiocgexcl/">TIOCGEXCL</a></b>(2const)</dt> 
 
<dt><b>TIOCNXCL</b>(2const)</dt> 

</dl> <h3>Line discipline</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-tiocgetd/">TIOCGETD</a></b>(2const)</dt> 
 
<dt><b>TIOCSETD</b>(2const)</dt> 

</dl> <h3>Pseudoterminal ioctls</h3>
<dl> 
<dt><b>TIOCPKT</b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tiocgpkt/">TIOCGPKT</a></b>(2const)</dt> 
 
<dt><b>TIOCSPTLCK</b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tiocgptlck/">TIOCGPTLCK</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tiocgptpeer/">TIOCGPTPEER</a></b>(2const)</dt> 

</dl> <h3>Modem control</h3>
<dl> 
<dt><b>TIOCMGET</b>(2const)</dt> 
 
<dt><b>TIOCMSET</b>(2const)</dt> 
 
<dt><b>TIOCMBIC</b>(2const)</dt> 
 
<dt><b>TIOCMBIS</b>(2const)</dt> 
 
<dt><b>TIOCMIWAIT</b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-tiocgicount/">TIOCGICOUNT</a></b>(2const)</dt> 

</dl> <h3>Marking a line as local</h3>
<dl> 
<dt><b>TIOCGSOFTCAR</b>(2const)</dt> 
 
<dt><b>TIOCSSOFTCAR</b>(2const)</dt> 

</dl> <h3>Linux-specific</h3>
<p>For the <b>TIOCLINUX</b>(2const) ioctl, see <b><a href="/docs/linux/man/2-ioctl_console/">ioctl_console</a></b>(2).</p> <h3>Kernel debugging</h3>
<dl> 
<dt><b>TIOCTTYGSTRUCT</b>(2const)</dt> 

</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/8-ldattach/">ldattach</a></b>(8), <b><a href="/docs/linux/man/2-ioctl_console/">ioctl_console</a></b>(2), <b>termios</b>(7), <b><a href="/docs/linux/man/7-pty/">pty</a></b>(7)</p>
