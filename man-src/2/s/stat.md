---

title: "stat(2)"
name: "stat"
section: "2"
letter: "s"
url: "/docs/linux/man/2-stat/"
description: "stat, fstat, lstat, fstatat – get file status"
---

<p>stat, fstat, lstat, fstatat &#8211; get file status</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>,&#160;<i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
int stat(const char *restrict path,
         struct stat *restrict statbuf);
int fstat(int fd, struct stat *statbuf);
int lstat(const char *restrict path,
         struct stat *restrict statbuf);
#include &lt;fcntl.h&gt;           /* Definition of AT_* constants */
#include &lt;sys/stat.h&gt;
int fstatat(int dirfd, const char *restrict path,
         struct stat *restrict statbuf, int flags);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>lstat():</p><pre><code>    /* Since glibc 2.20 */ _DEFAULT_SOURCE
        || _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.10: */ _POSIX_C_SOURCE &gt;= 200112L
        || /* glibc 2.19 and earlier */ _BSD_SOURCE</code></pre><p>fstatat():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return information about a file, in the buffer pointed to by <i>statbuf</i>. No permissions are required on the file itself, but&#8212;in the case of <b>stat</b>(), <b>fstatat</b>(), and <b>lstat</b>()&#8212;execute (search) permission is required on all of the directories in <i>path</i> that lead to the file.</p>
