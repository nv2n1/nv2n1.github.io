---
title: "lat_proc(8)"
name: "lat_proc"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_proc/"
description: "lat_proc – process creation tests"
---

<p>lat_proc – process creation tests</p> <h2>SYNOPSIS</h2>
<pre><code>lat_proc [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] procedure|fork|exec|shell</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_proc</b> creates processes in three different forms, each more expensive than the last. The purposes is to measure the time that it takes to create a basic thread of control.</p>
<p>The forms are listed and described below:</p>
<dl> 
<dt>Process fork+exit</dt> 
<dd>The time it takes to split a process into two (nearly) identical copies and have one exit. This is how new processes are created but is not very useful since both processes are doing the same thing.</dd> 
<dt>Process fork+execve</dt> 
<dd>The time it takes to create a new process and have that new process run a new program. This is the inner loop of all shells (command interpreters).</dd> 
<dt>Process fork+/bin/sh -c</dt> 
<dd>The time it takes to create a new process and have that new process run a new program by asking the system shell to find that program and run it. This is how the C library interface called <b>system</b> is implemented. It is the most general and the most expensive.</dd>
</dl> <h2>OUTPUT</h2>
<p>Output is in microseconds per operation like so:</p>

<pre>Process fork+exit: 6054 microseconds
Process fork+execve: 11212 microseconds
Process fork+/bin/sh -c: 44346 microseconds
</pre> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
