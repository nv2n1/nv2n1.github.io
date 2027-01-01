---
title: "rose_aton(3)"
name: "rose_aton"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose_aton/"
description: "rose_aton, rose_ntoa, rose_cmp – ROSE Address manipulation routines"
---

<p>rose_aton, rose_ntoa, rose_cmp – ROSE Address manipulation routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netrose/rose.h&gt;
int rose_aton(const char *cp, char *inp);
char * rose_ntoa(rose_address *cp);
int rose_cmp(rose_address *a1, rose_address *a2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rose_aton</b>() converts the ROSE address <i>cp</i> from an ASCII representation into network format.</p>
<p>The <b>rose_ntoa</b>() converts the ROSE address <i>cp</i> that is network format to a string that is the ASCII representation of the address.</p>
<p>The <b>rose_cmp</b>() compares the two ROSE address <i>a1</i> and <i>a2</i> that are in network format.</p> <h2>RETURN VALUE</h2>
<p>The <b>rose_ntoa</b>() and <b>rose_aton</b>() functions return zero if all went OK, -1 if not.</p>
<p>The <b>rose_cmp</b>() returns 0 if addresses pointer by <i>a1</i> and <i>a2</i> are identical, 1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/4-netrom/">netrom</a></b>(4), <b><a href="/docs/linux/man/4-rose/">rose</a></b>(4)</p>
