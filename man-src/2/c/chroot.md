---

title: "chroot(2)"
name: "chroot"
section: "2"
letter: "c"
url: "/docs/linux/man/2-chroot/"
description: "chroot – change root directory"
---

<p>chroot – change root directory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int chroot(const char *path);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>chroot():</p><pre><code>    Since glibc 2.2.2:
        _XOPEN_SOURCE &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200112L)
            || /* Since glibc 2.20: */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19: */ _BSD_SOURCE
    Before glibc 2.2.2:
        none</code></pre><h2>DESCRIPTION</h2>
<p><b>chroot</b>() changes the root directory of the calling process to that specified in <i>path</i>. This directory will be used for pathnames beginning with <i>/</i>. The root directory is inherited by all children of the calling process.</p>
<p>Only a privileged process (Linux: one with the <b>CAP_SYS_CHROOT</b> capability in its user namespace) may call <b>chroot</b>().</p>
<p>This call changes an ingredient in the pathname resolution process and does nothing else. In particular, it is not intended to be used for any kind of security purpose, neither to fully sandbox a process nor to restrict filesystem system calls. In the past, <b>chroot</b>() has been used by daemons to restrict themselves prior to passing paths supplied by untrusted users to system calls such as <b><a href="/docs/linux/man/2-open/">open</a></b>(2). However, if a folder is moved out of the chroot directory, an attacker can exploit that to get out of the chroot directory as well. The easiest way to do that is to <b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2) to the to-be-moved directory, wait for it to be moved out, then open a path like ../../../etc/passwd.</p>
<p>A slightly trickier variation also works under some circumstances if <b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2) is not permitted. If a daemon allows a &quot;chroot directory&quot; to be specified, that usually means that if you want to prevent remote users from accessing files outside the chroot directory, you must ensure that folders are never moved out of it.</p>
<p>This call does not change the current working directory, so that after the call '<i>.</i>' can be outside the tree rooted at '<i>/</i>'. In particular, the superuser can escape from a &quot;chroot jail&quot; by doing:</p>

<pre>mkdir foo;
chroot foo;
cd ..;
</pre><p>This call does not close open file descriptors, and such file descriptors may allow access to files outside the chroot tree.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Depending on the filesystem, other errors can be returned. The more general errors are listed below:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied on a component of the path prefix. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside your accessible address space.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in resolving <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> is too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The file does not exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of <i>path</i> is not a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller has insufficient privilege.</dd>
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4, 4.4BSD, SUSv1 (marked TO BE WITHDRAWN), SUSv2 (marked LEGACY). This function is not part of POSIX.1-2001.</p> <h2>NOTES</h2>
<p>A child process created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits its parent's root directory. The root directory is left unchanged by <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>The magic symbolic link, <i>/proc/</i>pid<i>/root</i>, can be used to discover a process's root directory; see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for details.</p>
<p>FreeBSD has a stronger <b>jail</b>() system call.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chroot/">chroot</a></b>(1), <b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2), <b><a href="/docs/linux/man/2-pivot_root/">pivot_root</a></b>(2), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/8-switch_root/">switch_root</a></b>(8)</p>
