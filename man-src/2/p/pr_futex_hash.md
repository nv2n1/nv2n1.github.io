---
title: "PR_FUTEX_HASH(2)"
name: "pr_futex_hash"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_futex_hash/"
description: "pr_futex_hash – configure the private futex hash"
---

<p>PR_FUTEX_HASH – configure the private futex hash</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_FUTEX_HASH, unsigned long op, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Configure the attributes for the underlying hash used by the <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) family of operations. The Linux kernel uses a hash to distribute the unrelated <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) requests to different data structures in order to reduce the lock contention. Unrelated requests are requests which are not related to one another because they use a different futex word. The data structure holds the in-kernel representation of the operation and keeps track of the current users which are enqueued and wait for a wake up. It also provides synchronisation of waiters against wakers. The size of the global hash is determined at boot time and is based on the number of CPUs in the system. Due to hash collision, two unrelated <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) requests can share the same hash bucket. This in turn can lead to delays of the <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) operation due to lock contention while accessing the data structure. These delays can be problematic on a real-time system since random processes can share in-kernel locks and it is not deterministic which process will be involved.</p>
<p>Linux 6.17 implements a process-wide private hash which is used by all <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) operations that specify the <b>FUTEX_PRIVATE_FLAG</b> option as part of the operation. Without any configuration the kernel will allocate 16 hash slots once the first thread has been created. If the process continues to create threads, the kernel will try to resize the private hash based on the number of threads and available CPUs in the system. The kernel will only increase the size and will make sure it does not exceed the size of the global hash.</p>
<p>The user can configure the size of the private hash which will also disable the automatic resize provided by the kernel.</p>
<p>The value in <i>op</i> is one of the options below.</p>
<dl> 
<dt><b>PR_FUTEX_HASH_GET_SLOTS</b></dt> 
 
<dt><b>PR_FUTEX_HASH_SET_SLOTS</b></dt> 

</dl> <h2>RETURN VALUE</h2>
<p>On success, these calls return a nonnegative value. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.17.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2), <b><a href="/docs/linux/man/2-pr_futex_hash_get_slots/">PR_FUTEX_HASH_GET_SLOTS</a></b>(2const), <b><a href="/docs/linux/man/2-pr_futex_hash_set_slots/">PR_FUTEX_HASH_SET_SLOTS</a></b>(2const)</p>