<p><b>stat</b>() and <b>fstatat</b>() retrieve information about the file pointed to by <i>path</i>; the differences for <b>fstatat</b>() are described below.</p>
<p><b>lstat</b>() is identical to <b>stat</b>(), except that if <i>path</i> is a symbolic link, then it returns information about the link itself, not the file that the link refers to.</p>
<p><b>fstat</b>() is identical to <b>stat</b>(), except that the file about which information is to be retrieved is specified by the file descriptor <i>fd</i>.</p> <h3>The stat structure</h3>
<p>All of these system calls return a <i>stat</i> structure (see <b>stat</b>(3type)).</p>
<p><i>Note</i>: for performance and simplicity reasons, different fields in the <i>stat</i> structure may contain state information from different moments during the execution of the system call. For example, if <i>st_mode</i> or <i>st_uid</i> is changed by another process by calling <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2) or <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b>stat</b>() might return the old <i>st_mode</i> together with the new <i>st_uid</i>, or the old <i>st_uid</i> together with the new <i>st_mode</i>.</p> <h3>fstatat()</h3>
<p>The <b>fstatat</b>() system call is a more general interface for accessing file information which can still provide exactly the behavior of each of <b>stat</b>(), <b>lstat</b>(), and <b>fstat</b>().</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>stat</b>() and <b>lstat</b>() for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b>stat</b>() and <b>lstat</b>()).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p><i>flags</i> can either be 0, or include one or more of the following flags ORed:</p>
<dl> <dt><b>AT_EMPTY_PATH</b> (since Linux 2.6.39)</dt> <dd>If <i>path</i> is an empty string (or NULL, since Linux 6.11) operate on the file referred to by <i>dirfd</i> (which may have been obtained using the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_PATH</b> flag). In this case, <i>dirfd</i> can refer to any type of file, not just a directory, and the behavior of <b>fstatat</b>() is similar to that of <b>fstat</b>(). If <i>dirfd</i> is <b>AT_FDCWD</b>, the call operates on the current working directory. This flag is Linux-specific; define <b>_GNU_SOURCE</b> to obtain its definition.</dd> <dt><b>AT_NO_AUTOMOUNT</b> (since Linux 2.6.38)</dt> <dd>Don't automount the terminal (&quot;basename&quot;) component of <i>path.</i> Since Linux 3.1 this flag is ignored. Since Linux 4.11 this flag is implied.</dd> <dt><b>AT_SYMLINK_NOFOLLOW</b></dt> <dd>If <i>path</i> is a symbolic link, do not dereference it: instead return information about the link itself, like <b>lstat</b>(). (By default, <b>fstatat</b>() dereferences symbolic links, like <b>stat</b>().)</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>fstatat</b>().</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> <dt><b>EACCES</b></dt> <dd>Search permission is denied for one of the directories in the path prefix of <i>path</i>. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> <dt><b>EBADF</b></dt> <dd><i>fd</i> is not a valid open file descriptor.</dd> <dt><b>EBADF</b></dt> <dd>(<b>fstatat</b>()) <i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> <dt><b>EFAULT</b></dt> <dd>Bad address.</dd> <dt><b>EINVAL</b></dt> <dd>(<b>fstatat</b>()) Invalid flag specified in <i>flags</i>.</dd> <dt><b>ELOOP</b></dt> <dd>Too many symbolic links encountered while traversing the path.</dd> <dt><b>ENAMETOOLONG</b></dt> <dd><i>path</i> is too long.</dd> <dt><b>ENOENT</b></dt> <dd>A component of <i>path</i> does not exist or is a dangling symbolic link.</dd> <dt><b>ENOENT</b></dt> <dd><i>path</i> is an empty string and <b>AT_EMPTY_PATH</b> was not specified in <i>flags</i>.</dd> <dt><b>ENOMEM</b></dt> <dd>Out of memory (i.e., kernel memory).</dd> <dt><b>ENOTDIR</b></dt> <dd>A component of the path prefix of <i>path</i> is not a directory.</dd> <dt><b>ENOTDIR</b></dt> <dd>(<b>fstatat</b>()) <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd> <dt><b>EOVERFLOW</b></dt> <dd><i>path</i> or <i>fd</i> refers to a file whose size, inode number, or number of blocks cannot be represented in, respectively, the types <i>off_t</i>, <i>ino_t</i>, or <i>blkcnt_t</i>. This error can occur when, for example, an application compiled on a 32-bit platform without <i>-D_FILE_OFFSET_BITS=64</i> calls <b>stat</b>() on a file whose size exceeds <i>(1&lt;&lt;31)-1</i> bytes.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> <dt><b>stat</b>()</dt> <dd></dd> <dt><b>fstat</b>()</dt> <dd></dd> <dt><b>lstat</b>()</dt> <dd>SVr4, 4.3BSD, POSIX.1-2001.</dd> <dt><b>fstatat</b>()</dt> <dd>POSIX.1-2008. Linux 2.6.16, glibc 2.4.</dd>
</dl>
<p>According to POSIX.1-2001, <b>lstat</b>() on a symbolic link need return valid information only in the <i>st_size</i> field and the file type of the <i>st_mode</i> field of the <i>stat</i> structure. POSIX.1-2008 tightens the specification, requiring <b>lstat</b>() to return valid information in all fields except the mode bits in <i>st_mode</i>.</p>
<p>Use of the <i>st_blocks</i> and <i>st_blksize</i> fields may be less portable. (They were introduced in BSD. The interpretation differs between systems, and possibly on a single system when NFS mounts are involved.)</p> <h3>C library/kernel differences</h3>
<p>Over time, increases in the size of the <i>stat</i> structure have led to three successive versions of <b>stat</b>(): <i>sys_stat</i>() (slot <i>__NR_oldstat</i>), <i>sys_newstat</i>() (slot <i>__NR_stat</i>), and <i>sys_stat64()</i> (slot <i>__NR_stat64</i>) on 32-bit platforms such as i386. The first two versions were already present in Linux 1.0 (albeit with different names); the last was added in Linux 2.4. Similar remarks apply for <b>fstat</b>() and <b>lstat</b>().</p>
<p>The kernel-internal versions of the <i>stat</i> structure dealt with by the different versions are, respectively:</p>
<dl> <dt><i>__old_kernel_stat</i></dt> <dd>The original structure, with rather narrow fields, and no padding.</dd> <dt><i>stat</i></dt> <dd>Larger <i>st_ino</i> field and padding added to various parts of the structure to allow for future expansion.</dd> <dt><i>stat64</i></dt> <dd>Even larger <i>st_ino</i> field, larger <i>st_uid</i> and <i>st_gid</i> fields to accommodate the Linux-2.4 expansion of UIDs and GIDs to 32 bits, and various other enlarged fields and further padding in the structure. (Various padding bytes were eventually consumed in Linux 2.6, with the advent of 32-bit device IDs and nanosecond components for the timestamp fields.)</dd>
</dl>
<p>The glibc <b>stat</b>() wrapper function hides these details from applications, invoking the most recent version of the system call provided by the kernel, and repacking the returned information if required for old binaries.</p>
<p>On modern 64-bit systems, life is simpler: there is a single <b>stat</b>() system call and the kernel deals with a <i>stat</i> structure that contains fields of a sufficient size.</p>
<p>The underlying system call employed by the glibc <b>fstatat</b>() wrapper function is actually called <b>fstatat64</b>() or, on some architectures, <b>newfstatat</b>().</p> <h2>EXAMPLES</h2>
<p>The following program calls <b>lstat</b>() and displays selected fields in the returned <i>stat</i> structure.</p>

