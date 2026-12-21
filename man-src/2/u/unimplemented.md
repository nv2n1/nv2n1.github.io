---

title: "unimplemented(2)"
name: "unimplemented"
section: "2"
letter: "u"
url: "/docs/linux/man/2-unimplemented/"
description: "afs_syscall, break, fattach, fdetach, ftime, getmsg, getpmsg, gtty, isastream, lock, madvise1, mpx, prof, profil, putmsg, putpmsg, security, stty, tuxcall, ulimit, vserver – unimplemented system calls"
---

<p>afs_syscall, break, fattach, fdetach, ftime, getmsg, getpmsg, gtty, isastream, lock, madvise1, mpx, prof, profil, putmsg, putpmsg, security, stty, tuxcall, ulimit, vserver – unimplemented system calls</p> <h2>SYNOPSIS</h2>
<pre><code>Unimplemented system calls.</code></pre><h2>DESCRIPTION</h2>
<p>These system calls are not implemented in the Linux kernel.</p> <h2>RETURN VALUE</h2>
<p>These system calls always return -1 and set <i>errno</i> to <b>ENOSYS</b>.</p> <h2>NOTES</h2>
<p>Note that <b><a href="/docs/linux/man/3-ftime/">ftime</a></b>(3), <b><a href="/docs/linux/man/3-profil/">profil</a></b>(3), and <b><a href="/docs/linux/man/3-ulimit/">ulimit</a></b>(3) are implemented as library functions.</p>
<p>Some system calls, like <b><a href="/docs/linux/man/2-alloc_hugepages/">alloc_hugepages</a></b>(2), <b><a href="/docs/linux/man/2-free_hugepages/">free_hugepages</a></b>(2), <b><a href="/docs/linux/man/2-ioperm/">ioperm</a></b>(2), <b><a href="/docs/linux/man/2-iopl/">iopl</a></b>(2), and <b><a href="/docs/linux/man/2-vm86/">vm86</a></b>(2) exist only on certain architectures.</p>
<p>Some system calls, like <b><a href="/docs/linux/man/2-ipc/">ipc</a></b>(2), <b><a href="/docs/linux/man/2-create_module/">create_module</a></b>(2), <b><a href="/docs/linux/man/2-init_module/">init_module</a></b>(2), and <b><a href="/docs/linux/man/2-delete_module/">delete_module</a></b>(2) exist only when the Linux kernel was built with support for them.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-syscalls/">syscalls</a></b>(2)</p>
