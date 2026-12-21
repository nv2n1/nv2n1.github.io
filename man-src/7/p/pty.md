---
title: "pty(7)"
name: "pty"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pty/"
description: "pty – pseudoterminal interfaces"
---

<p>pty – pseudoterminal interfaces</p> <h2>DESCRIPTION</h2>
<p>A pseudoterminal (sometimes abbreviated &quot;pty&quot;) is a pair of virtual character devices that provide a bidirectional communication channel. One end of the channel is called the <i>master</i>; the other end is called the <i>slave</i>.</p>
<p>The slave end of the pseudoterminal provides an interface that behaves exactly like a classical terminal. A process that expects to be connected to a terminal, can open the slave end of a pseudoterminal and then be driven by a program that has opened the master end. Anything that is written on the master end is provided to the process on the slave end as though it was input typed on a terminal. For example, writing the interrupt character (usually control-C) to the master device would cause an interrupt signal (<b>SIGINT</b>) to be generated for the foreground process group that is connected to the slave. Conversely, anything that is written to the slave end of the pseudoterminal can be read by the process that is connected to the master end.</p>
<p>Data flow between master and slave is handled asynchronously, much like data flow with a physical terminal. Data written to the slave will be available at the master promptly, but may not be available immediately. Similarly, there may be a small processing delay between a write to the master, and the effect being visible at the slave.</p>
<p>Historically, two pseudoterminal APIs have evolved: BSD and System V. SUSv1 standardized a pseudoterminal API based on the System V API, and this API should be employed in all new programs that use pseudoterminals.</p>
<p>Linux provides both BSD-style and (standardized) System V-style pseudoterminals. System V-style terminals are commonly called UNIX 98 pseudoterminals on Linux systems.</p>
<p>Since Linux 2.6.4, BSD-style pseudoterminals are considered deprecated: support can be disabled when building the kernel by disabling the <b>CONFIG_LEGACY_PTYS</b> option. (Starting with Linux 2.6.30, that option is disabled by default in the mainline kernel.) UNIX 98 pseudoterminals should be used in new applications.</p> <h3>UNIX 98 pseudoterminals</h3>
<p>An unused UNIX 98 pseudoterminal master is opened by calling <b><a href="/docs/linux/man/3-posix_openpt/">posix_openpt</a></b>(3). (This function opens the master clone device, <i>/dev/ptmx</i>; see <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4).) After performing any program-specific initializations, changing the ownership and permissions of the slave device using <b><a href="/docs/linux/man/3-grantpt/">grantpt</a></b>(3), and unlocking the slave using <b><a href="/docs/linux/man/3-unlockpt/">unlockpt</a></b>(3)), the corresponding slave device can be opened by passing the name returned by <b><a href="/docs/linux/man/3-ptsname/">ptsname</a></b>(3) in a call to <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</p>
<p>The Linux kernel imposes a limit on the number of available UNIX 98 pseudoterminals. Up to and including Linux 2.6.3, this limit is configured at kernel compilation time (<b>CONFIG_UNIX98_PTYS</b>), and the permitted number of pseudoterminals can be up to 2048, with a default setting of 256. Since Linux 2.6.4, the limit is dynamically adjustable via <i>/proc/sys/kernel/pty/max</i>, and a corresponding file, <i>/proc/sys/kernel/pty/nr</i>, indicates how many pseudoterminals are currently in use. For further details on these two files, see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</p> <h3>BSD pseudoterminals</h3>
<p>BSD-style pseudoterminals are provided as precreated pairs, with names of the form <i>/dev/ptyXY</i> (master) and <i>/dev/ttyXY</i> (slave), where X is a letter from the 16-character set [p-za-e], and Y is a letter from the 16-character set [0-9a-f]. (The precise range of letters in these two sets varies across UNIX implementations.) For example, <i>/dev/ptyp1</i> and <i>/dev/ttyp1</i> constitute a BSD pseudoterminal pair. A process finds an unused pseudoterminal pair by trying to <b><a href="/docs/linux/man/2-open/">open</a></b>(2) each pseudoterminal master until an open succeeds. The corresponding pseudoterminal slave (substitute &quot;tty&quot; for &quot;pty&quot; in the name of the master) can then be opened.</p> <h2>FILES</h2>
<dl> 
<dt><i>/dev/ptmx</i></dt> 
<dd>UNIX 98 master clone device</dd> 
<dt><i>/dev/pts/*</i></dt> 
<dd>UNIX 98 slave devices</dd> 
<dt><i>/dev/pty[p-za-e][0-9a-f]</i></dt> 
<dd>BSD master devices</dd> 
<dt><i>/dev/tty[p-za-e][0-9a-f]</i></dt> 
<dd>BSD slave devices</dd>
</dl> <h2>NOTES</h2>
<p>Pseudoterminals are used by applications such as network login services (<b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/1-rlogin/">rlogin</a></b>(1), <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1)), terminal emulators such as <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1), <b><a href="/docs/linux/man/1-script/">script</a></b>(1), <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1), <b><a href="/docs/linux/man/1-tmux/">tmux</a></b>(1), <b><a href="/docs/linux/man/1-unbuffer/">unbuffer</a></b>(1), and <b><a href="/docs/linux/man/1-expect/">expect</a></b>(1).</p>
<p>A description of the <b>TIOCPKT</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), which controls packet mode operation, can be found in <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2).</p>
<p>The BSD <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations <b>TIOCSTOP</b>, <b>TIOCSTART</b>, <b>TIOCUCNTL</b>, and <b>TIOCREMOTE</b> have not been implemented under Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2), <b><a href="/docs/linux/man/3-forkpty/">forkpty</a></b>(3), <b><a href="/docs/linux/man/3-openpty/">openpty</a></b>(3), <b>termios</b>(7), <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4), <b><a href="/docs/linux/man/4-tty/">tty</a></b>(4)</p>
