---

title: "utimes(2)"
name: "utimes"
section: "2"
letter: "u"
url: "/docs/linux/man/2-utimes/"
description: "utime, utimes – change file last access and modification times"
---

<p>utime, utimes – change file last access and modification times</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;utime.h&gt;
int utime(const char *path,
          const struct utimbuf *_Nullable times);
#include &lt;sys/time.h&gt;
int utimes(const char *path,
          const struct timeval times[_Nullable 2]);</code></pre><h2>DESCRIPTION</h2>
<p><b>Note:</b> modern applications may prefer to use the interfaces described in <b><a href="/docs/linux/man/2-utimensat/">utimensat</a></b>(2).</p>
<p>The <b>utime</b>() system call changes the access and modification times of the inode specified by <i>path</i> to the <i>actime</i> and <i>modtime</i> fields of <i>times</i> respectively. The status change time (ctime) will be set to the current time, even if the other time stamps don't actually change.</p>
<p>If <i>times</i> is NULL, then the access and modification times of the file are set to the current time.</p>
<p>Changing timestamps is permitted when: either the process has appropriate privileges, or the effective user ID equals the user ID of the file, or <i>times</i> is NULL and the process has write permission for the file.</p>
<p>The <i>utimbuf</i> structure is:</p>

<pre>struct utimbuf {
    time_t actime;       /* access time */
    time_t modtime;      /* modification time */
};
</pre><p>The <b>utime</b>() system call allows specification of timestamps with a resolution of 1 second.</p>
<p>The <b>utimes</b>() system call is similar, but the <i>times</i> argument refers to an array rather than a structure. The elements of this array are <i>timeval</i> structures, which allow a precision of 1 microsecond for specifying timestamps. The <i>timeval</i> structure is:</p>

<pre>struct timeval {
    long tv_sec;        /* seconds */
    long tv_usec;       /* microseconds */
};
</pre><p><i>times[0]</i> specifies the new access time, and <i>times[1]</i> specifies the new modification time. If <i>times</i> is NULL, then analogously to <b>utime</b>(), the access and modification times of the file are set to the current time.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for one of the directories in the path prefix of <i>path</i> (see also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7)).</dd> 
<dt><b>EACCES</b></dt> 
<dd><i>times</i> is NULL, the caller's effective user ID does not match the owner of the file, the caller does not have write access to the file, and the caller is not privileged (Linux: does not have either the <b>CAP_DAC_OVERRIDE</b> or the <b>CAP_FOWNER</b> capability).</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points to an invalid address.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>path</i> does not exist.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>times</i> is not NULL, the caller's effective UID does not match the owner of the file, and the caller is not privileged (Linux: does not have the <b>CAP_FOWNER</b> capability).</dd> 
<dt><b>EROFS</b></dt> 
<dd><i>path</i> resides on a read-only filesystem.</dd>
</dl> <h2>STANDARDS</h2>
<dl> 
<dt><b>utime</b>()</dt> 
<dd>None.</dd> 
<dt><b>utimes</b>()</dt> 
<dd>POSIX.1-2024.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>utime</b>()</dt> 
<dd>SVr4, POSIX.1-2001. Obsoleted in POSIX.1-2008. Removed in POSIX.1-2024.</dd> 
<dt><b>utimes</b>()</dt> 
<dd>4.3BSD, POSIX.1-2001.</dd>
</dl> <h2>NOTES</h2>
<p>Linux does not allow changing the timestamps on an immutable file, or setting the timestamps to something other than the current time on an append-only file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1), <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1), <b><a href="/docs/linux/man/2-futimesat/">futimesat</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-utimensat/">utimensat</a></b>(2), <b><a href="/docs/linux/man/3-futimens/">futimens</a></b>(3), <b><a href="/docs/linux/man/3-futimes/">futimes</a></b>(3), <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7)</p>
