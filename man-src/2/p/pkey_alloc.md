---

title: "pkey_alloc(2)"
name: "pkey_alloc"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pkey_alloc/"
description: "pkey_alloc, pkey_free – allocate or free a protection key"
---

<p>pkey_alloc, pkey_free – allocate or free a protection key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;sys/mman.h&gt;
int pkey_alloc(unsigned int flags, unsigned int access_rights);
int pkey_free(int pkey);</code></pre><h2>DESCRIPTION</h2>
<p><b>pkey_alloc</b>() allocates a protection key (pkey) and allows it to be passed to <b><a href="/docs/linux/man/2-pkey_mprotect/">pkey_mprotect</a></b>(2).</p>
<p>The <b>pkey_alloc</b>() <i>flags</i> is reserved for future use and currently must always be specified as 0.</p>
<p>The <b>pkey_alloc</b>() <i>access_rights</i> argument may contain zero or more disable operations:</p>
<dl> 
<dt><b>PKEY_DISABLE_ACCESS</b></dt> 
<dd>Disable all data access to memory covered by the returned protection key.</dd> 
<dt><b>PKEY_DISABLE_WRITE</b></dt> 
<dd>Disable write access to memory covered by the returned protection key.</dd>
</dl>
<p><b>pkey_free</b>() frees a protection key and makes it available for later allocations. After a protection key has been freed, it may no longer be used in any protection-key-related operations.</p>
<p>An application should not call <b>pkey_free</b>() on any protection key which has been assigned to an address range by <b><a href="/docs/linux/man/2-pkey_mprotect/">pkey_mprotect</a></b>(2) and which is still in use. The behavior in this case is undefined and may result in an error.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pkey_alloc</b>() returns a positive protection key value. On success, <b>pkey_free</b>() returns zero. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>pkey</i>, <i>flags</i>, or <i>access_rights</i> is invalid.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>(<b>pkey_alloc</b>()) All protection keys available for the current process have been allocated. The number of keys available is architecture-specific and implementation-specific and may be reduced by kernel-internal use of certain keys. There are currently 15 keys available to user programs on x86.</dd>
<dd>This error will also be returned if the processor or operating system does not support protection keys. Applications should always be prepared to handle this error, since factors outside of the application's control can reduce the number of available pkeys.</dd></dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.9, glibc 2.27.</p> <h2>NOTES</h2>
<p><b>pkey_alloc</b>() is always safe to call regardless of whether or not the operating system supports protection keys. It can be used in lieu of any other mechanism for detecting pkey support and will simply fail with the error <b>ENOSPC</b> if the operating system has no pkey support.</p>
<p>The kernel guarantees that the contents of the hardware rights register (PKRU) will be preserved only for allocated protection keys. Any time a key is unallocated (either before the first call returning that key from <b>pkey_alloc</b>() or after it is freed via <b>pkey_free</b>()), the kernel may make arbitrary changes to the parts of the rights register affecting access to that key.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/7-pkeys/">pkeys</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-pkey_mprotect/">pkey_mprotect</a></b>(2), <b><a href="/docs/linux/man/7-pkeys/">pkeys</a></b>(7)</p>
