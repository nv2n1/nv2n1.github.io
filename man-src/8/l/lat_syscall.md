---
title: "lat_syscall(8)"
name: "lat_syscall"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_syscall/"
description: "lat_syscall – time simple entry into the operating system"
---

<p>lat_syscall – time simple entry into the operating system</p> <h2>SYNOPSIS</h2>
<pre><code>lat_syscall [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] null|read|write|stat|fstat|open [ file ]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>null</dt> 
<dd>measures how long it takes to do <i>getppid</i>(). We chose <i>getppid</i>() because in all UNIX variants we are aware of, it requires a round-trip to/from kernel space and the actual work required inside the kernel is small and bounded.</dd> 
<dt>read</dt> 
<dd>measures how long it takes to read one byte from <b>/dev/zero</b>. Note that some operating systems do not support <b>/dev/zero</b>.</dd> 
<dt>write</dt> 
<dd>times how long it takes to write one byte to <b>/dev/null</b>. This is useful as a lower bound cost on anything that has to interact with the operating system.</dd> 
<dt>stat</dt> 
<dd>measures how long it takes to <i>stat</i>() a file whose inode is already cached.</dd> 
<dt>fstat</dt> 
<dd>measures how long it takes to <i>fstat</i>() an open file whose inode is already cached.</dd> 
<dt>open</dt> 
<dd>measures how long it takes to <i>open</i>() and then <i>close()</i> a file.</dd>
</dl> <h2>OUTPUT</h2>
<p>Output format is</p>
<p><b>Null syscall: 67 microseconds</b></p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
