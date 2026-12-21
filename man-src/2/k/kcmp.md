---

title: "kcmp(2)"
name: "kcmp"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kcmp/"
description: "kcmp – compare two processes to determine if they share a kernel resource"
---

<p>kcmp – compare two processes to determine if they share a kernel resource</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/kcmp.h&gt;       /* Definition of KCMP_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_kcmp, pid_t pid1, pid_t pid2, int type,
            unsigned long idx1, unsigned long idx2);</code></pre><p>Note: glibc provides no wrapper for kcmp(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>kcmp</b>() system call can be used to check whether the two processes identified by <i>pid1</i> and <i>pid2</i> share a kernel resource such as virtual memory, file descriptors, and so on.</p>
<p>Permission to employ <b>kcmp</b>() is governed by ptrace access mode <b>PTRACE_MODE_READ_REALCREDS</b> checks against both <i>pid1</i> and <i>pid2</i>; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</p>
<p>The <i>type</i> argument specifies which resource is to be compared in the two processes. It has one of the following values:</p>
<dl> 
<dt><b>KCMP_FILE</b></dt> 
<dd>Check whether a file descriptor <i>idx1</i> in the process <i>pid1</i> refers to the same open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) as file descriptor <i>idx2</i> in the process <i>pid2</i>. The existence of two file descriptors that refer to the same open file description can occur as a result of <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2) (and similar) <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), or passing file descriptors via a domain socket (see <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)).</dd> 
<dt><b>KCMP_FILES</b></dt> 
<dd>Check whether the processes share the same set of open file descriptors. The arguments <i>idx1</i> and <i>idx2</i> are ignored. See the discussion of the <b>CLONE_FILES</b> flag in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</dd> 
<dt><b>KCMP_FS</b></dt> 
<dd>Check whether the processes share the same filesystem information (i.e., file mode creation mask, working directory, and filesystem root). The arguments <i>idx1</i> and <i>idx2</i> are ignored. See the discussion of the <b>CLONE_FS</b> flag in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</dd> 
<dt><b>KCMP_IO</b></dt> 
<dd>Check whether the processes share I/O context. The arguments <i>idx1</i> and <i>idx2</i> are ignored. See the discussion of the <b>CLONE_IO</b> flag in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</dd> 
<dt><b>KCMP_SIGHAND</b></dt> 
<dd>Check whether the processes share the same table of signal dispositions. The arguments <i>idx1</i> and <i>idx2</i> are ignored. See the discussion of the <b>CLONE_SIGHAND</b> flag in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</dd> 
<dt><b>KCMP_SYSVSEM</b></dt> 
<dd>Check whether the processes share the same list of System V semaphore undo operations. The arguments <i>idx1</i> and <i>idx2</i> are ignored. See the discussion of the <b>CLONE_SYSVSEM</b> flag in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</dd> 
<dt><b>KCMP_VM</b></dt> 
<dd>Check whether the processes share the same address space. The arguments <i>idx1</i> and <i>idx2</i> are ignored. See the discussion of the <b>CLONE_VM</b> flag in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</dd> 
<dt><b>KCMP_EPOLL_TFD</b> (since Linux 4.13)</dt> 
<dd>Check whether the file descriptor <i>idx1</i> of the process <i>pid1</i> is present in the <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) instance described by <i>idx2</i> of the process <i>pid2</i>. The argument <i>idx2</i> is a pointer to a structure where the target file is described. This structure has the form:</dd>
</dl>

<pre>struct kcmp_epoll_slot {
    __u32 efd;
    __u32 tfd;
    __u64 toff;
};
</pre><p>Within this structure, <i>efd</i> is an epoll file descriptor returned from <b><a href="/docs/linux/man/2-epoll_create/">epoll_create</a></b>(2), <i>tfd</i> is a target file descriptor number, and <i>toff</i> is a target file offset counted from zero. Several different targets may be registered with the same file descriptor number and setting a specific offset helps to investigate each of them.</p>
<p>Note the <b>kcmp</b>() is not protected against false positives which may occur if the processes are currently running. One should stop the processes by sending <b>SIGSTOP</b> (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)) prior to inspection with this system call to obtain meaningful results.</p> <h2>RETURN VALUE</h2>
<p>The return value of a successful call to <b>kcmp</b>() is simply the result of arithmetic comparison of kernel pointers (when the kernel compares resources, it uses their memory addresses).</p>
<p>The easiest way to explain is to consider an example. Suppose that <i>v1</i> and <i>v2</i> are the addresses of appropriate resources, then the return value is one of the following:</p> <dl> 
<dt><b>0</b></dt> 
<dd><i>v1</i> is equal to <i>v2</i>; in other words, the two processes share the resource.</dd> 
<dt><b>1</b></dt> 
<dd><i>v1</i> is less than <i>v2</i>.</dd> 
<dt><b>2</b></dt> 
<dd><i>v1</i> is greater than <i>v2</i>.</dd> 
<dt><b>3</b></dt> 
<dd><i>v1</i> is not equal to <i>v2</i>, but ordering information is unavailable.</dd>
</dl> <p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p><b>kcmp</b>() was designed to return values suitable for sorting. This is particularly handy if one needs to compare a large number of file descriptors.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>type</i> is <b>KCMP_FILE</b> and <i>fd1</i> or <i>fd2</i> is not an open file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The epoll slot addressed by <i>idx2</i> is outside of the user's address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>type</i> is invalid.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The target file is not present in <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) instance.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Insufficient permission to inspect process resources. The <b>CAP_SYS_PTRACE</b> capability is required to inspect processes that you do not own. Other ptrace limitations may also apply, such as <b>CONFIG_SECURITY_YAMA</b>, which, when <i>/proc/sys/kernel/yama/ptrace_scope</i> is 2, limits <b>kcmp</b>() to child processes; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd> 
<dt><b>ESRCH</b></dt> 
<dd>Process <i>pid1</i> or <i>pid2</i> does not exist.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.5.</p>
<p>Before Linux 5.12, this system call is available only if the kernel is configured with <b>CONFIG_CHECKPOINT_RESTORE</b>, since the original purpose of the system call was for the checkpoint/restore in user space (CRIU) feature. (The alternative to this system call would have been to expose suitable process information via the <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) filesystem; this was deemed to be unsuitable for security reasons.) Since Linux 5.12, this system call is also available if the kernel is configured with <b>CONFIG_KCMP</b>.</p> <h2>NOTES</h2>
<p>See <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) for some background information on the shared resources referred to on this page.</p> <h2>EXAMPLES</h2>
<p>The program below uses <b>kcmp</b>() to test whether pairs of file descriptors refer to the same open file description. The program tests different cases for the file descriptor pairs, as described in the program output. An example run of the program is as follows:</p>

<pre>$<b> ./a.out</b>;
Parent PID is 1144
Parent opened file on FD 3
PID of child of fork() is 1145
	Compare duplicate FDs from different processes:
		kcmp(1145, 1144, KCMP_FILE, 3, 3) ==&gt; same
Child opened file on FD 4
	Compare FDs from distinct open()s in same process:
		kcmp(1145, 1145, KCMP_FILE, 3, 4) ==&gt; different
Child duplicated FD 3 to create FD 5
	Compare duplicated FDs in same process:
		kcmp(1145, 1145, KCMP_FILE, 3, 5) ==&gt; same
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;linux/kcmp.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/syscall.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;sys/wait.h&gt;
#include &lt;unistd.h&gt;
static int
kcmp(pid_t pid1, pid_t pid2, int type,
     unsigned long idx1, unsigned long idx2)
{
    return syscall(SYS_kcmp, pid1, pid2, type, idx1, idx2);
}
static void
test_kcmp(char *msg, pid_t pid1, pid_t pid2, int fd_a, int fd_b)
{
    printf(&quot;\t%s\n&quot;, msg);
    printf(&quot;\t\tkcmp(%jd, %jd, KCMP_FILE, %d, %d) ==&gt; %s\n&quot;,
           (intmax_t) pid1, (intmax_t) pid2, fd_a, fd_b,
           (kcmp(pid1, pid2, KCMP_FILE, fd_a, fd_b) == 0) ?
                        &quot;same&quot; : &quot;different&quot;);
}
int
main(void)
{
    int                fd1, fd2, fd3;
    static const char  pathname[] = &quot;/tmp/kcmp.test&quot;;
    fd1 = open(pathname, O_CREAT | O_RDWR, 0600);
    if (fd1 == -1)
        err(EXIT_FAILURE, &quot;open&quot;);
    printf(&quot;Parent PID is %jd\n&quot;, (intmax_t) getpid());
    printf(&quot;Parent opened file on FD %d\n\n&quot;, fd1);
    switch (fork()) {
    case -1:
        err(EXIT_FAILURE, &quot;fork&quot;);
    case 0:
        printf(&quot;PID of child of fork() is %jd\n&quot;, (intmax_t) getpid());
        test_kcmp(&quot;Compare duplicate FDs from different processes:&quot;,
                  getpid(), getppid(), fd1, fd1);
        fd2 = open(pathname, O_CREAT | O_RDWR, 0600);
        if (fd2 == -1)
            err(EXIT_FAILURE, &quot;open&quot;);
        printf(&quot;Child opened file on FD %d\n&quot;, fd2);
        test_kcmp(&quot;Compare FDs from distinct open()s in same process:&quot;,
                  getpid(), getpid(), fd1, fd2);
        fd3 = dup(fd1);
        if (fd3 == -1)
            err(EXIT_FAILURE, &quot;dup&quot;);
        printf(&quot;Child duplicated FD %d to create FD %d\n&quot;, fd1, fd3);
        test_kcmp(&quot;Compare duplicated FDs in same process:&quot;,
                  getpid(), getpid(), fd1, fd3);
        break;
    default:
        wait(NULL);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2)</p>
