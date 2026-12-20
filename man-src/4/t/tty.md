---
title: "tty(4)"
name: "tty"
section: "4"
letter: "t"
url: "/docs/linux/man/4-tty/"
description: "tty – controlling terminal"
---

<p>tty – controlling terminal</p> <h2>DESCRIPTION</h2>
<p>The file <i>/dev/tty</i> is a character file with major number 5 and minor number 0, usually with mode 0666 and ownership root:tty. It is a synonym for the controlling terminal of a process, if any.</p>
<p>In addition to the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) requests supported by the device that <b>tty</b> refers to, the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) request <b>TIOCNOTTY</b> is supported.</p> <h3>TIOCNOTTY</h3>
<p>Detach the calling process from its controlling terminal.</p>
<p>If the process is the session leader, then <b>SIGHUP</b> and <b>SIGCONT</b> signals are sent to the foreground process group and all processes in the current session lose their controlling tty.</p>
<p>This <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) call works only on file descriptors connected to <i>/dev/tty</i>. It is used by daemon processes when they are invoked by a user at a terminal. The process attempts to open <i>/dev/tty</i>. If the open succeeds, it detaches itself from the terminal by using <b>TIOCNOTTY</b>, while if the open fails, it is obviously not attached to a terminal and does not need to detach itself.</p> <h2>FILES</h2>
<p><i>/dev/tty</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/1-mknod/">mknod</a></b>(1), <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_console/">ioctl_console</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b>termios</b>(7), <b><a href="/docs/linux/man/4-ttys/">ttyS</a></b>(4), <b><a href="/docs/linux/man/4-vcs/">vcs</a></b>(4), <b><a href="/docs/linux/man/7-pty/">pty</a></b>(7), <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8), <b><a href="/docs/linux/man/8-mingetty/">mingetty</a></b>(8)</p>
