---

title: "readlinkat(2)"
name: "readlinkat"
section: "2"
letter: "r"
url: "/docs/linux/man/2-readlinkat/"
description: "readlink, readlinkat – read value of a symbolic link"
---

<p>readlink, readlinkat – read value of a symbolic link</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
ssize_t readlink(size_t bufsiz;
                 const char *restrict path,
                 char buf[restrict bufsiz], size_t bufsiz);
#include &lt;fcntl.h&gt;            /* Definition of AT_* constants */
#include &lt;unistd.h&gt;
ssize_t readlinkat(size_t bufsiz;
                 int dirfd, const char *restrict path,
                 char buf[restrict bufsiz], size_t bufsiz);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>readlink():</p><pre><code>    _XOPEN_SOURCE &gt;= 500 || _POSIX_C_SOURCE &gt;= 200112L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><p>readlinkat():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>readlink</b>() places the contents of the symbolic link <i>path</i> in the buffer <i>buf</i>, which has size <i>bufsiz</i>. <b>readlink</b>() does not append a terminating null byte to <i>buf</i>. It will (silently) truncate the contents (to a length of <i>bufsiz</i> characters), in case the buffer is too small to hold all of the contents.</p> <h3>readlinkat()</h3>
<p>The <b>readlinkat</b>() system call operates in exactly the same way as <b>readlink</b>(), except for the differences described here.</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>readlink</b>() for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b>readlink</b>()).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p>Since Linux 2.6.39, <i>path</i> can be an empty string, in which case the call operates on the symbolic link referred to by <i>dirfd</i> (which should have been obtained using <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with the <b>O_PATH</b> and <b>O_NOFOLLOW</b> flags).</p>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>readlinkat</b>().</p> <h2>RETURN VALUE</h2>
<p>On success, these calls return the number of bytes placed in <i>buf</i>. (If the returned value equals <i>bufsiz</i>, then truncation may have occurred.) On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for a component of the path prefix. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>readlinkat</b>()) <i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>buf</i> extends outside the process's allocated address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>bufsiz</i> is not positive.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The named file (i.e., the final filename component of <i>path</i>) is not a symbolic link.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from the filesystem.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>A pathname, or a component of a pathname, was too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The named file does not exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>readlinkat</b>()) <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>readlink</b>()</dt> 
<dd>4.4BSD (first appeared in 4.2BSD), POSIX.1-2001, POSIX.1-2008.</dd> 
<dt><b>readlinkat</b>()</dt> 
<dd>POSIX.1-2008. Linux 2.6.16, glibc 2.4.</dd>
</dl>
<p>Up to and including glibc 2.4, the return type of <b>readlink</b>() was declared as <i>int</i>. Nowadays, the return type is declared as <i>ssize_t</i>, as (newly) required in POSIX.1-2001.</p> <h3>glibc</h3>
<p>On older kernels where <b>readlinkat</b>() is unavailable, the glibc wrapper function falls back to the use of <b>readlink</b>(). When <i>path</i> is relative, glibc constructs a pathname based on the symbolic link in <i>/proc/self/fd</i> that corresponds to the <i>dirfd</i> argument.</p> <h2>NOTES</h2>
<p>Using a statically sized buffer might not provide enough room for the symbolic link contents. The required size for the buffer can be obtained from the <i>stat.st_size</i> value returned by a call to <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) on the link. However, the number of bytes written by <b>readlink</b>() and <b>readlinkat</b>() should be checked to make sure that the size of the symbolic link did not increase between the calls. Dynamically allocating the buffer for <b>readlink</b>() and <b>readlinkat</b>() also addresses a common portability problem when using <b>PATH_MAX</b> for the buffer size, as this constant is not guaranteed to be defined per POSIX if the system does not have such limit.</p> <h2>EXAMPLES</h2>
<p>The following program allocates the buffer needed by <b>readlink</b>() dynamically from the information provided by <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2), falling back to a buffer of size <b>PATH_MAX</b> in cases where <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) reports a size of zero.</p>

<pre>#include &lt;limits.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    char         *buf;
    ssize_t      nbytes, bufsiz;
    struct stat  sb;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s &lt;path&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    if (lstat(argv[1], &amp;sb) == -1) {
        perror(&quot;lstat&quot;);
        exit(EXIT_FAILURE);
    }
    /* Add one to the link size, so that we can determine whether
       the buffer returned by readlink() was truncated.  */
    bufsiz = sb.st_size + 1;
    /* Some magic symlinks under (for example) /proc and /sys
       report 'st_size' as zero.  In that case, take PATH_MAX as
       a &quot;good enough&quot; estimate.  */
    if (sb.st_size == 0)
        bufsiz = PATH_MAX;
    buf = malloc(bufsiz);
    if (buf == NULL) {
        perror(&quot;malloc&quot;);
        exit(EXIT_FAILURE);
    }
    nbytes = readlink(argv[1], buf, bufsiz);
    if (nbytes == -1) {
        perror(&quot;readlink&quot;);
        exit(EXIT_FAILURE);
    }
    /* Print only 'nbytes' of 'buf', as it doesn't contain a terminating
       null byte ('\0').  */
    printf(&quot;'%s' points to '%.*s'\n&quot;, argv[1], (int) nbytes, buf);
    /* If the return value was equal to the buffer size, then
       the link target was larger than expected (perhaps because the
       target was changed between the call to lstat() and the call to
       readlink()).  Warn the user that the returned target may have
       been truncated.  */
    if (nbytes == bufsiz)
        printf(&quot;(Returned buffer may have been truncated)\n&quot;);
    free(buf);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-readlink/">readlink</a></b>(1), <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-symlink/">symlink</a></b>(2), <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
