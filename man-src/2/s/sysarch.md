---
title: "sysarch(2)"
name: "sysarch"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sysarch/"
description: "sysarch – architecture-dependent system call"
---

<p><code>sysarch</code> – architecture-dependent system call</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;machine/sysarch.h&gt;
int
sysarch(int number, void *args);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sysarch</code>() system call performs the architecture-dependent function specified by <var>number</var> with the arguments specified by the <var>args</var> pointer. The <var>args</var> argument is a pointer to a structure defining the actual arguments of the function. Symbolic constants and argument structures for the architecture-dependent functions can be found in the header file <code>&lt;machine/sysarch.h&gt;</code>.</p>
<p>The <code>sysarch</code>() system call should never be called directly by user programs. Instead, they should access its functions using the architecture-dependent library.</p> <h2>RETURN VALUES</h2>
<p>See the manual pages for specific architecture-dependent system calls for information about their return values.</p> <h2>SEE ALSO</h2>
<p>i386_get_ioperm(2), i386_get_ldt(2), i386_vm86(2)</p> <h2>HISTORY</h2>
<p>This manual page was taken from NetBSD.</p>
