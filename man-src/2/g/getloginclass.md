---
title: "getloginclass(2)"
name: "getloginclass"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getloginclass/"
description: "getloginclass, setloginclass – get/set login class"
---

<p><code>getloginclass</code>, <code>setloginclass</code> – get/set login class</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int
getloginclass(char *name, size_t len);
int
setloginclass(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getloginclass</code>() routine returns the login class name associated with the calling process, as previously set by <code>setloginclass</code>(). The caller must provide the buffer <var>name</var> with length <var>len</var> bytes to hold the result. The buffer should be at least <code>MAXLOGNAME</code> bytes in length.</p>
<p>The <code>setloginclass</code>() system call sets the login class of the calling process to <var>name</var>. This system call is restricted to the super-user, and is normally used only when a new session is being created on behalf of the named user (for example, at login time, or when a remote shell is invoked). Processes inherit login class from their parents.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The following errors may be returned by these calls:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>name</var> argument gave an invalid address.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>name</var> argument pointed to a string that was too long. Login class names are limited to <code>MAXLOGNAME</code> (from <code>&lt;sys/param.h&gt;</code>) characters, currently 33 including null.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The caller tried to set the login class and was not the super-user.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The size of the buffer is smaller than the result to be returned.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ps/">ps</a>(1), setusercontext(3), login.conf(5), rctl(8)</p> <h2>HISTORY</h2>
<p>The <code>getloginclass</code>() and <code>setloginclass</code>() system calls first appeared in FreeBSD 9.0.</p>
