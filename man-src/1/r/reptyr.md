---

title: "reptyr(1)"
name: "reptyr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reptyr/"
description: "reptyr – Reparent a running program to a new terminal"
---

<p>reptyr – Reparent a running program to a new terminal</p> <h2>SYNOPSIS</h2>
<p>reptyr PID</p><p>reptyr -l|-L [COMMAND [ARGS]]</p><h2>DESCRIPTION</h2>
<p><b>reptyr</b> is a utility for taking an existing running program and attaching it to a new terminal. Started a long-running process over ssh, but have to leave and don't want to interrupt it? Just start a screen, use <b>reptyr</b> to grab it, and then kill the ssh session and head on home.</p>
<p><b>reptyr</b> works by attaching to the target program using <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2), redirecting relevant file descriptors, and changing the program's controlling terminal (See <b><a href="/docs/linux/man/4-tty/">tty</a></b>(4)) It is this last detail that makes <b>reptyr</b> work much better than alternatives such as <b>retty</b>(1).</p>

<p>After attaching a program, the program will appear to be either backgrounded or suspended to the shell it was launched from (depending on the shell). For maximal safety you can run</p>
<dl> 
 
<dd>bg; disown</dd>
</dl>
<p>in the old shell to remove the association with the program, but <b>reptyr</b> will attempt to ensure that the target program remains running even if you close the shell without doing so.</p>
 <h2>OPTIONS</h2>
<p><b>-T</b></p>
<dl> 
 
<dd>Use an alternate mode of attaching, &quot;TTY-stealing&quot;. In this mode, <b>reptyr</b> will not <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) the target process, but will attempt to discover the terminal emulator for that process' pty, and steal the master end of the pty. This mode is more reliable and flexible in many circumstances (for instance, it can attach all processes on a tty, rather than just a single process). However, as a downside, children of <b><a href="/docs/linux/man/8-sshd/">sshd</a>(8)</b> cannot be attached via <b>-T</b> unless <b>reptyr</b> is run as root. See for more information about tty-stealing.</dd>
</dl>
<p><b>-l, -L [COMMAND [ARGS]]</b></p>
<dl> 
 
<dd>Instead of attaching to a new process, create a new pty pair, proxy the master end to the current terminal, and then print the name of the slave pty. This can be passed to e.g. <b>gdb´s</b> <i>set inferior-tty</i> option. <p>If an optional <b>COMMAND</b> and <b>ARGS</b> are passed in conjunction with <b>-l,</b> that command will be executed as a child of <b>reptyr</b> with the <b>REPTYR_PTY</b> environment variable set to the name of the slave pty. If <b>-L</b> is used instead of <b>-l,</b> then fds 0-2 of the child will also be redirected to point to the slave, and the child will be run in a fresh session with the slave as its controlling terminal.</p> </dd>
</dl>
<p><b>-s</b></p>
<dl> 
 
<dd> <p>By default, reptyr will move any file descriptors in the target that were connected to the target's controlling terminal to point to the new terminal. The <b>-s</b> option will cause reptyr to unconditionally attach file descriptors 0, 1, and 2 in the target, even if the target has no controlling terminal or they are not connected to a terminal.</p> </dd>
</dl>
<p><b>-v</b></p>
<dl> 
 
<dd>Print the version of <b>reptyr</b> and exit.</dd>
</dl>
<p><b>-h</b></p>
<dl> 
 
<dd>Print a usage message and exit.</dd>
</dl>
<p><b>-V</b></p>
<dl> 
 
<dd>Print verbose debug output while running.</dd>
</dl> <h2>NOTES</h2>
<p><b>reptyr</b> depends on the <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) system call to attach to the remote program. On Ubuntu Maverick and higher, this ability is disabled by default for security reasons. You can enable it temporarily by doing</p>
<dl> 
 
<dd># echo 0 &gt; /proc/sys/kernel/yama/ptrace_scope</dd>
</dl>
<p>as root, or permanently by editing the file <i>/etc/sysctl.d/10-ptrace.conf</i>, which also contains more information about this setting.</p>
 <h2>BUGS</h2>
<p>When attaching to some curses programs, they will not redraw the screen right away, and a <b>^L</b> or similar will be needed to force a redraw.</p>
<p>Similarly, after attaching to certain programs, the old terminal will be left in an odd state, and a <b>clear</b> or even <b>reset</b> may be required before the old terminal is usable again.</p>
<p>Attaching to rtorrent (and probably some other apps) doesn't work right (rtorrent stops accepting input) (The problem is that rtorrent is using epoll to poll stdin, and we don't update the internal reference that the epoll fd has to the old tty).</p>
<p>Attaching to a process with children doesn't work right. This should be possible to fix -- I just need to ptrace each child individually and do the same games to it.</p>
<p>Attaching a <b><a href="/docs/linux/man/1-less/">less</a></b>(1) process doesn't work if you have a <i>.lessfilter</i> file, as <b>less</b> leaves around a zombie child in this case. This could be worked around.</p>
<p>Bugs should be reported to the author (see below) or via the issue tracker on GitHub.</p>
 <h2>AUTHORS</h2>
<p>reptyr was written by Nelson Elhage &lt;nelhage@nelhage.com&gt;.</p>
  <h2>SEE ALSO</h2>
<p><b>neercs</b>(1), <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1)</p>
