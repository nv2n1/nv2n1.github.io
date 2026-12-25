---
title: "PR_FUTEX_HASH_GET_SLOTS(2)"
name: "pr_futex_hash_get_slots"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_futex_hash_get_slots/"
description: "pr_futex_hash_get_slots – return the size of the private hash"
---

<p>PR_FUTEX_HASH_GET_SLOTS – return the size of the private hash</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_FUTEX_HASH, PR_FUTEX_HASH_GET_SLOTS);</code></pre><h2>DESCRIPTION</h2>
<p>Return the current size of the private hash.</p> <h2>RETURN VALUE</h2>
<p>A value of 0 means that a private hash has not been allocated and the global hash is in use.</p>
<p>A value &gt;0 specifies the size of the private hash.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.17.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_futex_hash/">PR_FUTEX_HASH</a></b>(2const)</p>
