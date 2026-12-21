---

title: "setpgid(2)"
name: "setpgid"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setpgid/"
description: "setpgid, getpgid, setpgrp, getpgrp – set/get process group"
---

<p>setpgid, getpgid, setpgrp, getpgrp – set/get process group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int setpgid(pid_t pid, pid_t pgid);
pid_t getpgid(pid_t pid);
pid_t getpgrp(void);                            /* POSIX.1 version */
[[deprecated]] pid_t getpgrp(pid_t pid);        /* BSD version */
int setpgrp(void);                              /* System V version */
[[deprecated]] int setpgrp(pid_t pid, pid_t pgid);  /* BSD version */</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getpgid():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L</code></pre><p>setpgrp() (POSIX.1):</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE</code></pre><p>setpgrp() (BSD), getpgrp() (BSD):</p><pre><code>    [These are available only before glibc 2.19]
    _BSD_SOURCE &amp;&amp;
        ! (_POSIX_SOURCE || _POSIX_C_SOURCE || _XOPEN_SOURCE
            || _GNU_SOURCE || _SVID_SOURCE)</code></pre><h2>DESCRIPTION</h2>
<p>All of these interfaces are available on Linux, and are used for getting and setting the process group ID (PGID) of a process. The preferred, POSIX.1-specified ways of doing this are: <b>getpgrp</b>(void), for retrieving the calling process's PGID; and <b>setpgid</b>(), for setting a process's PGID.</p>
<p><b>setpgid</b>() sets the PGID of the process specified by <i>pid</i> to <i>pgid</i>. If <i>pid</i> is zero, then the process ID of the calling process is used. If <i>pgid</i> is zero, then the PGID of the process specified by <i>pid</i> is made the same as its process ID. If <b>setpgid</b>() is used to move a process from one process group to another (as is done by some shells when creating pipelines), both process groups must be part of the same session (see <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2) and <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)). In this case, the <i>pgid</i> specifies an existing process group to be joined and the session ID of that group must match the session ID of the joining process.</p>
<p>The POSIX.1 version of <b>getpgrp</b>(), which takes no arguments, returns the PGID of the calling process.</p>
<p><b>getpgid</b>() returns the PGID of the process specified by <i>pid</i>. If <i>pid</i> is zero, the process ID of the calling process is used. (Retrieving the PGID of a process other than the caller is rarely necessary, and the POSIX.1 <b>getpgrp</b>() is preferred for that task.)</p>
<p>The System V-style <b>setpgrp</b>(), which takes no arguments, is equivalent to <i>setpgid(0, 0)</i>.</p>
<p>The BSD-specific <b>setpgrp</b>() call, which takes arguments <i>pid</i> and <i>pgid</i>, is a wrapper function that calls</p>

<pre>setpgid(pid, pgid)
</pre><p>Since glibc 2.19, the BSD-specific <b>setpgrp</b>() function is no longer exposed by <i>&lt;unistd.h&gt;</i>; calls should be replaced with the <b>setpgid</b>() call shown above.</p>
<p>The BSD-specific <b>getpgrp</b>() call, which takes a single <i>pid</i> argument, is a wrapper function that calls</p>

<pre>getpgid(pid)
</pre><p>Since glibc 2.19, the BSD-specific <b>getpgrp</b>() function is no longer exposed by <i>&lt;unistd.h&gt;</i>; calls should be replaced with calls to the POSIX.1 <b>getpgrp</b>() which takes no arguments (if the intent is to obtain the caller's PGID), or with the <b>getpgid</b>() call shown above.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>setpgid</b>() and <b>setpgrp</b>() return zero. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>The POSIX.1 <b>getpgrp</b>() always returns the PGID of the caller.</p>
<p><b>getpgid</b>(), and the BSD-specific <b>getpgrp</b>() return a process group on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>An attempt was made to change the process group ID of one of the children of the calling process and the child had already performed an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) (<b>setpgid</b>(), <b>setpgrp</b>()).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>pgid</i> is less than 0 (<b>setpgid</b>(), <b>setpgrp</b>()).</dd> 
<dt><b>EPERM</b></dt> 
<dd>An attempt was made to move a process into a process group in a different session, or to change the process group ID of one of the children of the calling process and the child was in a different session, or to change the process group ID of a session leader (<b>setpgid</b>(), <b>setpgrp</b>()).</dd> 
<dt><b>EPERM</b></dt> 
<dd>The target process group does not exist. (<b>setpgid</b>(), <b>setpgrp</b>()).</dd> 
<dt><b>ESRCH</b></dt> 
<dd>For <b>getpgid</b>(): <i>pid</i> does not match any process. For <b>setpgid</b>(): <i>pid</i> is not the calling process and not a child of the calling process.</dd>
</dl> <h2>STANDARDS</h2>
<dl> 
<dt><b>getpgid</b>()</dt> 
 
<dt><b>setpgid</b>()</dt> 
 
<dt><b>getpgrp</b>() (no args)</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>setpgrp</b>()</dt> 
 
<dt><b>getpgrp</b>() (1 arg)</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>getpgid</b>()</dt> 
 
<dt><b>setpgid</b>()</dt> 
 
<dt><b>getpgrp</b>() (no args)</dt> 
<dd>POSIX.1-2001.</dd> 
<dt><b>setpgrp</b>() (no args)</dt> 
<dd>POSIX.1-2001. Obsoleted in POSIX.1-2008. Removed in POSIX.1-2024.</dd> 
<dt><b>setpgrp</b>() (2 args)</dt> 
 
<dt><b>getpgrp</b>() (1 arg)</dt> 
<dd>4.2BSD.</dd>
</dl> <h2>NOTES</h2>
<p>A child created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits its parent's process group ID. The PGID is preserved across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>Each process group is a member of a session and each process is a member of the session of which its process group is a member. (See <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7).)</p>
<p>A session can have a controlling terminal. At any time, one (and only one) of the process groups in the session can be the foreground process group for the terminal; the remaining process groups are in the background. If a signal is generated from the terminal (e.g., typing the interrupt key to generate <b>SIGINT</b>), that signal is sent to the foreground process group. (See <b><a href="/docs/linux/man/3-termios/">termios</a></b>(3type) for a description of the characters that generate signals.) Only the foreground process group may <b><a href="/docs/linux/man/2-read/">read</a></b>(2) from the terminal; if a background process group tries to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) from the terminal, then the group is sent a <b>SIGTTIN</b> signal, which suspends it. The <b><a href="/docs/linux/man/3-tcgetpgrp/">tcgetpgrp</a></b>(3) and <b><a href="/docs/linux/man/3-tcsetpgrp/">tcsetpgrp</a></b>(3) functions are used to get/set the foreground process group of the controlling terminal.</p>
<p>The <b>setpgid</b>() and <b>getpgrp</b>() calls are used by programs such as <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) to create process groups in order to implement shell job control.</p>
<p>If the termination of a process causes a process group to become orphaned, and if any member of the newly orphaned process group is stopped, then a <b>SIGHUP</b> signal followed by a <b>SIGCONT</b> signal will be sent to each process in the newly orphaned process group. An orphaned process group is one in which the parent of every member of process group is either itself also a member of the process group or is a member of a process group in a different session (see also <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2), <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2), <b><a href="/docs/linux/man/3-tcgetpgrp/">tcgetpgrp</a></b>(3), <b><a href="/docs/linux/man/3-tcsetpgrp/">tcsetpgrp</a></b>(3), <b><a href="/docs/linux/man/3-termios/">termios</a></b>(3type), <b>termios</b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>
