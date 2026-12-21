---
title: "ptmx(4)"
name: "ptmx"
section: "4"
letter: "p"
url: "/docs/linux/man/4-ptmx/"
description: "ptmx, pts – pseudoterminal master and slave"
---

<p>ptmx, pts – pseudoterminal master and slave</p> <h2>DESCRIPTION</h2>
<p>The file <i>/dev/ptmx</i> (the pseudoterminal multiplexer device) is a character file with major number 5 and minor number 2, usually with mode 0666 and ownership root:root. It is used to create a pseudoterminal master and slave pair.</p>
<p>When a process opens <i>/dev/ptmx</i>, it gets a file descriptor for a pseudoterminal master and a pseudoterminal slave device is created in the <i>/dev/pts</i> directory. Each file descriptor obtained by opening <i>/dev/ptmx</i> is an independent pseudoterminal master with its own associated slave, whose path can be found by passing the file descriptor to <b><a href="/docs/linux/man/3-ptsname/">ptsname</a></b>(3).</p>
<p>Before opening the pseudoterminal slave, you must pass the master's file descriptor to <b><a href="/docs/linux/man/3-grantpt/">grantpt</a></b>(3) and <b><a href="/docs/linux/man/3-unlockpt/">unlockpt</a></b>(3).</p>
<p>Once both the pseudoterminal master and slave are open, the slave provides processes with an interface that is identical to that of a real terminal.</p>
<p>Data written to the slave is presented on the master file descriptor as input. Data written to the master is presented to the slave as input.</p>
<p>In practice, pseudoterminals are used for implementing terminal emulators such as <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1), in which data read from the pseudoterminal master is interpreted by the application in the same way a real terminal would interpret the data, and for implementing remote-login programs such as <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8), in which data read from the pseudoterminal master is sent across the network to a client program that is connected to a terminal or terminal emulator.</p>
<p>Pseudoterminals can also be used to send input to programs that normally refuse to read input from pipes (such as <b><a href="/docs/linux/man/1-su/">su</a></b>(1), and <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1)).</p> <h2>FILES</h2>
<p><i>/dev/ptmx</i>, <i>/dev/pts/*</i></p> <h2>NOTES</h2>
<p>The Linux support for the above (known as UNIX 98 pseudoterminal naming) is done using the <i>devpts</i> filesystem, which should be mounted on <i>/dev/pts</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getpt/">getpt</a></b>(3), <b><a href="/docs/linux/man/3-grantpt/">grantpt</a></b>(3), <b><a href="/docs/linux/man/3-ptsname/">ptsname</a></b>(3), <b><a href="/docs/linux/man/3-unlockpt/">unlockpt</a></b>(3), <b><a href="/docs/linux/man/7-pty/">pty</a></b>(7)</p>
