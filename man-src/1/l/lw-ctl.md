---
title: "lw-ctl(1)"
name: "lw-ctl"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lw-ctl/"
description: "lw-ctl – send commands to a running loadwatch"
---

<p>lw-ctl – send commands to a running <b>loadwatch</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>lw-ctl file command</code></pre><h2>DESCRIPTION</h2>
<p><b>lw-ctl</b> sends commands to a running <b>loadwatch</b>. You can instruct <b>loadwatch</b> to enter one of three states, <b>RUN</b>, <b>STOP</b>, or <b>WATCH</b>.</p>

<p>The parameters are:</p>

<dl> 
<dt><i>file</i></dt> 
<dd>The UNIX domain socket that <b>loadwatch</b> is listening to.  </dd> 
<dt><i>command</i></dt> 
<dd>One of:  </dd>
</dl> <dl> 
<dt><b>RUN</b></dt> 
<dd>Allow the child process to run regardless of system load.  </dd> 
<dt><b>STOP</b></dt> 
<dd>Suspend the child process regardless of system load.  </dd> 
<dt><b>WATCH</b></dt> 
<dd>Return to normal mode, where the system load determines if the program is allowed to run.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>loadwatch(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Nicolas Boullis &lt;nboullis@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
