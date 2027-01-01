---
title: "__syscall(2)"
name: "__syscall"
section: "2"
letter: "_"
url: "/docs/linux/man/2-__syscall/"
description: "syscall, __syscall – indirect system call"
---

<p><code>syscall</code>, <code>__syscall</code> – indirect system call</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;
#include &lt;unistd.h&gt;
int
syscall(int number, ...);
off_t
__syscall(quad_t number, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>syscall</code>() function performs the system call whose assembly language interface has the specified <var>number</var> with the specified arguments. Symbolic constants for system calls can be found in the header file <code>&lt;sys/syscall.h&gt;</code>. The <code>__syscall</code>() form should be used when one or more of the arguments is a 64-bit argument to ensure that argument alignment is correct. This system call is useful for testing new system calls that do not have entries in the C library.</p> <h2>RETURN VALUES</h2>
<p>The return values are defined by the system call being invoked. In general, a 0 return value indicates success. A -1 return value indicates an error, and an error code is stored in <var>errno</var>.</p> <h2>HISTORY</h2>
<p>The <code>syscall</code>() function appeared in 4.0BSD.</p> <h2>BUGS</h2>
<p>There is no way to simulate system calls that have multiple return values such as <a href="/docs/linux/man/2-pipe/">pipe</a>(2).</p>
