---

title: "utimensat(2)"
name: "utimensat"
section: "2"
letter: "u"
url: "/docs/linux/man/2-utimensat/"
description: "utimensat, futimens – change file timestamps with nanosecond precision"
---

<p>utimensat, futimens – change file timestamps with nanosecond precision</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;            /* Definition of AT_* constants */
#include &lt;sys/stat.h&gt;
int utimensat(int dirfd, const char *path,
              const struct timespec times[_Nullable 2], int flags);
int futimens(int fd, const struct timespec times[_Nullable 2]);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>utimensat():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE</code></pre><p>futimens():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>utimensat</b>() and <b>futimens</b>() update the timestamps of a file with nanosecond precision. This contrasts with the historical <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2) and <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2), which permit only second and microsecond precision, respectively, when setting file timestamps.</p>
<p>With <b>utimensat</b>() the file is specified via the pathname given in <i>path</i>. With <b>futimens</b>() the file whose timestamps are to be updated is specified via an open file descriptor, <i>fd</i>.</p>
<p>For both calls, the new file timestamps are specified in the array <i>times</i>: <i>times[0]</i> specifies the new &quot;last access time&quot; (<i>atime</i>); <i>times[1]</i> specifies the new &quot;last modification time&quot; (<i>mtime</i>). Each of the elements of <i>times</i> specifies a time as the number of seconds and nanoseconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC). This information is conveyed in a <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure.</p>
<p>Updated file timestamps are set to the greatest value supported by the filesystem that is not greater than the specified time.</p>
<p>If the <i>tv_nsec</i> field of one of the <i>timespec</i> structures has the special value <b>UTIME_NOW</b>, then the corresponding file timestamp is set to the current time. If the <i>tv_nsec</i> field of one of the <i>timespec</i> structures has the special value <b>UTIME_OMIT</b>, then the corresponding file timestamp is left unchanged. In both of these cases, the value of the corresponding <i>tv_sec</i> field is ignored.</p>
<p>If <i>times</i> is NULL, then both timestamps are set to the current time.</p>
<p>The status change time (ctime) will be set to the current time, even if the other time stamps don't actually change.</p> <h3>Permissions requirements</h3>
<p>To set both file timestamps to the current time (i.e., <i>times</i> is NULL, or both <i>tv_nsec</i> fields specify <b>UTIME_NOW</b>), either:</p>
<dl> 
<dt>•</dt> 
<dd>the caller must have write access to the file;</dd> 
<dt>•</dt> 
<dd>the caller's effective user ID must match the owner of the file; or</dd> 
<dt>•</dt> 
<dd>the caller must have appropriate privileges.</dd>
</dl>
<p>To make any change other than setting both timestamps to the current time (i.e., <i>times</i> is not NULL, and neither <i>tv_nsec</i> field is <b>UTIME_NOW</b> and neither <i>tv_nsec</i> field is <b>UTIME_OMIT</b>), either condition 2 or 3 above must apply.</p>
<p>If both <i>tv_nsec</i> fields are specified as <b>UTIME_OMIT</b>, then no file ownership or permission checks are performed, and the file timestamps are not modified, but other error conditions may still be detected.</p> <h3>utimensat() specifics</h3>
<p>If <i>path</i> is relative, then by default it is interpreted relative to the directory referred to by the open file descriptor, <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2) for a relative pathname). See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of why this can be useful.</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2)).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p>The <i>flags</i> argument is a bit mask created by ORing together zero or more of the following values defined in <i>&lt;fcntl.h&gt;</i>:</p>
<dl> 
<dt><b>AT_EMPTY_PATH</b> (since Linux 5.8)</dt> 
<dd>If <i>path</i> is an empty string, operate on the file referred to by <i>dirfd</i> (which may have been obtained using the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_PATH</b> flag). In this case, <i>dirfd</i> can refer to any type of file, not just a directory. If <i>dirfd</i> is <b>AT_FDCWD</b>, the call operates on the current working directory. This flag is Linux-specific; define <b>_GNU_SOURCE</b> to obtain its definition.</dd> 
<dt><b>AT_SYMLINK_NOFOLLOW</b></dt> 
<dd>If <i>path</i> specifies a symbolic link, then update the timestamps of the link, rather than the file to which it refers.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>utimensat</b>() and <b>futimens</b>() return 0. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd><i>times</i> is NULL, or both <i>tv_nsec</i> values are <b>UTIME_NOW</b>, and the effective user ID of the caller does not match the owner of the file, the caller does not have write access to the file, and the caller is not privileged (Linux: does not have either the <b>CAP_FOWNER</b> or the <b>CAP_DAC_OVERRIDE</b> capability).</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>futimens</b>()) <i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>utimensat</b>()) <i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>times</i> pointed to an invalid address; or, <i>dirfd</i> was <b>AT_FDCWD</b>, and <i>path</i> is NULL or an invalid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid value in <i>flags</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid value in one of the <i>tv_nsec</i> fields (value outside range [0, 999,999,999], and not <b>UTIME_NOW</b> or <b>UTIME_OMIT</b>); or an invalid value in one of the <i>tv_sec</i> fields.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>path</i> is NULL, <i>dirfd</i> is not <b>AT_FDCWD</b>, and <i>flags</i> contains <b>AT_SYMLINK_NOFOLLOW</b>.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>(<b>utimensat</b>()) Too many symbolic links were encountered in resolving <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>(<b>utimensat</b>()) <i>path</i> is too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>(<b>utimensat</b>()) A component of <i>path</i> does not refer to an existing directory or file, or <i>path</i> is an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>utimensat</b>()) <i>path</i> is relative, but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a file descriptor referring to a directory; or, one of the prefix components of <i>path</i> is not a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller attempted to change one or both timestamps to a value other than the current time, or to change one of the timestamps to the current time while leaving the other timestamp unchanged, (i.e., <i>times</i> is not NULL, neither <i>tv_nsec</i> field is <b>UTIME_NOW</b>, and neither <i>tv_nsec</i> field is <b>UTIME_OMIT</b>) and either:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>the caller's effective user ID does not match the owner of file, and the caller is not privileged (Linux: does not have the <b>CAP_FOWNER</b> capability); or,</dd> 
<dt>•</dt> 
<dd>the file is marked append-only or immutable (see <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1)).</dd>
</dl> <dl> 
<dt><b>EROFS</b></dt> 
<dd>The file is on a read-only filesystem.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>(<b>utimensat</b>()) Search permission is denied for one of the prefix components of <i>path</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>utimensat (), futimens ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2> <h3>C library/kernel ABI differences</h3>
<p>On Linux, <b>futimens</b>() is a library function implemented on top of the <b>utimensat</b>() system call. To support this, the Linux <b>utimensat</b>() system call implements a nonstandard feature: if <i>path</i> is NULL, then the call modifies the timestamps of the file referred to by the file descriptor <i>dirfd</i> (which may refer to any type of file). Using this feature, the call <i>futimens(fd, times)</i> is implemented as:</p>

