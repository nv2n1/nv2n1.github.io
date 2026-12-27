---
title: "capng_apply(3)"
name: "capng_apply"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_apply/"
description: "capng_apply – apply the stored capabilities settings"
---

<p>capng_apply – apply the stored capabilities settings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_apply(capng_select_t set);</code></pre><h2>DESCRIPTION</h2>
<p>capng_apply will transfer the specified internal POSIX capabilities settings to the kernel. The options are CAPNG_SELECT_CAPS for the traditional capabilities, CAPNG_SELECT_BOUNDS for the bounding set, CAPNG_SELECT_BOTH if transferring both is desired, CAPNG_SELECT_AMBIENT if only operating on the ambient capabilities, or CAPNG_SELECT_ALL if applying all is desired.</p>
 <h2>RETURN VALUE</h2>
<p>This returns 0 on success and a negative value on failure. The values are:</p> <dl> 
<dt>-1 not initialized</dt> 
 
<dt>-2 CAPNG_SELECT_BOUNDS and failure to drop a bounding set capability</dt> 
 
<dt>-3 CAPNG_SELECT_BOUNDS and failure to re-read bounding set</dt> 
 
<dt>-4 CAPNG_SELECT_BOUNDS and process does not have CAP_SETPCAP</dt> 
 
<dt>-5 CAPNG_SELECT_CAPS and failure in capset syscall</dt> 
 
<dt>-6 CAPNG_SELECT_AMBIENT and process has no capabilities and failed clearing ambient capabilities</dt> 
 
<dt>-7 CAPNG_SELECT_AMBIENT and process has capabilities and failed clearing ambient capabilities</dt> 
 
<dt>-8 CAPNG_SELECT_AMBIENT and process has capabilities and failed setting an ambient capability</dt> 
 
<dt>-9 Unable to acquire process capabilities to check if CAP_SETPCAP is set.</dt> 

</dl>  <h2>NOTES</h2>
<p>If you are doing multi-threaded programming, calling this function will only set capabilities on the calling thread. All other threads are unaffected. If you want to set overall capabilities for a multi-threaded process, you will need to do that before creating any threads. See the capset syscall for more information on this topic.</p>
<p>Also, bits in the bounding set can only be dropped. You cannot set them. After dropping bounding set capabilities, the bounding set is synchronized with the kernel to reflect the true state in the kernel.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-capset/">capset</a></b>(2), <b>capng_update</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
