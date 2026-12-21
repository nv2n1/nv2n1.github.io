---

title: "flock(2)"
name: "flock"
section: "2"
letter: "f"
url: "/docs/linux/man/2-flock/"
description: "flock – apply or remove an advisory lock on an open file"
---

<p>flock – apply or remove an advisory lock on an open file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/file.h&gt;
int flock(int fd, int op);</code></pre><h2>DESCRIPTION</h2>
<p>Apply or remove an advisory lock on the open file specified by <i>fd</i>. The argument <i>op</i> is one of the following:</p> <dl> 
<dt><b>LOCK_SH</b></dt> 
<dd>Place a shared lock. More than one process may hold a shared lock for a given file at a given time.</dd> 
<dt><b>LOCK_EX</b></dt> 
<dd>Place an exclusive lock. Only one process may hold an exclusive lock for a given file at a given time.</dd> 
<dt><b>LOCK_UN</b></dt> 
<dd>Remove an existing lock held by this process.</dd>
</dl> <p>A call to <b>flock</b>() may block if an incompatible lock is held by another process. To make a nonblocking request, include <b>LOCK_NB</b> (by ORing) with any of the above operations.</p>
<p>A single file may not simultaneously have both shared and exclusive locks.</p>
<p>Locks created by <b>flock</b>() are associated with an open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)). This means that duplicate file descriptors (created by, for example, <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) or <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2)) refer to the same lock, and this lock may be modified or released using any of these file descriptors. Furthermore, the lock is released either by an explicit <b>LOCK_UN</b> operation on any of these duplicate file descriptors, or when all such file descriptors have been closed.</p>
<p>If a process uses <b><a href="/docs/linux/man/2-open/">open</a></b>(2) (or similar) to obtain more than one file descriptor for the same file, these file descriptors are treated independently by <b>flock</b>(). An attempt to lock the file using one of these file descriptors may be denied by a lock that the calling process has already placed via another file descriptor.</p>
<p>A process may hold only one type of lock (shared or exclusive) on a file. Subsequent <b>flock</b>() calls on an already locked file will convert an existing lock to the new lock mode.</p>
<p>Locks created by <b>flock</b>() are preserved across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>A shared or exclusive lock can be placed on a file regardless of the mode in which the file was opened.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not an open file descriptor.</dd> 
<dt><b>EINTR</b></dt> 
<dd>While waiting to acquire a lock, the call was interrupted by delivery of a signal caught by a handler; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> is invalid.</dd> 
<dt><b>ENOLCK</b></dt> 
<dd>The kernel ran out of memory for allocating lock records.</dd> 
<dt><b>EWOULDBLOCK</b></dt> 
<dd>The file is locked and the <b>LOCK_NB</b> flag was selected.</dd>
</dl> <h2>VERSIONS</h2>
<p>Since Linux 2.0, <b>flock</b>() is implemented as a system call in its own right rather than being emulated in the GNU C library as a call to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2). With this implementation, there is no interaction between the types of lock placed by <b>flock</b>() and <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), and <b>flock</b>() does not detect deadlock. (Note, however, that on some systems, such as the modern BSDs, <b>flock</b>() and <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) locks <i>do</i> interact with one another.)</p> <h3>CIFS details</h3>
<p>Up to Linux 5.4, <b>flock</b>() is not propagated over SMB. A file with such locks will not appear locked for remote clients.</p>
<p>Since Linux 5.5, <b>flock</b>() locks are emulated with SMB byte-range locks on the entire file. Similarly to NFS, this means that <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) and <b>flock</b>() locks interact with one another. Another important side-effect is that the locks are not advisory anymore: any IO on a locked file will always fail with <b>EACCES</b> when done from a separate file descriptor. This difference originates from the design of locks in the SMB protocol, which provides mandatory locking semantics.</p>
<p>Remote and mandatory locking semantics may vary with SMB protocol, mount options and server type. See <b>mount.cifs</b>(8) for additional information.</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>4.4BSD (the <b>flock</b>() call first appeared in 4.2BSD). A version of <b>flock</b>(), possibly implemented in terms of <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), appears on most UNIX systems.</p> <h3>NFS details</h3>
<p>Up to Linux 2.6.11, <b>flock</b>() does not lock files over NFS (i.e., the scope of locks was limited to the local system). Instead, one could use <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) byte-range locking, which does work over NFS, given a sufficiently recent version of Linux and a server which supports locking.</p>
<p>Since Linux 2.6.12, NFS clients support <b>flock</b>() locks by emulating them as <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) byte-range locks on the entire file. This means that <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) and <b>flock</b>() locks <i>do</i> interact with one another over NFS. It also means that in order to place an exclusive lock, the file must be opened for writing.</p>
<p>Since Linux 2.6.37, the kernel supports a compatibility mode that allows <b>flock</b>() locks (and also <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) byte region locks) to be treated as local; see the discussion of the <i>local_lock</i> option in <b><a href="/docs/linux/man/5-nfs/">nfs</a></b>(5).</p> <h2>NOTES</h2>
<p><b>flock</b>() places advisory locks only; given suitable permissions on a file, a process is free to ignore the use of <b>flock</b>() and perform I/O on the file.</p>
<p><b>flock</b>() and <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) locks have different semantics with respect to forked processes and <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2). On systems that implement <b>flock</b>() using <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), the semantics of <b>flock</b>() will be different from those described in this manual page.</p>
<p>Converting a lock (shared to exclusive, or vice versa) is not guaranteed to be atomic: the existing lock is first removed, and then a new lock is established. Between these two steps, a pending lock request by another process may be granted, with the result that the conversion either blocks, or fails if <b>LOCK_NB</b> was specified. (This is the original BSD behavior, and occurs on many other implementations.)</p>
<p>Release of a lock when a file descriptor is closed is not sequenced after all observable effects of <b><a href="/docs/linux/man/2-close/">close</a></b>(2). For example, if one process writes a file while holding an exclusive lock, then closes that file, and another process blocks placing a shared lock on that file to wait until it is closed, it may observe that a subsequent <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) of that file fails with <b>ETXTBSY</b>, and <b><a href="/docs/linux/man/2-umount/">umount</a></b>(2) of its underlying filesystem fails with <b>EBUSY</b>, as if the file were still open in the first process.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flock/">flock</a></b>(1), <b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3), <b><a href="/docs/linux/man/8-lslocks/">lslocks</a></b>(8)</p>
<p><i>Documentation/filesystems/locks.rst</i> in the Linux kernel source tree</p>
