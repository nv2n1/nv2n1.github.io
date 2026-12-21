---
title: "ttys(4)"
name: "ttys"
section: "4"
letter: "t"
url: "/docs/linux/man/4-ttys/"
description: "ttys – serial terminal lines"
---

<p>ttyS – serial terminal lines</p> <h2>DESCRIPTION</h2>
<p><b>ttyS[0-3]</b> are character devices for the serial terminal lines.</p>
<p>They are typically created by:</p>

<pre>mknod -m 660 /dev/ttyS0 c 4 64 # base address 0x3f8
mknod -m 660 /dev/ttyS1 c 4 65 # base address 0x2f8
mknod -m 660 /dev/ttyS2 c 4 66 # base address 0x3e8
mknod -m 660 /dev/ttyS3 c 4 67 # base address 0x2e8
chown root:tty /dev/ttyS[0-3]
</pre><h2>FILES</h2>
<p><i>/dev/ttyS[0-3]</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/1-mknod/">mknod</a></b>(1), <b><a href="/docs/linux/man/4-tty/">tty</a></b>(4), <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8), <b><a href="/docs/linux/man/8-mingetty/">mingetty</a></b>(8), <b><a href="/docs/linux/man/8-setserial/">setserial</a></b>(8)</p>
