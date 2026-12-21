---
title: "termio(7)"
name: "termio"
section: "7"
letter: "t"
url: "/docs/linux/man/7-termio/"
description: "termio – System V terminal driver interface"
---

<p>termio – System V terminal driver interface</p> <h2>DESCRIPTION</h2>
<p><b>termio</b> is the name of the old System V terminal driver interface. This interface defined a <i>termio</i> structure used to store terminal settings, and a range of <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations to get and set terminal attributes.</p>
<p>The <b>termio</b> interface is now obsolete: POSIX.1-1990 standardized a modified version of this interface, under the name <b>termios</b>. The POSIX.1 data structure differs slightly from the System V version, and POSIX.1 defined a suite of functions to replace the various <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations that existed in System V. (This was done because <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) was unstandardized, and its variadic third argument does not allow argument type checking.)</p>
<p>If you're looking for a page called &quot;termio&quot;, then you can probably find most of the information that you seek in either <b>termios</b>(7) or <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-reset/">reset</a></b>(1), <b><a href="/docs/linux/man/1-setterm/">setterm</a></b>(1), <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b>termios</b>(7), <b><a href="/docs/linux/man/4-tty/">tty</a></b>(4)</p>
