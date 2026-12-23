---
title: "termios(7)"
name: "termios"
section: "7"
letter: "t"
url: "/docs/linux/man/7-termios/"
description: "termios – terminal input/output settings"
---

<p>termios – terminal input/output settings</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The termios functions describe a general terminal interface that is provided to control asynchronous communications ports.</p> <h3>Retrieving and changing terminal settings</h3>
<dl> 
<dt><b><a href="/docs/linux/man/3-tcgetattr/">tcgetattr</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-tcsetattr/">tcsetattr</a></b>(3)</dt> 

</dl> <h3>Canonical and noncanonical mode</h3>
<p>See <b><a href="/docs/linux/man/3-termios/">termios</a></b>(3type).</p> <h3>Raw mode</h3>
<dl> 
<dt><b><a href="/docs/linux/man/3-cfmakeraw/">cfmakeraw</a></b>(3)</dt> 

</dl> <h3>Line control</h3>
<dl> 
<dt><b><a href="/docs/linux/man/3-tcsendbreak/">tcsendbreak</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-tcdrain/">tcdrain</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-tcflush/">tcflush</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-tcflow/">tcflow</a></b>(3)</dt> 

</dl> <h3>Line speed</h3>
<dl> 
<dt><b><a href="/docs/linux/man/3-cfgetospeed/">cfgetospeed</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-cfsetospeed/">cfsetospeed</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-cfgetispeed/">cfgetispeed</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-cfsetispeed/">cfsetispeed</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-cfsetspeed/">cfsetspeed</a></b>(3)</dt> 

</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-reset/">reset</a></b>(1), <b><a href="/docs/linux/man/1-setterm/">setterm</a></b>(1), <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1), <b><a href="/docs/linux/man/1-tput/">tput</a></b>(1), <b><a href="/docs/linux/man/1-tset/">tset</a></b>(1), <b><a href="/docs/linux/man/1-tty/">tty</a></b>(1), <b><a href="/docs/linux/man/2-ioctl_console/">ioctl_console</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b><a href="/docs/linux/man/3-cc_t/">cc_t</a></b>(3type), <b><a href="/docs/linux/man/3-speed_t/">speed_t</a></b>(3type), <b>tcflag_t</b>(3type), <b><a href="/docs/linux/man/8-setserial/">setserial</a></b>(8)</p>
