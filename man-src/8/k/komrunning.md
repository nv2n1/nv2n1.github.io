---
title: "komrunning(8)"
name: "komrunning"
section: "8"
letter: "k"
url: "/docs/linux/man/8-komrunning/"
description: "KOMMRUNNING – program to control if the LysKOM server is running"
---

<p>KOMMRUNNING – program to control if the LysKOM server is running</p> <h2>SYNOPSIS</h2>
<pre><code>komrunning [-c config-file] [-v|-V] [start|stop]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>kommrunning</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has documentation in the GNU Info format; see below.</p>
<p><i>komrunning</i> controls the state of the LysKOM server, together with the <b>updateLysKOM</b> program, which is run via cron.</p> <h2>OPTIONS</h2>
<p><b>komrunning</b>, when invoked with no arguments, reports whether <i>lyskomd</i> is currently running or not, and whether it should be running or not. <b>komrunning start</b> attempts to start <i>lyskomd</i>. <b>komrunning stop</b> attempts to stop lyskomd, and it will not return until the server has saved its database and exited.</p>
<p><i>komrunning</i> uses the same configuration file as <i>lyskomd</i>. You can use <i>-c config-file</i> to override the compiled-in default. Note, however, that this option is not passed along to <i>updateLysKOM</i> if <i>komrunning</i> invokes it, so the option should be used with extreme caution.</p>
<p><b>-v</b> and <b>-V</b> causes <i>komrunning</i> to report its version number and exit.</p> <h2>SEE ALSO</h2>
<p><b>dbck</b>(8), <b>lyskomd</b>(8), <b>updateLysKOM</b>(8).</p>
<p>The program is documented fully by <i>lyskomd Reference Manual</i>, available via the Info system.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Peter Krefting &lt;peterk@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
