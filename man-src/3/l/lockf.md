---

title: "lockf(3)"
name: "lockf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lockf/"
description: "lockf – apply, test or remove a POSIX lock on an open file"
---

<p>lockf – apply, test or remove a POSIX lock on an open file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int lockf(int fd, int op, off_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>lockf():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Apply, test, or remove a POSIX lock on a section of an open file. The file is specified by <i>fd</i>, a file descriptor open for writing, the action by <i>op</i>, and the section consists of byte positions <i>pos</i>..<i>pos</i>+<i>size</i>-1 if <i>size</i> is positive, and <i>pos</i>-<i>size</i>..<i>pos</i>-1 if <i>size</i> is negative, where <i>pos</i> is the current file position, and if <i>size</i> is zero, the section extends from the current file position to infinity, encompassing the present and future end-of-file positions. In all cases, the section may extend past current end-of-file.</p>
<p>On Linux, <b>lockf</b>() is just an interface on top of <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) locking. Many other systems implement <b>lockf</b>() in this way, but note that POSIX.1 leaves the relationship between <b>lockf</b>() and <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) locks unspecified. A portable application should probably avoid mixing calls to these interfaces.</p>
<p>Valid operations are given below:</p>
<dl> 
<dt><b>F_LOCK</b></dt> 
<dd>Set an exclusive lock on the specified section of the file. If (part of) this section is already locked, the call blocks until the previous lock is released. If this section overlaps an earlier locked section, both are merged. File locks are released as soon as the process holding the locks closes some file descriptor for the file. A child process does not inherit these locks.</dd> 
<dt><b>F_TLOCK</b></dt> 
<dd>Same as <b>F_LOCK</b> but the call never blocks and returns an error instead if the file is already locked.</dd> 
<dt><b>F_ULOCK</b></dt> 
<dd>Unlock the indicated section of the file. This may cause a locked section to be split into two locked sections.</dd> 
<dt><b>F_TEST</b></dt> 
<dd>Test the lock: return 0 if the specified section is unlocked or locked by this process; return -1, set <i>errno</i> to <b>EAGAIN</b> (<b>EACCES</b> on some other systems), if another process holds a lock.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b> or <b>EAGAIN</b></dt> 
<dd>The file is locked and <b>F_TLOCK</b> or <b>F_TEST</b> was specified, or the operation is prohibited because the file has been memory-mapped by another process.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not an open file descriptor; or <i>op</i> is <b>F_LOCK</b> or <b>F_TLOCK</b> and <i>fd</i> is not a writable file descriptor.</dd> 
<dt><b>EDEADLK</b></dt> 
<dd><i>op</i> was <b>F_LOCK</b> and this lock operation would cause a deadlock.</dd> 
<dt><b>EINTR</b></dt> 
<dd>While waiting to acquire a lock, the call was interrupted by delivery of a signal caught by a handler; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid operation was specified in <i>op</i>.</dd> 
<dt><b>ENOLCK</b></dt> 
<dd>Too many segment locks open, lock table is full.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>lockf ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2)</p>
<p><i>locks.txt</i> and <i>mandatory-locking.txt</i> in the Linux kernel source directory <i>Documentation/filesystems</i> (on older kernels, these files are directly under the <i>Documentation</i> directory, and <i>mandatory-locking.txt</i> is called <i>mandatory.txt</i>)</p>
