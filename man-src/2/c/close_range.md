---
title: "close_range(2)"
name: "close_range"
section: "2"
letter: "c"
url: "/docs/linux/man/2-close_range/"
description: "close_range – close all file descriptors in a given range"
---

<p>close_range &#8211; close all file descriptors in a given range</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>,&#160;<i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;unistd.h&gt;
#include &lt;linux/close_range.h&gt; /* Definition of CLOSE_RANGE_*
                                  constants */
int close_range(unsigned int first, unsigned int last, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>close_range</b>() system call closes all open file descriptors from <i>first</i> to <i>last</i> (included).</p>
<p>Errors closing a given file descriptor are currently ignored.</p>
<p><i>flags</i> is a bit mask containing 0 or more of the following:</p>
<dl> <dt><b>CLOSE_RANGE_CLOEXEC</b> (since Linux 5.11)</dt> <dd>Set the close-on-exec flag on the specified file descriptors, rather than immediately closing them.</dd> <dt><b>CLOSE_RANGE_UNSHARE</b></dt> <dd>Unshare the specified file descriptors from any other processes before closing them, avoiding races with other threads sharing the file descriptor table.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>close_range</b>() returns 0. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> <dt><b>EINVAL</b></dt> <dd><i>flags</i> is not valid, or <i>first</i> is greater than <i>last</i>.</dd>
</dl>
<p>The following can occur with <b>CLOSE_RANGE_UNSHARE</b> (when constructing the new descriptor table):</p>
<dl> <dt><b>EMFILE</b></dt> <dd>The number of open file descriptors exceeds the limit specified in <i>/proc/sys/fs/nr_open</i> (see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)). This error can occur in situations where that limit was lowered before a call to <b>close_range</b>() where the <b>CLOSE_RANGE_UNSHARE</b> flag is specified.</dd> <dt><b>ENOMEM</b></dt> <dd>Insufficient kernel memory was available.</dd>
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>FreeBSD. Linux 5.9, glibc 2.34.</p> <h2>NOTES</h2> <h3>Closing all open file descriptors</h3>
<p>To avoid blindly closing file descriptors in the range of possible file descriptors, this is sometimes implemented (on Linux) by listing open file descriptors in <i>/proc/self/fd/</i> and calling <b><a href="/docs/linux/man/2-close/">close</a></b>(2) on each one. <b>close_range</b>() can take care of this without requiring <i>/proc</i> and within a single system call, which provides significant performance benefits.</p> <h3>Closing file descriptors before exec</h3>
<p>File descriptors can be closed safely using</p>

<pre>/* we don't want anything past stderr here */
close_range(3, ~0U, CLOSE_RANGE_UNSHARE);
execve(....);
</pre>
<p><b>CLOSE_RANGE_UNSHARE</b> is conceptually equivalent to</p>

<pre>unshare(CLONE_FILES);
close_range(first, last, 0);
</pre>
<p>but can be more efficient: if the unshared range extends past the current maximum number of file descriptors allocated in the caller's file descriptor table (the common case when <i>last</i> is ~0U), the kernel will unshare a new file descriptor table for the caller up to <i>first</i>, copying as few file descriptors as possible. This avoids subsequent <b><a href="/docs/linux/man/2-close/">close</a></b>(2) calls entirely; the whole operation is complete once the table is unshared.</p> <h3>Closing files on <i>exec</i></h3>
<p>This is particularly useful in cases where multiple pre-<b>exec</b> setup steps risk conflicting with each other. For example, setting up a <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2) profile can conflict with a <b>close_range</b>() call: if the file descriptors are closed before the <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2) profile is set up, the profile setup can't use them itself, or control their closure; if the file descriptors are closed afterwards, the seccomp profile can't block the <b>close_range</b>() call or any fallbacks. Using <b>CLOSE_RANGE_CLOEXEC</b> avoids this: the descriptors can be marked before the <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2) profile is set up, and the profile can control access to <b>close_range</b>() without affecting the calling process.</p> <h2>EXAMPLES</h2>
<p>The program shown below opens the files named in its command-line arguments, displays the list of files that it has opened (by iterating through the entries in <i>/proc/PID/fd</i>), uses <b>close_range</b>() to close all file descriptors greater than or equal to 3, and then once more displays the process's list of open files. The following example demonstrates the use of the program:</p>

<pre>$<b> touch /tmp/a /tmp/b /tmp/c</b>;
$<b> ./a.out /tmp/a /tmp/b /tmp/c</b>;
/tmp/a opened as FD 3
/tmp/b opened as FD 4
/tmp/c opened as FD 5
/proc/self/fd/0 ==&gt; /dev/pts/1
/proc/self/fd/1 ==&gt; /dev/pts/1
/proc/self/fd/2 ==&gt; /dev/pts/1
/proc/self/fd/3 ==&gt; /tmp/a
/proc/self/fd/4 ==&gt; /tmp/b
/proc/self/fd/5 ==&gt; /tmp/c
/proc/self/fd/6 ==&gt; /proc/9005/fd
========= About to call close_range() =======
/proc/self/fd/0 ==&gt; /dev/pts/1
/proc/self/fd/1 ==&gt; /dev/pts/1
/proc/self/fd/2 ==&gt; /dev/pts/1
/proc/self/fd/3 ==&gt; /proc/9005/fd
</pre>
<p>Note that the lines showing the pathname <i>/proc/9005/fd</i> result from the calls to <b>opendir</b>(3).</p> <h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;dirent.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;limits.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
/* Show the contents of the symbolic links in /proc/self/fd */
static void
show_fds(void)
{
<br/>
    DIR            *dirp;
<br/>
    char           path[PATH_MAX], target[PATH_MAX];
<br/>
    ssize_t        len;
<br/>
    struct dirent  *dp;
<br/>
    dirp = opendir(&quot;/proc/self/fd&quot;);
<br/>
    if (dirp  == NULL) {
<br/>
        perror(&quot;opendir&quot;);
<br/>
        exit(EXIT_FAILURE);
<br/>
    }
<br/>
    for (;;) {
<br/>
        dp = readdir(dirp);
<br/>
        if (dp == NULL)
<br/>
            break;
<br/>
        if (dp-&gt;d_type == DT_LNK) {
<br/>
            snprintf(path, sizeof(path), &quot;/proc/self/fd/%s&quot;,
<br/>
                     dp-&gt;d_name);
<br/>
            len = readlink(path, target, sizeof(target));
<br/>
            printf(&quot;%s ==&gt; %.*s\n&quot;, path, (int) len, target);
<br/>
        }
<br/>
    }
<br/>
    closedir(dirp);
}
int
main(int argc, char *argv[])
{
<br/>
    int  fd;
<br/>
    for (size_t j = 1; j &lt; argc; j++) {
<br/>
        fd = open(argv[j], O_RDONLY);
<br/>
        if (fd == -1) {
<br/>
            perror(argv[j]);
<br/>
            exit(EXIT_FAILURE);
<br/>
        }
<br/>
        printf(&quot;%s opened as FD %d\n&quot;, argv[j], fd);
<br/>
    }
<br/>
    show_fds();
<br/>
    printf(&quot;========= About to call close_range() =======\n&quot;);
<br/>
    if (close_range(3, ~0U, 0) == -1) {
<br/>
        perror(&quot;close_range&quot;);
<br/>
        exit(EXIT_FAILURE);
<br/>
    }
<br/>
    show_fds();
<br/>
    exit(EXIT_FAILURE);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2)</p>
