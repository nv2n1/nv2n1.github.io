---
title: "PR_FUTEX_HASH_SET_SLOTS(2)"
name: "pr_futex_hash_set_slots"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_futex_hash_set_slots/"
description: "pr_futex_hash_set_slots – set the size of the private hash"
---

<p>PR_FUTEX_HASH_SET_SLOTS – set the size of the private hash</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_FUTEX_HASH, PR_FUTEX_HASH_SET_SLOTS,
          unsigned long size, unsigned long flags);</code></pre><h2>DESCRIPTION</h2>
<p>Set the number of slots to use for the private hash.</p>
<dl> 
<dt><i>size</i></dt> 
<dd>Specify the size of private hash to allocate.</dd>
</dl> <dl> 
<dt><i>0</i></dt> 
<dd>Use the global hash. This is the behavior used before Linux 6.17.</dd> 
<dt><i>&gt;0</i></dt> 
<dd>Specify the number of slots to allocate. The value must be power of two, and the lowest possible value is 2. The upper limit depends on the available memory in the system. Each slot requires 64 bytes of memory. Kernels compiled with <i>CONFIG_PROVE_LOCKING</i> will consume more than that.</dd>
</dl> <dl> 
<dt><i>flags</i></dt> 

</dl>
<p>The argument must be 0.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An argument is invalid.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Failed to allocate memory.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>The global hash is in use and can not be changed.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.17.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_futex_hash/">PR_FUTEX_HASH</a></b>(2const)</p>
