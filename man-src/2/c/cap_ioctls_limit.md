---
title: "cap_ioctls_limit(2)"
name: "cap_ioctls_limit"
section: "2"
letter: "c"
url: "/docs/linux/man/2-cap_ioctls_limit/"
description: "cap_ioctls_limit, cap_ioctls_get – manage allowed ioctl commands"
---

<p><code>cap_ioctls_limit</code>, <code>cap_ioctls_get</code> – manage allowed ioctl commands</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/capsicum.h&gt;
int
cap_ioctls_limit(int fd, const unsigned long *cmds, size_t ncmds);
ssize_t
cap_ioctls_get(int fd, unsigned long *cmds, size_t maxcmds);</code></pre><h2>DESCRIPTION</h2>
<p>If a file descriptor is granted the <code>CAP_IOCTL</code> capability right, the list of allowed <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands can be selectively reduced (but never expanded) with the <code>cap_ioctls_limit</code>() system call. The <var>cmds</var> argument is an array of <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands and the <var>ncmds</var> argument specifies the number of elements in the array. There can be up to <var>256</var> elements in the array. Including an element that has been previously revoked will generate an error. After a successful call only those listed in the array may be used.</p>
<p>The list of allowed ioctl commands for a given file descriptor can be obtained with the <code>cap_ioctls_get</code>() system call. The <var>cmds</var> argument points at memory that can hold up to <var>maxcmds</var> values. The function populates the provided buffer with up to <var>maxcmds</var> elements, but always returns the total number of ioctl commands allowed for the given file descriptor. The total number of ioctls commands for the given file descriptor can be obtained by passing <code>NULL as the</code> <var>cmds</var> argument and <var>0</var> as the <var>maxcmds</var> argument. If all ioctl commands are allowed (<code>CAP_IOCTL</code> capability right is assigned to the file descriptor and the <code>cap_ioctls_limit</code>() system call was never called for this file descriptor), the <code>cap_ioctls_get</code>() system call will return <code>CAP_IOCTLS_ALL</code> and will not modify the buffer pointed to by the <var>cmds</var> argument.</p> <h2>RETURN VALUES</h2>
<p>The <code>cap_ioctls_limit</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p>
<p>The <code>cap_ioctls_get</code>() function, if successful, returns the total number of allowed ioctl commands or the value <code>CAP_IOCTLS_ALL</code> if all ioctls commands are allowed. On failure the value <var>-1</var> is returned and the global variable errno is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>cap_ioctls_limit</code>() succeeds unless:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid descriptor.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>cmds</var> argument points at an invalid address.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>ncmds</var> argument is greater than <var>256</var>.</dd> 
<dt>[<code>ENOTCAPABLE</code>]</dt> 
<dd><var>cmds</var> would expand the list of allowed <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands.</dd>
</dl>
<p><code>cap_ioctls_get</code>() succeeds unless:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid descriptor.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>cmds</var> argument points at invalid address.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cap_fcntls_limit(2), cap_rights_limit(2), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2)</p> <h2>HISTORY</h2>
<p>The <code>cap_ioctls_get</code>() and <code>cap_ioctls_limit</code>() system calls first appeared in FreeBSD 8.3. Support for capabilities and capabilities mode was developed as part of the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>This function was created by Pawel Jakub Dawidek &lt;<a href="mailto:pawel@dawidek.net">pawel@dawidek.net</a>&gt; under sponsorship of the FreeBSD Foundation.</p>
