---
title: "loadwatch(1)"
name: "loadwatch"
section: "1"
letter: "l"
url: "/docs/linux/man/1-loadwatch/"
description: "loadwatch – run a program when machine is idle"
---

<p>loadwatch – run a program when machine is idle</p>
 <h2>SYNOPSIS</h2>
<pre><code>loadwatch [options] -p pid | [--] prog [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>loadwatch</b> either spawns a child process <i>prog</i> with the arguments <i>args</i> and controls it with all its process group, or takes control of an already running process with pid <i>pid</i> with all its process group.</p>
<p><b>loadwatch</b> allows the controlled processes to run while the load average remains below <i>high_limit</i>. Every <i>delay</i> seconds, <b>loadwatch</b> checks the load average. If the load is above <i>high_limit</i>, the child is suspended; the child is resumed when the load falls below <i>low_limit</i>.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-h</b> <i>high_limit</i></dt> 
<dd>A decimal value that sets the system load at which the child process will be suspended. (Default: 1.25)</dd> 
<dt><b>-l</b> <i>low_limit</i></dt> 
<dd>A decimal value that sets the system load at which the child process will be resumed. (Default: 0.25)</dd> 
<dt><b>-d</b> <i>delay</i></dt> 
<dd>An integral number of seconds that sets how often the system load will be checked. (Default: 10)</dd> 
<dt><b>-n</b> <i>copies</i></dt> 
<dd>An integer value that sets the number of copies of <i>prog</i> to run. (Default: 1)</dd> 
<dt><b>-u</b> <i>file</i></dt> 
<dd>Create a UNIX domain socket <i>file</i> for use by <b>lw-ctl</b>.</dd> 
<dt><b>-p</b> <i>pid</i></dt> 
<dd>The pid of the program that should be controlled by <b>loadwatch</b> (with all its process group).  </dd>
</dl> <h2>SEE ALSO</h2>
<p>lw-ctl(1), <a href="/docs/linux/man/1-nice/">nice</a>(1)</p>
 <h2>BUGS</h2>
<p>You should choose <i>low_limit</i> and <i>high_limit</i> carefully. When the load drops below <i>low_limit</i>, the process(es) will be resumed, and it should not, by itself, cause the load to raise above <i>high_limit</i>, or the whole will oscillate, periodically suspending and resuming the process(es).</p>
<p>Similarly, if several instances of loadwatch are running, they may resume their processes at the same time, leading to oscillations if the limits are not carefully chosen. Hence, each instance of loadwatch affects every other instance on the computer, and should not be considered in isolation.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Dale E. Martin &lt;dmartin@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was then updated by Nicolas Boullis &lt;nboullis@debian.org&gt;.</p>
