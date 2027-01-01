---
title: "closefrom(2)"
name: "closefrom"
section: "2"
letter: "c"
url: "/docs/linux/man/2-closefrom/"
description: "closefrom, close_range – delete open file descriptors"
---

<p><code>closefrom</code>, <code>close_range</code> – delete open file descriptors</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
void
closefrom(int lowfd);
int
close_range(u_int lowfd, u_int highfd, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>closefrom</code>() system call deletes all open file descriptors greater than or equal to <var>lowfd</var> from the per-process object reference table. Any errors encountered while closing file descriptors are ignored.</p>
<p>The <code>close_range</code>() system call deletes all open file descriptors between <var>lowfd</var> and <var>highfd</var> inclusive, clamped to the range of open file descriptors. Any errors encountered while closing file descriptors are ignored. There are currently no defined <var>flags</var>.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>close_range</code>() returns a value of 0. Otherwise, a value of -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>close_range</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>highfd</var> argument is lower than the <var>lowfd</var> argument.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid flag was set.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-close/">close</a>(2)</p> <h2>HISTORY</h2>
<p>The <code>closefrom</code>() function first appeared in FreeBSD 8.0.</p>
