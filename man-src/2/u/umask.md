---

title: "umask(2)"
name: "umask"
section: "2"
letter: "u"
url: "/docs/linux/man/2-umask/"
description: "umask – set file mode creation mask"
---

<p>umask – set file mode creation mask</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
mode_t umask(mode_t mask);</code></pre><h2>DESCRIPTION</h2>
<p><b>umask</b>() sets the calling process's file mode creation mask (umask) to <i>mask</i> &amp; 0777 (i.e., only the file permission bits of <i>mask</i> are used), and returns the previous value of the mask.</p>
<p>The umask is used by <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2), and other system calls that create files to modify the permissions placed on newly created files or directories. Specifically, permissions in the umask are turned off from the <i>mode</i> argument to <b><a href="/docs/linux/man/2-open/">open</a></b>(2) and <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2).</p>
<p>Alternatively, if the parent directory has a default ACL (see <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5)), the umask is ignored, the default ACL is inherited, the permission bits are set based on the inherited ACL, and permission bits absent in the <i>mode</i> argument are turned off. For example, the following default ACL is equivalent to a umask of 022:</p>

<pre>u::rwx,g::r-x,o::r-x
</pre><p>Combining the effect of this default ACL with a <i>mode</i> argument of 0666 (rw-rw-rw-), the resulting file permissions would be 0644 (rw-r--r--).</p>
<p>The constants that should be used to specify <i>mask</i> are described in <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7).</p>
<p>The typical default value for the process umask is <b>S_IWGRP</b> | <b>S_IWOTH</b> (octal 022). In the usual case where the <i>mode</i> argument to <b><a href="/docs/linux/man/2-open/">open</a></b>(2) is specified as:</p>

<pre><b>S_IRUSR</b> | <b>S_IWUSR</b> | <b>S_IRGRP</b> | <b>S_IWGRP</b> | <b>S_IROTH</b> | <b>S_IWOTH</b>
</pre><p>(octal 0666) when creating a new file, the permissions on the resulting file will be:</p>

<pre><b>S_IRUSR</b> | <b>S_IWUSR</b> | <b>S_IRGRP</b> | <b>S_IROTH</b>
</pre><p>(because 0666 &amp; ~022 = 0644; i.e., rw-r--r--).</p> <h2>RETURN VALUE</h2>
<p>This system call always succeeds and the previous value of the mask is returned.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>NOTES</h2>
<p>A child process created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits its parent's umask. The umask is left unchanged by <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>It is impossible to use <b>umask</b>() to fetch a process's umask without at the same time changing it. A second call to <b>umask</b>() would then be needed to restore the umask. The nonatomicity of these two steps provides the potential for races in multithreaded programs.</p>
<p>Since Linux 4.7, the umask of any process can be viewed via the <i>Umask</i> field of <i>/proc/</i>pid<i>/status</i>. Inspecting this field in <i>/proc/self/status</i> allows a process to retrieve its umask without at the same time changing it.</p>
<p>The umask setting also affects the permissions assigned to POSIX IPC objects (<b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3), <b><a href="/docs/linux/man/3-sem_open/">sem_open</a></b>(3), <b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3)), FIFOs (<b><a href="/docs/linux/man/3-mkfifo/">mkfifo</a></b>(3)), and UNIX domain sockets (<b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)) created by the process. The umask does not affect the permissions assigned to System V IPC objects created by the process (using <b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2)).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5)</p>
