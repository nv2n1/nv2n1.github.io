---

title: "fcntl64(2)"
name: "fcntl64"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fcntl64/"
description: "fcntl – manipulate file descriptor"
---

<p>fcntl – manipulate file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
int fcntl(int fd, int op, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcntl</b>() performs one of the operations described below on the open file descriptor <i>fd</i>. The operation is determined by <i>op</i>.</p>
<p>Certain of the operations below are supported only since a particular Linux kernel version. The preferred method of checking whether the host kernel supports a particular operation is to invoke <b>fcntl</b>() with the desired <i>op</i> value and then test whether the call failed with <b>EINVAL</b>, indicating that the kernel does not recognize this value.</p> <h3>Duplicating a file descriptor</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_dupfd/">F_DUPFD</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_dupfd_cloexec/">F_DUPFD_CLOEXEC</a></b>(2const)</dt> 

</dl> <h3>File descriptor flags</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_getfd/">F_GETFD</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_setfd/">F_SETFD</a></b>(2const)</dt> 

</dl> <h3>File status flags</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_getfl/">F_GETFL</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_setfl/">F_SETFL</a></b>(2const)</dt> 

</dl> <h3>Advisory record locking</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_setlk/">F_SETLK</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_setlkw/">F_SETLKW</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_getlk/">F_GETLK</a></b>(2const)</dt> 

</dl> <h3>Open file description locks (non-POSIX)</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_ofd_setlk/">F_OFD_SETLK</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_ofd_setlkw/">F_OFD_SETLKW</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_ofd_getlk/">F_OFD_GETLK</a></b>(2const)</dt> 

</dl> <h3>Managing signals</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_getown/">F_GETOWN</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_setown/">F_SETOWN</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_getown_ex/">F_GETOWN_EX</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_setown_ex/">F_SETOWN_EX</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_getsig/">F_GETSIG</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_setsig/">F_SETSIG</a></b>(2const)</dt> 

</dl> <h3>Leases</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_setlease/">F_SETLEASE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_getlease/">F_GETLEASE</a></b>(2const)</dt> 

</dl> <h3>Delegations</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_setdeleg/">F_SETDELEG</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_getdeleg/">F_GETDELEG</a></b>(2const)</dt> 

</dl> <h3>File and directory change notification (dnotify)</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_notify/">F_NOTIFY</a></b>(2const)</dt> 

</dl> <h3>Changing the capacity of a pipe</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_setpipe_sz/">F_SETPIPE_SZ</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_getpipe_sz/">F_GETPIPE_SZ</a></b>(2const)</dt> 

</dl> <h3>File Sealing</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_add_seals/">F_ADD_SEALS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_get_seals/">F_GET_SEALS</a></b>(2const)</dt> 

</dl> <h3>File read/write hints</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-f_get_rw_hint/">F_GET_RW_HINT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_set_rw_hint/">F_SET_RW_HINT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_get_file_rw_hint/">F_GET_FILE_RW_HINT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-f_set_file_rw_hint/">F_SET_FILE_RW_HINT</a></b>(2const)</dt> 

</dl> <h2>RETURN VALUE</h2>
<p>For a successful call, the return value depends on the operation.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b> or <b>EAGAIN</b></dt> 
<dd>Operation is prohibited by locks held by other processes.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>The operation is prohibited because the file has been memory-mapped by another process.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not an open file descriptor</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified in <i>op</i> is not recognized by this kernel.</dd>
</dl> <h2>VERSIONS</h2>
<p>POSIX.1-2024 specifies <b>FD_CLOFORK</b> and <b>F_DUPFD_CLOFORK</b>, but Linux doesn't support them.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>4.3BSD, SVr4, POSIX.1-1988.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-dup2/">dup2</a></b>(2), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7), <b><a href="/docs/linux/man/8-lslocks/">lslocks</a></b>(8)</p>
