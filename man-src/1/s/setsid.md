---

title: "setsid(1)"
name: "setsid"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setsid/"
description: "setsid – run a program in a new session"
---

<p>setsid – run a program in a new session</p> <h2>SYNOPSIS</h2>
<pre><code>setsid [options] program [arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>setsid</b> runs a program in a new session. The command calls <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) if already a process group leader. Otherwise, it executes a program in the current process. This default behavior is possible to override by the <b>--fork</b> option.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--ctty</b></p>
<p>Set the controlling terminal to the current one.</p>
<p><b>-f</b>, <b>--fork</b></p>
<p>Always create a new process.</p>
<p><b>-w</b>, <b>--wait</b></p>
<p>Wait for the execution of the program to end, and return the exit status of this program as the exit status of <b>setsid</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>AUTHORS</h2>
<p><i>Rick Sladkey</i> &lt;jrs@world.std.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>setsid</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
