---

title: "dup2(2)"
name: "dup2"
section: "2"
letter: "d"
url: "/docs/linux/man/2-dup2/"
description: "dup, dup2, dup3 – duplicate a file descriptor"
---

<p>dup, dup2, dup3 – duplicate a file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int dup(int oldfd);
int dup2(int oldfd, int newfd);
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;fcntl.h&gt;              /* Definition of O_* constants */
#include &lt;unistd.h&gt;
int dup3(int oldfd, int newfd, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dup</b>() system call allocates a new file descriptor that refers to the same open file description as the descriptor <i>oldfd</i>. (For an explanation of open file descriptions, see <b><a href="/docs/linux/man/2-open/">open</a></b>(2).) The new file descriptor number is guaranteed to be the lowest-numbered file descriptor that was unused in the calling process.</p>
<p>After a successful return, the old and new file descriptors may be used interchangeably. Since the two file descriptors refer to the same open file description, they share file offset and file status flags; for example, if the file offset is modified by using <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) on one of the file descriptors, the offset is also changed for the other file descriptor.</p>
<p>The two file descriptors do not share file descriptor flags (the close-on-exec flag). The close-on-exec flag (<b>FD_CLOEXEC</b>; see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)) for the duplicate descriptor is off.</p> <h3>dup2()</h3>
<p>The <b>dup2</b>() system call performs the same task as <b>dup</b>(), but instead of using the lowest-numbered unused file descriptor, it uses the file descriptor number specified in <i>newfd</i>. In other words, the file descriptor <i>newfd</i> is adjusted so that it now refers to the same open file description as <i>oldfd</i>.</p>
<p>If the file descriptor <i>newfd</i> was previously open, it is closed before being reused; the close is performed silently (i.e., any errors during the close are not reported by <b>dup2</b>()).</p>
<p>The steps of closing and reusing the file descriptor <i>newfd</i> are performed <i>atomically</i>. This is important, because trying to implement equivalent functionality using <b><a href="/docs/linux/man/2-close/">close</a></b>(2) and <b>dup</b>() would be subject to race conditions, whereby <i>newfd</i> might be reused between the two steps. Such reuse could happen because the main program is interrupted by a signal handler that allocates a file descriptor, or because a parallel thread allocates a file descriptor.</p>
<p>Note the following points:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>oldfd</i> is not a valid file descriptor, then the call fails, and <i>newfd</i> is not closed.</dd> 
<dt>•</dt> 
<dd>If <i>oldfd</i> is a valid file descriptor, and <i>newfd</i> has the same value as <i>oldfd</i>, then <b>dup2</b>() does nothing, and returns <i>newfd</i>.</dd>
</dl> <h3>dup3()</h3>
<p><b>dup3</b>() is the same as <b>dup2</b>(), except that:</p>
<dl> 
<dt>•</dt> 
<dd>The caller can force the close-on-exec flag to be set for the new file descriptor by specifying <b>O_CLOEXEC</b> in <i>flags</i>. See the description of the same flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd> 
<dt>•</dt> 
<dd>If <i>oldfd</i> equals <i>newfd</i>, then <b>dup3</b>() fails with the error <b>EINVAL</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, these system calls return the new file descriptor. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>oldfd</i> isn't an open file descriptor.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>newfd</i> is out of the allowed range for file descriptors (see the discussion of <b>RLIMIT_NOFILE</b> in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)).</dd> 
<dt><b>EBUSY</b></dt> 
<dd>(Linux only) This may be returned by <b>dup2</b>() or <b>dup3</b>() during a race condition with <b><a href="/docs/linux/man/2-open/">open</a></b>(2) and <b>dup</b>().</dd> 
<dt><b>EINTR</b></dt> 
<dd>The <b>dup2</b>() or <b>dup3</b>() call was interrupted by a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>dup3</b>()) <i>flags</i> contain an invalid value.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>dup3</b>()) <i>oldfd</i> was equal to <i>newfd</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached (see the discussion of <b>RLIMIT_NOFILE</b> in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>dup</b>()</dt> 
 
<dt><b>dup2</b>()</dt> 
<dd>4.3BSD, SVr4, POSIX.1-1988.</dd> 
<dt><b>dup3</b>()</dt> 
<dd>POSIX.1-2024. Linux 2.6.27, glibc 2.9.</dd>
</dl> <h2>NOTES</h2>
<p>The error returned by <b>dup2</b>() is different from that returned by <b>fcntl(</b>..., <b>F_DUPFD</b>, ...<b>)</b> when <i>newfd</i> is out of range. On some systems, <b>dup2</b>() also sometimes returns <b>EINVAL</b> like <b>F_DUPFD</b>.</p>
<p>If <i>newfd</i> was open, any errors that would have been reported at <b><a href="/docs/linux/man/2-close/">close</a></b>(2) time are lost. If this is of concern, then—unless the program is single-threaded and does not allocate file descriptors in signal handlers—the correct approach is <i>not</i> to close <i>newfd</i> before calling <b>dup2</b>(), because of the race condition described above. Instead, code something like the following could be used:</p>

<pre>/* Obtain a duplicate of 'newfd' that can subsequently
   be used to check for close() errors; an EBADF error
   means that 'newfd' was not open.  */
tmpfd = dup(newfd);
if (tmpfd == -1 &amp;&amp; errno != EBADF) {
    /* Handle unexpected dup() error.  */
}
/* Atomically duplicate 'oldfd' on 'newfd'.  */
if (dup2(oldfd, newfd) == -1) {
    /* Handle dup2() error.  */
}
/* Now check for close() errors on the file originally
   referred to by 'newfd'.  */
if (tmpfd != -1) {
    if (close(tmpfd) == -1) {
        /* Handle errors from close.  */
    }
}
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_getfd/">pidfd_getfd</a></b>(2)</p>
