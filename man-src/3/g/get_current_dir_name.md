---

title: "get_current_dir_name(3)"
name: "get_current_dir_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_current_dir_name/"
description: "getcwd, getwd, get_current_dir_name – get current working directory"
---

<p>getcwd, getwd, get_current_dir_name – get current working directory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
char *getcwd(size_t size;
             char buf[size], size_t size);
char *get_current_dir_name(void);
[[deprecated]] char *getwd(char buf[PATH_MAX]);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>get_current_dir_name():</p><pre><code>    _GNU_SOURCE</code></pre><p>getwd():</p><pre><code>    Since glibc 2.12:
        (_XOPEN_SOURCE &gt;= 500) &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200809L)
            || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19: */ _BSD_SOURCE
    Before glibc 2.12:
        _BSD_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p>These functions return a null-terminated string containing an absolute pathname that is the current working directory of the calling process. The pathname is returned as the function result and via the argument <i>buf</i>, if present.</p>
<p>The <b>getcwd</b>() function copies an absolute pathname of the current working directory to the array pointed to by <i>buf</i>, which is of length <i>size</i>.</p>
<p>If the length of the absolute pathname of the current working directory, including the terminating null byte, exceeds <i>size</i> bytes, NULL is returned, and <i>errno</i> is set to <b>ERANGE</b>; an application should check for this error, and allocate a larger buffer if necessary.</p>
<p>As an extension to the POSIX.1-2001 standard, glibc's <b>getcwd</b>() allocates the buffer dynamically using <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) if <i>buf</i> is NULL. In this case, the allocated buffer has the length <i>size</i> unless <i>size</i> is zero, when <i>buf</i> is allocated as big as necessary. The caller should <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the returned buffer.</p>
<p><b>get_current_dir_name</b>() will <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) an array big enough to hold the absolute pathname of the current working directory. If the environment variable <b>PWD</b> is set, and its value is correct, then that value will be returned. The caller should <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the returned buffer.</p>
<p><b>getwd</b>() does not <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) any memory. The <i>buf</i> argument should be a pointer to an array at least <b>PATH_MAX</b> bytes long. If the length of the absolute pathname of the current working directory, including the terminating null byte, exceeds <b>PATH_MAX</b> bytes, NULL is returned, and <i>errno</i> is set to <b>ENAMETOOLONG</b>. (Note that on some systems, <b>PATH_MAX</b> may not be a compile-time constant; furthermore, its value may depend on the filesystem, see <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3).) For portability and security reasons, use of <b>getwd</b>() is deprecated.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a pointer to a string containing the pathname of the current working directory. In the case of <b>getcwd</b>() and <b>getwd</b>() this is the same value as <i>buf</i>.</p>
<p>On failure, these functions return NULL, and <i>errno</i> is set to indicate the error. The contents of the array pointed to by <i>buf</i> are undefined on error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Permission to read or search a component of the filename was denied.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>buf</i> points to a bad address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>size</i> argument is zero and <i>buf</i> is not a null pointer.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>getwd</b>(): <i>buf</i> is NULL.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><b>getwd</b>(): The size of the null-terminated absolute pathname string exceeds <b>PATH_MAX</b> bytes.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The current working directory has been unlinked.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The <i>size</i> argument is less than the length of the absolute pathname of the working directory, including the terminating null byte. You need to allocate a bigger array and try again.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getcwd (), getwd ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>get_current_dir_name ()</td> <td>Thread safety</td> <td>MT-Safe env</td> </tr>
</table> <h2>VERSIONS</h2>
<p>POSIX.1-2001 leaves the behavior of <b>getcwd</b>() unspecified if <i>buf</i> is NULL.</p>
<p>POSIX.1-2001 does not define any errors for <b>getwd</b>().</p> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>On Linux, the kernel provides a <b>getcwd</b>() system call, which the functions described in this page will use if possible. The system call takes the same arguments as the library function of the same name, but is limited to returning at most <b>PATH_MAX</b> bytes. (Before Linux 3.12, the limit on the size of the returned pathname was the system page size. On many architectures, <b>PATH_MAX</b> and the system page size are both 4096 bytes, but a few architectures have a larger page size.) If the length of the pathname of the current working directory exceeds this limit, then the system call fails with the error <b>ENAMETOOLONG</b>. In this case, the library functions fall back to a (slower) alternative implementation that returns the full pathname.</p>
<p>Following a change in Linux 2.6.36, the pathname returned by the <b>getcwd</b>() system call will be prefixed with the string &quot;(unreachable)&quot; if the current directory is not below the root directory of the current process (e.g., because the process set a new filesystem root using <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) without changing its current directory into the new root). Such behavior can also be caused by an unprivileged user by changing the current directory into another mount namespace. When dealing with pathnames from untrusted sources, callers of the functions described in this page (before glibc 2.27) or the raw <b>getcwd</b>() system call should consider checking whether the returned pathname starts with '/' or '(' to avoid misinterpreting an unreachable path as a relative pathname.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>getcwd</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>get_current_dir_name</b>()</dt> 
<dd>GNU.</dd> 
<dt><b>getwd</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>getcwd</b>()</dt> 
<dd>POSIX.1-2001.</dd> 
<dt><b>getwd</b>()</dt> 
<dd>POSIX.1-2001, but marked LEGACY. Removed in POSIX.1-2008. Use <b>getcwd</b>() instead.</dd>
</dl>
<p>Under Linux, these functions make use of the <b>getcwd</b>() system call (available since Linux 2.1.92). On older systems they would query <i>/proc/self/cwd</i>. If both system call and proc filesystem are missing, a generic implementation is called. Only in that case can these calls fail under Linux with <b>EACCES</b>.</p> <h2>NOTES</h2>
<p>These functions are often used to save the location of the current working directory for the purpose of returning to it later. Opening the current directory (&quot;.&quot;) and calling <b><a href="/docs/linux/man/2-fchdir/">fchdir</a></b>(2) to return is usually a faster and more reliable alternative when sufficiently many file descriptors are available, especially on platforms other than Linux.</p> <h2>BUGS</h2>
<p>Since the Linux 2.6.36 change that added &quot;(unreachable)&quot; in the circumstances described above, the glibc implementation of <b>getcwd</b>() has failed to conform to POSIX and returned a relative pathname when the API contract requires an absolute pathname. With glibc 2.27 onwards this is corrected; calling <b>getcwd</b>() from such a pathname will now result in failure with <b>ENOENT</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pwd/">pwd</a></b>(1), <b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2), <b><a href="/docs/linux/man/2-fchdir/">fchdir</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)</p>
