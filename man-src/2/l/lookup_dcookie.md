---

title: "lookup_dcookie(2)"
name: "lookup_dcookie"
section: "2"
letter: "l"
url: "/docs/linux/man/2-lookup_dcookie/"
description: "lookup_dcookie – return a directory entry's path"
---

<p>lookup_dcookie – return a directory entry's path</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(size_t size;
            SYS_lookup_dcookie, uint64_t cookie, char buffer[size],
            size_t size);</code></pre><p>Note: glibc provides no wrapper for lookup_dcookie(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>Look up the full path of the directory entry specified by the value <i>cookie</i>. The cookie is an opaque identifier uniquely identifying a particular directory entry. The buffer given is filled in with the full path of the directory entry.</p>
<p>For <b>lookup_dcookie</b>() to return successfully, the kernel must still hold a cookie reference to the directory entry.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>lookup_dcookie</b>() returns the length of the path string copied into the buffer. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>The buffer was not valid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel has no registered cookie/directory entry mappings at the time of lookup, or the cookie does not refer to a valid directory entry.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The name could not fit in the buffer.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel could not allocate memory for the temporary buffer holding the path.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The process does not have the capability <b>CAP_SYS_ADMIN</b> required to look up cookie values.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The buffer was not large enough to hold the path of the directory entry.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.5.43.</p>
<p>The <b>ENAMETOOLONG</b> error was added in Linux 2.5.70.</p> <h2>NOTES</h2>
<p><b>lookup_dcookie</b>() is a special-purpose system call, currently used only by the <b><a href="/docs/linux/man/1-oprofile/">oprofile</a></b>(1) profiler. It relies on a kernel driver to register cookies for directory entries.</p>
<p>The path returned may be suffixed by the string &quot; (deleted)&quot; if the directory entry has been removed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oprofile/">oprofile</a></b>(1)</p>
