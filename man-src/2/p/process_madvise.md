---
title: "process_madvise(2)"
name: "process_madvise"
section: "2"
letter: "p"
url: "/docs/linux/man/2-process_madvise/"
description: "process_madvise – give advice about use of memory to a process"
---

<p>process_madvise – give advice about use of memory to a process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
ssize_t process_madvise(size_t n;
                        int pidfd, const struct iovec iovec[n],
                        size_t n, int advice, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>process_madvise</b>() system call is used to give advice or directions to the kernel about the address ranges of another process or of the calling process. It provides the advice for the address ranges described by <i>iovec</i> and <i>n</i>. The goal of such advice is to improve system or application performance.</p>
<p>The <i>pidfd</i> argument is a PID file descriptor (see <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2)) that specifies the process to which the advice is to be applied.</p>
<p>The pointer <i>iovec</i> points to an array of <i>iovec</i> structures, described in <b><a href="/docs/linux/man/3-iovec/">iovec</a></b>(3type).</p>
<p><i>n</i> specifies the number of elements in the array of <i>iovec</i> structures. This value must be less than or equal to <b>IOV_MAX</b> (defined in <i>&lt;limits.h&gt;</i> or accessible via the call <i>sysconf(_SC_IOV_MAX)</i>).</p>
<p>If manipulating another process, or before Linux 6.13, the <i>advice</i> argument is one of the following values:</p>
<dl> 
<dt><b>MADV_COLD</b></dt> 
<dd>See <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2).</dd> 
<dt><b>MADV_COLLAPSE</b></dt> 
<dd>See <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2).</dd> 
<dt><b>MADV_PAGEOUT</b></dt> 
<dd>See <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2).</dd> 
<dt><b>MADV_WILLNEED</b></dt> 
<dd>See <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2).</dd>
</dl>
<p>Since Linux 6.13, when manipulating the calling process, any advice flag is permitted.</p>
<p>The <i>flags</i> argument is reserved for future use; currently, this argument must be specified as 0.</p>
<p>The <i>n</i> and <i>iovec</i> arguments are checked before applying any advice. If <i>n</i> is too big, or <i>iovec</i> is invalid, then an error will be returned immediately and no advice will be applied.</p>
<p>The advice might be applied to only a part of <i>iovec</i> if one of its elements points to an invalid memory region in the remote process. No further elements will be processed beyond that point. (See the discussion regarding partial advice in RETURN VALUE.)</p>
<p>Since Linux 5.12, permission to apply advice to another process is governed by ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> check (see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2)); in addition, because of the performance implications of applying the advice, the caller must have the <b>CAP_SYS_NICE</b> capability (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>process_madvise</b>() returns the number of bytes advised. This return value may be less than the total number of requested bytes, if an error occurred after some <i>iovec</i> elements were already processed. The caller should check the return value to determine whether a partial advice occurred.</p>
<p>On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>pidfd</i> is not a valid PID file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The memory described by <i>iovec</i> is outside the accessible address space of the process referred to by <i>pidfd</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is not 0.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The sum of the <i>iov_len</i> values of <i>iovec</i> overflows a <i>ssize_t</i> value.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>n</i> is too large.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Could not allocate memory for internal copies of the <i>iovec</i> structures.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have permission to access the address space of the process <i>pidfd</i>.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The target process does not exist (i.e., it has terminated and been waited on).</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) for <i>advice</i>-specific errors.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.10, glibc 2.36.</p>
<p>Support for this system call is optional, depending on the setting of the <b>CONFIG_ADVISE_SYSCALLS</b> configuration option.</p>
<p>When this system call first appeared in Linux 5.10, permission to apply advice to another process was entirely governed by ptrace access mode <b>PTRACE_MODE_ATTACH_FSCREDS</b> check (see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2)). This requirement was relaxed in Linux 5.12 so that the caller didn't require full control over the target process.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2), <b><a href="/docs/linux/man/2-process_vm_readv/">process_vm_readv</a></b>(2), <b>process_vm_write</b>(2)</p>
