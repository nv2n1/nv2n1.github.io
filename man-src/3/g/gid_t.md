---

title: "gid_t(3)"
name: "gid_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gid_t/"
description: "pid_t, uid_t, gid_t, id_t – process/user/group identifier"
---

<p>pid_t, uid_t, gid_t, id_t – process/user/group identifier</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
typedef /* ... */ pid_t;
typedef /* ... */ uid_t;
typedef /* ... */ gid_t;
typedef /* ... */ id_t;</code></pre><h2>DESCRIPTION</h2>
<p><i>pid_t</i> is a type used for storing process IDs, process group IDs, and session IDs. It is a signed integer type.</p>
<p><i>uid_t</i> is a type used to hold user IDs. It is an integer type.</p>
<p><i>gid_t</i> is a type used to hold group IDs. It is an integer type.</p>
<p><i>id_t</i> is a type used to hold a general identifier. It is an integer type that can be used to contain a <i>pid_t</i>, <i>uid_t</i>, or <i>gid_t</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><i>pid_t</i></dt> 
 
<dt><i>uid_t</i></dt> 
 
<dt><i>gid_t</i></dt> 
<dd>POSIX.1-1988.</dd> 
<dt><i>id_t</i></dt> 
<dd>SUSv1, POSIX.1-2001 XSI, POSIX.1-2008.</dd>
</dl> <h2>NOTES</h2>
<p>The following headers also provide <i>pid_t</i>: <i>&lt;fcntl.h&gt;</i>, <i>&lt;sched.h&gt;</i>, <i>&lt;signal.h&gt;</i>, <i>&lt;spawn.h&gt;</i>, <i>&lt;sys/msg.h&gt;</i>, <i>&lt;sys/sem.h&gt;</i>, <i>&lt;sys/shm.h&gt;</i>, <i>&lt;sys/wait.h&gt;</i>, <i>&lt;termios.h&gt;</i>, <i>&lt;time.h&gt;</i>, <i>&lt;unistd.h&gt;</i>, and <i>&lt;utmpx.h&gt;</i>.</p>
<p>The following headers also provide <i>uid_t</i>: <i>&lt;pwd.h&gt;</i>, <i>&lt;signal.h&gt;</i>, <i>&lt;stropts.h&gt;</i>, <i>&lt;sys/ipc.h&gt;</i>, <i>&lt;sys/stat.h&gt;</i>, and <i>&lt;unistd.h&gt;</i>.</p>
<p>The following headers also provide <i>gid_t</i>: <i>&lt;grp.h&gt;</i>, <i>&lt;pwd.h&gt;</i>, <i>&lt;signal.h&gt;</i>, <i>&lt;stropts.h&gt;</i>, <i>&lt;sys/ipc.h&gt;</i>, <i>&lt;sys/stat.h&gt;</i>, and <i>&lt;unistd.h&gt;</i>.</p>
<p>The following header also provides <i>id_t</i>: <i>&lt;sys/resource.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-getegid/">getegid</a></b>(2), <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2), <b><a href="/docs/linux/man/2-getgid/">getgid</a></b>(2), <b><a href="/docs/linux/man/2-getgroups/">getgroups</a></b>(2), <b><a href="/docs/linux/man/2-getpgid/">getpgid</a></b>(2), <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2), <b><a href="/docs/linux/man/2-getppid/">getppid</a></b>(2), <b><a href="/docs/linux/man/2-getpriority/">getpriority</a></b>(2), <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), <b><a href="/docs/linux/man/2-getresgid/">getresgid</a></b>(2), <b><a href="/docs/linux/man/2-getresuid/">getresuid</a></b>(2), <b><a href="/docs/linux/man/2-getsid/">getsid</a></b>(2), <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2), <b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2), <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2), <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2), <b><a href="/docs/linux/man/3-getgrnam/">getgrnam</a></b>(3), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>
