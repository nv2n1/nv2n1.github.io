---

title: "globus_rmutexattr_t(3)"
name: "globus_rmutexattr_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_rmutexattr_t/"
description: "globus_thread_rmutex.h – Recursive Mutex."
---

<p>globus_thread_rmutex.h – Recursive Mutex.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_common_include.h'
#include 'globus_thread.h'</code></pre><h3>Data Structures</h3><p>struct globus_rmutex_t Recursive Mutex.</p><h3>Typedefs</h3><pre><code>typedef int globus_rmutexattr_t
Recursive mutex attribute.</code></pre><h3>Functions</h3><p>int globus_rmutex_init (globus_rmutex_t *rmutex, globus_rmutexattr_t *attr) Initialize a recursive mutex. int globus_rmutex_lock (globus_rmutex_t *rmutex) Lock a recursive mutex. int globus_rmutex_unlock (globus_rmutex_t *rmutex) Unlock a recursive mutex. int globus_rmutex_destroy (globus_rmutex_t *rmutex) Destroy a recursive mutex.</p><h2>Detailed Description</h2>
<p>Recursive Mutex.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
