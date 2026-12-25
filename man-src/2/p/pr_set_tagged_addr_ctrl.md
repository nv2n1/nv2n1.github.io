---
title: "PR_SET_TAGGED_ADDR_CTRL(2)"
name: "pr_set_tagged_addr_ctrl"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_tagged_addr_ctrl/"
description: "pr_set_tagged_addr_ctrl – control support for passing tagged user-space addresses to the kernel"
---

<p>PR_SET_TAGGED_ADDR_CTRL – control support for passing tagged user-space addresses to the kernel</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_TAGGED_ADDR_CTRL, long mode, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Controls support for passing tagged user-space addresses to the kernel (i.e., addresses where bits 56—63 are not all zero).</p>
<p>The level of support is selected by <i>support</i>, which can be one of the following:</p>
<dl> 
<dt><b>0L</b></dt> 
<dd>Addresses that are passed for the purpose of being dereferenced by the kernel must be untagged.</dd> 
<dt><b>PR_TAGGED_ADDR_ENABLE</b></dt> 
<dd>Addresses that are passed for the purpose of being dereferenced by the kernel may be tagged, with the exceptions summarized below.</dd>
</dl>
<p>On success, the mode specified in <i>mode</i> is set for the calling thread.</p>
<p>If <i>prctl(PR_SET_TAGGED_ADDR_CTRL, 0L, 0L, 0L, 0L)</i> fails with <b>EINVAL</b>, then all addresses passed to the kernel must be untagged.</p>
<p>Irrespective of which mode is set, addresses passed to certain interfaces must always be untagged:</p>
<dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/2-brk/">brk</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2), <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2), and the <i>new_address</i> argument of <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2).</dd> 
 
<dd>(Prior to Linux 5.6 these accepted tagged addresses, but the behavior may not be what you expect. Don't rely on it.)</dd> 
<dt>•</dt> 
<dd>‘polymorphic’ interfaces that accept pointers to arbitrary types cast to a <i>void *</i> or other generic type, specifically <b>prctl</b>(), <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), and in general <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) (only certain specific <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) options allow tagged addresses).</dd>
</dl>
<p>This list of exclusions may shrink when moving from one kernel version to a later kernel version. While the kernel may make some guarantees for backwards compatibility reasons, for the purposes of new software the effect of passing tagged addresses to these interfaces is unspecified.</p>
<p>The mode set by this call is inherited across <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2). The mode is reset by <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) to 0 (i.e., tagged addresses not permitted in the user/kernel ABI).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is invalid or unsupported.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>This feature is disabled via <i>/proc/sys/abi/tagged_addr_disabled</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/proc/sys/abi/tagged_addr_disabled</i></dt> 

</dl> <h2>STANDARDS</h2>
<p>Linux. arm64 only.</p> <h2>HISTORY</h2>
<p>Linux 5.4 (arm64).</p> <h2>CAVEATS</h2>
<p>This call is primarily intended for use by the run-time environment. A successful <b>PR_SET_TAGGED_ADDR_CTRL</b> call elsewhere may crash the calling process. The conditions for using it safely are complex and system-dependent. Don't use it unless you know what you are doing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_tagged_addr_ctrl/">PR_SET_TAGGED_ADDR_CTRL</a></b>(2const)</p>
<p>For more information, see the kernel source file <i>Documentation/arm64/tagged-address-abi.rst</i>.</p>
