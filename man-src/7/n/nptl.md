---
title: "nptl(7)"
name: "nptl"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nptl/"
description: "nptl – Native POSIX Threads Library"
---

<p>nptl – Native POSIX Threads Library</p> <h2>DESCRIPTION</h2>
<p>NPTL (Native POSIX Threads Library) is the GNU C library POSIX threads implementation that is used on modern Linux systems.</p> <h3>NPTL and signals</h3>
<p>NPTL makes internal use of the first two real-time signals (signal numbers 32 and 33). One of these signals is used to support thread cancelation and POSIX timers (see <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2)); the other is used as part of a mechanism that ensures all threads in a process always have the same UIDs and GIDs, as required by POSIX. These signals cannot be used in applications.</p>
<p>To prevent accidental use of these signals in applications, which might interfere with the operation of the NPTL implementation, various glibc library functions and system call wrapper functions attempt to hide these signals from applications, as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>SIGRTMIN</b> is defined with the value 34 (rather than 32).</dd> 
<dt>•</dt> 
<dd>The <b><a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a></b>(2), <b><a href="/docs/linux/man/2-sigtimedwait/">sigtimedwait</a></b>(2), and <b><a href="/docs/linux/man/3-sigwait/">sigwait</a></b>(3) interfaces silently ignore requests to wait for these two signals if they are specified in the signal set argument of these calls.</dd> 
<dt>•</dt> 
<dd>The <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2) and <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3) interfaces silently ignore attempts to block these two signals.</dd> 
<dt>•</dt> 
<dd>The <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/3-pthread_kill/">pthread_kill</a></b>(3), and <b><a href="/docs/linux/man/3-pthread_sigqueue/">pthread_sigqueue</a></b>(3) interfaces fail with the error <b>EINVAL</b> (indicating an invalid signal number) if these signals are specified.</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-sigfillset/">sigfillset</a></b>(3) does not include these two signals when it creates a full signal set.</dd>
</dl> <h3>NPTL and process credential changes</h3>
<p>At the Linux kernel level, credentials (user and group IDs) are a per-thread attribute. However, POSIX requires that all of the POSIX threads in a process have the same credentials. To accommodate this requirement, the NPTL implementation wraps all of the system calls that change process credentials with functions that, in addition to invoking the underlying system call, arrange for all other threads in the process to also change their credentials.</p>
<p>The implementation of each of these system calls involves the use of a real-time signal that is sent (using <b><a href="/docs/linux/man/2-tgkill/">tgkill</a></b>(2)) to each of the other threads that must change its credentials. Before sending these signals, the thread that is changing credentials saves the new credential(s) and records the system call being employed in a global buffer. A signal handler in the receiving thread(s) fetches this information and then uses the same system call to change its credentials.</p>
<p>Wrapper functions employing this technique are provided for <b><a href="/docs/linux/man/2-setgid/">setgid</a></b>(2), <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2), <b><a href="/docs/linux/man/2-setegid/">setegid</a></b>(2), <b><a href="/docs/linux/man/2-seteuid/">seteuid</a></b>(2), <b><a href="/docs/linux/man/2-setregid/">setregid</a></b>(2), <b><a href="/docs/linux/man/2-setreuid/">setreuid</a></b>(2), <b><a href="/docs/linux/man/2-setresgid/">setresgid</a></b>(2), <b><a href="/docs/linux/man/2-setresuid/">setresuid</a></b>(2), and <b><a href="/docs/linux/man/2-setgroups/">setgroups</a></b>(2).</p> <h2>STANDARDS</h2>
<p>For details of the conformance of NPTL to the POSIX standard, see <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7).</p> <h2>NOTES</h2>
<p>POSIX says that any thread in any process with access to the memory containing a process-shared (<b>PTHREAD_PROCESS_SHARED</b>) mutex can operate on that mutex. However, on 64-bit x86 systems, the mutex definition for x86-64 is incompatible with the mutex definition for i386, meaning that 32-bit and 64-bit binaries can't share mutexes on x86-64 systems.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7), <b><a href="/docs/linux/man/7-standards/">standards</a></b>(7)</p>
