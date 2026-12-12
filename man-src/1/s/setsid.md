---

title: "setsid(1)"
name: "setsid"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setsid/"
description: "setsid – run a program in a new session"
---

<p> setsid &#8211; run a program in a new session </p>
<h2>SYNOPSIS</h2>
<p> <code>setsid</code> [options] <i>program</i> [<i>arguments</i>]</p>
<h2>DESCRIPTION</h2>
<p> <code>setsid</code> runs a program in a new session. The command calls <code><a href="/docs/linux/man/2-fork/">fork</a></code>(2) if already a process group leader. Otherwise, it executes a program in the current process. This default behavior is possible to override by the <code>--fork</code> option.</p>
<h2>OPTIONS</h2>
<p> <code>-c</code>, <code>--ctty</code></p>
<dl>
<dd> Set the controlling terminal to the current one.</dd></dl>
<p> <code>-f</code>, <code>--fork</code></p>
<dl>
<dd> Always create a new process.</dd></dl>
<p> <code>-w</code>, <code>--wait</code></p>
<dl>
<dd> Wait for the execution of the program to end, and return the exit status of this program as the exit status of <code>setsid</code>.</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Display version information and exit.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Display help text and exit.</dd></dl>
<h2>AUTHORS</h2>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/2-setsid/">setsid</a></code>(2)</p>
<h2>REPORTING BUGS</h2>
<p> For bug reports, use the issue tracker at <i></i> &lt;<a rel="nofollow" href="https://github.com/karelzak/util-linux/issues">https://github.com/karelzak/util-linux/issues</a>&gt;.</p>
<h2>AVAILABILITY</h2>
<p> The <code>setsid</code> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;<a rel="nofollow" href="https://www.kernel.org/pub/linux/utils/util-linux/">https://www.kernel.org/pub/linux/utils/util-linux/</a>&gt;. </p>
