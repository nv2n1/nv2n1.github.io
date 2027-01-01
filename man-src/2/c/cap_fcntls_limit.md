---
title: "cap_fcntls_limit(2)"
name: "cap_fcntls_limit"
section: "2"
letter: "c"
url: "/docs/linux/man/2-cap_fcntls_limit/"
description: "cap_fcntls_limit, cap_fcntls_get – manage allowed fcntl commands"
---

<p><code>cap_fcntls_limit</code>, <code>cap_fcntls_get</code> – manage allowed fcntl commands</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/capsicum.h&gt;
int
cap_fcntls_limit(int fd, uint32_t fcntlrights);
int
cap_fcntls_get(int fd, uint32_t *fcntlrightsp);</code></pre><h2>DESCRIPTION</h2>
<p>If a file descriptor is granted the <code>CAP_FCNTL</code> capability right, the list of allowed <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) commands can be selectively reduced (but never expanded) with the <code>cap_fcntls_limit</code>() system call.</p>
<p>A bitmask of allowed fcntls commands for a given file descriptor can be obtained with the <code>cap_fcntls_get</code>() system call.</p> <h2>FLAGS</h2>
<p>The following flags may be specified in the <var>fcntlrights</var> argument or returned in the <var>fcntlrightsp</var> argument:</p>
<dl> 
<dt><code>CAP_FCNTL_GETFL</code></dt> 
<dd>Permit <code>F_GETFL</code> command.</dd> 
<dt><code>CAP_FCNTL_SETFL</code></dt> 
<dd>Permit <code>F_SETFL</code> command.</dd> 
<dt><code>CAP_FCNTL_GETOWN</code></dt> 
<dd>Permit <code>F_GETOWN</code> command.</dd> 
<dt><code>CAP_FCNTL_SETOWN</code></dt> 
<dd>Permit <code>F_SETOWN</code> command.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>cap_fcntls_limit</code>() succeeds unless:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid descriptor.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid flag has been passed in <var>fcntlrights</var>.</dd> 
<dt>[<code>ENOTCAPABLE</code>]</dt> 
<dd><var>fcntlrights</var> would expand the list of allowed <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) commands.</dd>
</dl>
<p><code>cap_fcntls_get</code>() succeeds unless:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid descriptor.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>fcntlrightsp</var> argument points at an invalid address.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cap_ioctls_limit(2), cap_rights_limit(2), <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2)</p> <h2>HISTORY</h2>
<p>The <code>cap_fcntls_get</code>() and <code>cap_fcntls_limit</code>() system calls first appeared in FreeBSD 8.3. Support for capabilities and capabilities mode was developed as part of the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>This function was created by Pawel Jakub Dawidek &lt;<a href="mailto:pawel@dawidek.net">pawel@dawidek.net</a>&gt; under sponsorship of the FreeBSD Foundation.</p>
