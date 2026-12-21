---
title: "__clone2(2)"
name: "__clone2"
section: "2"
letter: "_"
url: "/docs/linux/man/2-__clone2/"
description: "clone2, __clone2 – create a child process"
---

<p>clone2, __clone2 – create a child process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>// glibc wrapper:
int __clone2(typeof(int (void *)) *fn,
             void *stack_base, size_t stack_size,
             int flags, void *arg, ...
          /* pid_t *parent_tid, struct user_desc *tls,
             pid_t *child_tid */ );
// System call:
long syscall(SYS_clone2, unsigned long flags, void *stack_base,
            int stack_size,         /* Size of stack */
            int *parent_tid, int *child_tid,
            unsigned long tls);</code></pre><h2>DESCRIPTION</h2>
<p>These interfaces are similar to <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) but for ia64.</p>
<p>These interfaces operate in the same way as <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), except that <i>stack_base</i> points to the lowest address of the child's stack area, and <i>stack_size</i> specifies the size of the stack pointed to by <i>stack_base</i>.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Linux (ia64).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2)</p>