<pre>#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;sys/sysmacros.h&gt;
#include &lt;time.h&gt;
int
main(int argc, char *argv[])
{
<br/>
    struct stat sb;
<br/>
    if (argc != 2) {
<br/>
        fprintf(stderr, &quot;Usage: %s &lt;path&gt;\n&quot;, argv[0]);
<br/>
        exit(EXIT_FAILURE);
<br/>
    }
<br/>
    if (lstat(argv[1], &amp;sb) == -1) {
<br/>
        perror(&quot;lstat&quot;);
<br/>
        exit(EXIT_FAILURE);
<br/>
    }
<br/>
    printf(&quot;ID of containing device:  [%x,%x]\n&quot;,
<br/>
           major(sb.st_dev),
<br/>
           minor(sb.st_dev));
<br/>
    printf(&quot;File type:                &quot;);
<br/>
    switch (sb.st_mode &amp; S_IFMT) {
<br/>
    case S_IFBLK:  printf(&quot;block device\n&quot;);            break;
<br/>
    case S_IFCHR:  printf(&quot;character device\n&quot;);        break;
<br/>
    case S_IFDIR:  printf(&quot;directory\n&quot;);               break;
<br/>
    case S_IFIFO:  printf(&quot;FIFO/pipe\n&quot;);               break;
<br/>
    case S_IFLNK:  printf(&quot;symlink\n&quot;);                 break;
<br/>
    case S_IFREG:  printf(&quot;regular file\n&quot;);            break;
<br/>
    case S_IFSOCK: printf(&quot;socket\n&quot;);                  break;
<br/>
    default:       printf(&quot;unknown?\n&quot;);                break;
<br/>
    }
<br/>
    printf(&quot;I-node number:            %ju\n&quot;, (uintmax_t) sb.st_ino);
<br/>
    printf(&quot;Mode:                     %jo (octal)\n&quot;,
<br/>
           (uintmax_t) sb.st_mode);
<br/>
    printf(&quot;Link count:               %ju\n&quot;, (uintmax_t) sb.st_nlink);
<br/>
    printf(&quot;Ownership:                UID=%ju   GID=%ju\n&quot;,
<br/>
           (uintmax_t) sb.st_uid, (uintmax_t) sb.st_gid);
<br/>
    printf(&quot;Preferred I/O block size: %jd bytes\n&quot;,
<br/>
           (intmax_t) sb.st_blksize);
<br/>
    printf(&quot;File size:                %jd bytes\n&quot;,
<br/>
           (intmax_t) sb.st_size);
<br/>
    printf(&quot;Blocks allocated:         %jd\n&quot;,
<br/>
           (intmax_t) sb.st_blocks);
<br/>
    printf(&quot;Last status change:       %s&quot;, ctime(&amp;sb.st_ctime));
<br/>
    printf(&quot;Last file access:         %s&quot;, ctime(&amp;sb.st_atime));
<br/>
    printf(&quot;Last file modification:   %s&quot;, ctime(&amp;sb.st_mtime));
<br/>
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ls/">ls</a></b>(1), <b><a href="/docs/linux/man/1-stat/">stat</a></b>(1), <b><a href="/docs/linux/man/2-access/">access</a></b>(2), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2), <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2), <b>stat</b>(3type), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