<pre>utimensat(fd, NULL, times, 0);
</pre><p>Note, however, that the glibc wrapper for <b>utimensat</b>() disallows passing NULL as the value for <i>path</i>: the wrapper function returns the error <b>EINVAL</b> in this case.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>utimensat</b>()</dt> 
<dd>Linux 2.6.22, glibc 2.6. POSIX.1-2008.</dd> 
<dt><b>futimens</b>()</dt> 
<dd>glibc 2.6. POSIX.1-2008.</dd>
</dl> <h2>NOTES</h2>
<p><b>utimensat</b>() obsoletes <b><a href="/docs/linux/man/2-futimesat/">futimesat</a></b>(2).</p>
<p>On Linux, timestamps cannot be changed for a file marked immutable, and the only change permitted for files marked append-only is to set the timestamps to the current time. (This is consistent with the historical behavior of <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2) and <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2) on Linux.)</p>
<p>If both <i>tv_nsec</i> fields are specified as <b>UTIME_OMIT</b>, then the Linux implementation of <b>utimensat</b>() succeeds even if the file referred to by <i>dirfd</i> and <i>path</i> does not exist.</p> <h2>BUGS</h2>
<p>Several bugs afflict <b>utimensat</b>() and <b>futimens</b>() before Linux 2.6.26. These bugs are either nonconformances with the POSIX.1 draft specification or inconsistencies with historical Linux behavior.</p>
<dl> 
<dt>•</dt> 
<dd>POSIX.1 specifies that if one of the <i>tv_nsec</i> fields has the value <b>UTIME_NOW</b> or <b>UTIME_OMIT</b>, then the value of the corresponding <i>tv_sec</i> field should be ignored. Instead, the value of the <i>tv_sec</i> field is required to be 0 (or the error <b>EINVAL</b> results).</dd> 
<dt>•</dt> 
<dd>Various bugs mean that for the purposes of permission checking, the case where both <i>tv_nsec</i> fields are set to <b>UTIME_NOW</b> isn't always treated the same as specifying <i>times</i> as NULL, and the case where one <i>tv_nsec</i> value is <b>UTIME_NOW</b> and the other is <b>UTIME_OMIT</b> isn't treated the same as specifying <i>times</i> as a pointer to an array of structures containing arbitrary time values. As a result, in some cases: a) file timestamps can be updated by a process that shouldn't have permission to perform updates; b) file timestamps can't be updated by a process that should have permission to perform updates; and c) the wrong <i>errno</i> value is returned in case of an error.</dd> 
<dt>•</dt> 
<dd>POSIX.1 says that a process that has <i>write access to the file</i> can make a call with <i>times</i> as NULL, or with <i>times</i> pointing to an array of structures in which both <i>tv_nsec</i> fields are <b>UTIME_NOW</b>, in order to update both timestamps to the current time. However, <b>futimens</b>() instead checks whether the <i>access mode of the file descriptor allows writing</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1), <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1), <b><a href="/docs/linux/man/2-futimesat/">futimesat</a></b>(2), <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2), <b><a href="/docs/linux/man/3-futimes/">futimes</a></b>(3), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
