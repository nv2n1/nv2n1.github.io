---
title: "rights(4)"
name: "rights"
section: "4"
letter: "r"
url: "/docs/linux/man/4-rights/"
description: "Capability rights – Capsicum capability rights for file descriptors"
---

<p><code>Capability rights</code> – Capsicum capability rights for file descriptors</p> <h2>DESCRIPTION</h2>
<p>When a file descriptor is created by a function such as <a href="/docs/linux/man/2-accept/">accept</a>(2), <a href="/docs/linux/man/2-accept4/">accept4</a>(2), <a href="/docs/linux/man/2-fhopen/">fhopen</a>(2), <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2), <a href="/docs/linux/man/2-mq_open/">mq_open</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-openat/">openat</a>(2), <a href="/docs/linux/man/2-pdfork/">pdfork</a>(2), <a href="/docs/linux/man/2-pipe/">pipe</a>(2), <a href="/docs/linux/man/2-shm_open/">shm_open</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2) or <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2), it is assigned all capability rights. Those rights can be reduced (but never expanded) by using the <a href="/docs/linux/man/2-cap_rights_limit/">cap_rights_limit</a>(2), <a href="/docs/linux/man/2-cap_fcntls_limit/">cap_fcntls_limit</a>(2) and <a href="/docs/linux/man/2-cap_ioctls_limit/">cap_ioctls_limit</a>(2) system calls. Once capability rights are reduced, operations on the file descriptor will be limited to those permitted by rights.</p>
<p>The complete list of capability rights is provided below. The <var>cap_rights_t</var> type is used to store list of capability rights. The cap_rights_init(3) family of functions should be used to manage the structure.</p> <h2>RIGHTS</h2>
<p>The following rights may be specified in a rights mask:</p>
<dl> 
<dt><code>CAP_ACCEPT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-accept/">accept</a>(2) and <a href="/docs/linux/man/2-accept4/">accept4</a>(2).</dd> 
<dt><code>CAP_ACL_CHECK</code></dt> 
<dd>Permit acl_valid_fd_np(3).</dd> 
<dt><code>CAP_ACL_DELETE</code></dt> 
<dd>Permit acl_delete_fd_np(3).</dd> 
<dt><code>CAP_ACL_GET</code></dt> 
<dd>Permit <a href="/docs/linux/man/3-acl_get_fd/">acl_get_fd</a>(3) and acl_get_fd_np(3).</dd> 
<dt><code>CAP_ACL_SET</code></dt> 
<dd>Permit <a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a>(3) and acl_set_fd_np(3).</dd> 
<dt><code>CAP_BIND</code></dt> 
<dd>When not in capabilities mode, permit <a href="/docs/linux/man/2-bind/">bind</a>(2) and <a href="/docs/linux/man/2-bindat/">bindat</a>(2) with special value <code>AT_FDCWD</code> in the <var>fd</var> parameter. Note that sockets can also become bound implicitly as a result of <a href="/docs/linux/man/2-connect/">connect</a>(2) or <a href="/docs/linux/man/2-send/">send</a>(2), and that socket options set with <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) may also affect binding behavior.</dd> 
<dt><code>CAP_BINDAT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-bindat/">bindat</a>(2). This right has to be present on the directory descriptor. This right includes the <code>CAP_LOOKUP</code> right.</dd> 
<dt><code>CAP_CHFLAGSAT</code></dt> 
<dd>An alias to <code>CAP_FCHFLAGS</code> and <code>CAP_LOOKUP</code>.</dd> 
<dt><code>CAP_CONNECT</code></dt> 
<dd>When not in capabilities mode, permit <a href="/docs/linux/man/2-connect/">connect</a>(2) and <a href="/docs/linux/man/2-connectat/">connectat</a>(2) with special value <code>AT_FDCWD</code> in the <var>fd</var> parameter. This right is also required for <a href="/docs/linux/man/2-sendto/">sendto</a>(2) with a non-NULL destination address.</dd> 
<dt><code>CAP_CONNECTAT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-connectat/">connectat</a>(2). This right has to be present on the directory descriptor. This right includes the <code>CAP_LOOKUP</code> right.</dd> 
<dt><code>CAP_CREATE</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-openat/">openat</a>(2) with the <code>O_CREAT</code> flag.</dd> 
<dt><code>CAP_EVENT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), and <a href="/docs/linux/man/2-kevent/">kevent</a>(2) to be used in monitoring the file descriptor for events.</dd> 
<dt><code>CAP_EXTATTR_DELETE</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-extattr_delete_fd/">extattr_delete_fd</a>(2).</dd> 
<dt><code>CAP_EXTATTR_GET</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-extattr_get_fd/">extattr_get_fd</a>(2).</dd> 
<dt><code>CAP_EXTATTR_LIST</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-extattr_list_fd/">extattr_list_fd</a>(2).</dd> 
<dt><code>CAP_EXTATTR_SET</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-extattr_set_fd/">extattr_set_fd</a>(2).</dd> 
<dt><code>CAP_FCHDIR</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-fchdir/">fchdir</a>(2).</dd> 
<dt><code>CAP_FCHFLAGS</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-fchflags/">fchflags</a>(2) and <a href="/docs/linux/man/2-chflagsat/">chflagsat</a>(2) if the <code>CAP_LOOKUP</code> right is also present.</dd> 
<dt><code>CAP_FCHMOD</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-fchmod/">fchmod</a>(2) and <a href="/docs/linux/man/2-fchmodat/">fchmodat</a>(2) if the <code>CAP_LOOKUP</code> right is also present.</dd> 
<dt><code>CAP_FCHMODAT</code></dt> 
<dd>An alias to <code>CAP_FCHMOD</code> and <code>CAP_LOOKUP</code>.</dd> 
<dt><code>CAP_FCHOWN</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-fchown/">fchown</a>(2) and <a href="/docs/linux/man/2-fchownat/">fchownat</a>(2) if the <code>CAP_LOOKUP</code> right is also present.</dd> 
<dt><code>CAP_FCHOWNAT</code></dt> 
<dd>An alias to <code>CAP_FCHOWN</code> and <code>CAP_LOOKUP</code>.</dd> 
<dt><code>CAP_FCNTL</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2). Note that only the <code>F_GETFL</code>, <code>F_SETFL</code>, <code>F_GETOWN</code> and <code>F_SETOWN</code> commands require this capability right. Also note that the list of permitted commands can be further limited with the <a href="/docs/linux/man/2-cap_fcntls_limit/">cap_fcntls_limit</a>(2) system call.</dd> 
<dt><code>CAP_FEXECVE</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-fexecve/">fexecve</a>(2) and <a href="/docs/linux/man/2-openat/">openat</a>(2) with the <code>O_EXEC</code> flag; <code>CAP_READ</code> is also required.</dd> 
<dt><code>CAP_FLOCK</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-flock/">flock</a>(2), <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) (with <code>F_GETLK</code>, <code>F_SETLK</code>, <code>F_SETLKW</code> or <code>F_SETLK_REMOTE</code> flag) and <a href="/docs/linux/man/2-openat/">openat</a>(2) (with <code>O_EXLOCK</code> or <code>O_SHLOCK</code> flag).</dd> 
<dt><code>CAP_FPATHCONF</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-fpathconf/">fpathconf</a>(2).</dd> 
<dt><code>CAP_FSCK</code></dt> 
<dd>Permit UFS background-fsck operations on the descriptor.</dd> 
<dt><code>CAP_FSTAT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-fstat/">fstat</a>(2) and <a href="/docs/linux/man/2-fstatat/">fstatat</a>(2) if the <code>CAP_LOOKUP</code> right is also present.</dd> 
<dt><code>CAP_FSTATAT</code></dt> 
<dd>An alias to <code>CAP_FSTAT</code> and <code>CAP_LOOKUP</code>.</dd> 
<dt><code>CAP_FSTATFS</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-fstatfs/">fstatfs</a>(2).</dd> 
<dt><code>CAP_FSYNC</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-aio_fsync/">aio_fsync</a>(2), <a href="/docs/linux/man/2-fdatasync/">fdatasync</a>(2), <a href="/docs/linux/man/2-fsync/">fsync</a>(2) and <a href="/docs/linux/man/2-openat/">openat</a>(2) with <code>O_FSYNC</code> or <code>O_SYNC</code> flag.</dd> 
<dt><code>CAP_FTRUNCATE</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2) and <a href="/docs/linux/man/2-openat/">openat</a>(2) with the <code>O_TRUNC</code> flag.</dd> 
<dt><code>CAP_FUTIMES</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-futimens/">futimens</a>(2) and <a href="/docs/linux/man/2-futimes/">futimes</a>(2), and permit <a href="/docs/linux/man/2-futimesat/">futimesat</a>(2) and <a href="/docs/linux/man/2-utimensat/">utimensat</a>(2) if the <code>CAP_LOOKUP</code> right is also present.</dd> 
<dt><code>CAP_FUTIMESAT</code></dt> 
<dd>An alias to <code>CAP_FUTIMES</code> and <code>CAP_LOOKUP</code>.</dd> 
<dt><code>CAP_GETPEERNAME</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-getpeername/">getpeername</a>(2).</dd> 
<dt><code>CAP_GETSOCKNAME</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-getsockname/">getsockname</a>(2).</dd> 
<dt><code>CAP_GETSOCKOPT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2).</dd> 
<dt><code>CAP_IOCTL</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2). Be aware that this system call has enormous scope, including potentially global scope for some objects. The list of permitted ioctl commands can be further limited with the <a href="/docs/linux/man/2-cap_ioctls_limit/">cap_ioctls_limit</a>(2) system call.</dd> 
<dt><code>CAP_KQUEUE</code></dt> 
<dd>An alias to <code>CAP_KQUEUE_CHANGE</code> and <code>CAP_KQUEUE_EVENT</code>.</dd> 
<dt><code>CAP_KQUEUE_CHANGE</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-kevent/">kevent</a>(2) on a <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2) descriptor that modifies list of monitored events (the <var>changelist</var> argument is non-NULL).</dd> 
<dt><code>CAP_KQUEUE_EVENT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-kevent/">kevent</a>(2) on a <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2) descriptor that monitors events (the <var>eventlist</var> argument is non-NULL). <code>CAP_EVENT</code> is also required on file descriptors that will be monitored using <a href="/docs/linux/man/2-kevent/">kevent</a>(2).</dd> 
<dt><code>CAP_LINKAT_SOURCE</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-linkat/">linkat</a>(2) on the source directory descriptor. This right includes the <code>CAP_LOOKUP</code> right. <p>Warning: <code>CAP_LINKAT_SOURCE</code> makes it possible to link files in a directory for which file descriptors exist that have additional rights. For example, a file stored in a directory that does not allow <code>CAP_READ</code> may be linked in another directory that does allow <code>CAP_READ</code>, thereby granting read access to a file that is otherwise unreadable.</p> </dd> 
<dt><code>CAP_LINKAT_TARGET</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-linkat/">linkat</a>(2) on the target directory descriptor. This right includes the <code>CAP_LOOKUP</code> right.</dd> 
<dt><code>CAP_LISTEN</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-listen/">listen</a>(2); not much use (generally) without <code>CAP_BIND</code>.</dd> 
<dt><code>CAP_LOOKUP</code></dt> 
<dd>Permit the file descriptor to be used as a starting directory for calls such as <a href="/docs/linux/man/2-linkat/">linkat</a>(2), <a href="/docs/linux/man/2-openat/">openat</a>(2), and <a href="/docs/linux/man/2-unlinkat/">unlinkat</a>(2).</dd> 
<dt><code>CAP_MAC_GET</code></dt> 
<dd>Permit mac_get_fd(3).</dd> 
<dt><code>CAP_MAC_SET</code></dt> 
<dd>Permit mac_set_fd(3).</dd> 
<dt><code>CAP_MKDIRAT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-mkdirat/">mkdirat</a>(2). This right includes the <code>CAP_LOOKUP</code> right.</dd> 
<dt><code>CAP_MKFIFOAT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-mkfifoat/">mkfifoat</a>(2). This right includes the <code>CAP_LOOKUP</code> right.</dd> 
<dt><code>CAP_MKNODAT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-mknodat/">mknodat</a>(2). This right includes the <code>CAP_LOOKUP</code> right.</dd> 
<dt><code>CAP_MMAP</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-mmap/">mmap</a>(2) with the <code>PROT_NONE</code> protection.</dd> 
<dt><code>CAP_MMAP_R</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-mmap/">mmap</a>(2) with the <code>PROT_READ</code> protection. This right includes the <code>CAP_READ</code> and <code>CAP_SEEK</code> rights.</dd> 
<dt><code>CAP_MMAP_RW</code></dt> 
<dd>An alias to <code>CAP_MMAP_R</code> and <code>CAP_MMAP_W</code>.</dd> 
<dt><code>CAP_MMAP_RWX</code></dt> 
<dd>An alias to <code>CAP_MMAP_R</code>, <code>CAP_MMAP_W</code> and <code>CAP_MMAP_X</code>.</dd> 
<dt><code>CAP_MMAP_RX</code></dt> 
<dd>An alias to <code>CAP_MMAP_R</code> and <code>CAP_MMAP_X</code>.</dd> 
<dt><code>CAP_MMAP_W</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-mmap/">mmap</a>(2) with the <code>PROT_WRITE</code> protection. This right includes the <code>CAP_WRITE</code> and <code>CAP_SEEK</code> rights.</dd> 
<dt><code>CAP_MMAP_WX</code></dt> 
<dd>An alias to <code>CAP_MMAP_W</code> and <code>CAP_MMAP_X</code>.</dd> 
<dt><code>CAP_MMAP_X</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-mmap/">mmap</a>(2) with the <code>PROT_EXEC</code> protection. This right includes the <code>CAP_SEEK</code> right.</dd> 
<dt><code>CAP_PDGETPID</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-pdgetpid/">pdgetpid</a>(2).</dd> 
<dt><code>CAP_PDKILL</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-pdkill/">pdkill</a>(2).</dd> 
<dt><code>CAP_PEELOFF</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-sctp_peeloff/">sctp_peeloff</a>(2).</dd> 
<dt><code>CAP_PREAD</code></dt> 
<dd>An alias to <code>CAP_READ</code> and <code>CAP_SEEK</code>.</dd> 
<dt><code>CAP_PWRITE</code></dt> 
<dd>An alias to <code>CAP_SEEK</code> and <code>CAP_WRITE</code>.</dd> 
<dt><code>CAP_READ</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-aio_read/">aio_read</a>(2) (<code>CAP_SEEK</code> is also required), <a href="/docs/linux/man/2-openat/">openat</a>(2) with the <code>O_RDONLY flag,</code> <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-readv/">readv</a>(2), <a href="/docs/linux/man/2-recv/">recv</a>(2), <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2), <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2), <a href="/docs/linux/man/2-pread/">pread</a>(2) (<code>CAP_SEEK</code> is also required), <a href="/docs/linux/man/2-preadv/">preadv</a>(2) (<code>CAP_SEEK</code> is also required) and related system calls.</dd> 
<dt><code>CAP_RECV</code></dt> 
<dd>An alias to <code>CAP_READ</code>.</dd> 
<dt><code>CAP_RENAMEAT_SOURCE</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-renameat/">renameat</a>(2) on the source directory descriptor. This right includes the <code>CAP_LOOKUP</code> right. <p>Warning: <code>CAP_RENAMEAT_SOURCE</code> makes it possible to move files to a directory for which file descriptors exist that have additional rights. For example, a file stored in a directory that does not allow <code>CAP_READ</code> may be moved to another directory that does allow <code>CAP_READ</code>, thereby granting read access to a file that is otherwise unreadable.</p> </dd> 
<dt><code>CAP_RENAMEAT_TARGET</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-renameat/">renameat</a>(2) on the target directory descriptor. This right includes the <code>CAP_LOOKUP</code> right.</dd> 
<dt><code>CAP_SEEK</code></dt> 
<dd>Permit operations that seek on the file descriptor, such as <a href="/docs/linux/man/2-lseek/">lseek</a>(2), but also required for I/O system calls that can read or write at any position in the file, such as <a href="/docs/linux/man/2-pread/">pread</a>(2) and <a href="/docs/linux/man/2-pwrite/">pwrite</a>(2).</dd> 
<dt><code>CAP_SEM_GETVALUE</code></dt> 
<dd>Permit <a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a>(3).</dd> 
<dt><code>CAP_SEM_POST</code></dt> 
<dd>Permit <a href="/docs/linux/man/3-sem_post/">sem_post</a>(3).</dd> 
<dt><code>CAP_SEM_WAIT</code></dt> 
<dd>Permit <a href="/docs/linux/man/3-sem_wait/">sem_wait</a>(3) and <a href="/docs/linux/man/3-sem_trywait/">sem_trywait</a>(3).</dd> 
<dt><code>CAP_SEND</code></dt> 
<dd>An alias to <code>CAP_WRITE</code>.</dd> 
<dt><code>CAP_SETSOCKOPT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2); this controls various aspects of socket behavior and may affect binding, connecting, and other behaviors with global scope.</dd> 
<dt><code>CAP_SHUTDOWN</code></dt> 
<dd>Permit explicit <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2); closing the socket will also generally shut down any connections on it.</dd> 
<dt><code>CAP_SYMLINKAT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-symlinkat/">symlinkat</a>(2). This right includes the <code>CAP_LOOKUP</code> right.</dd> 
<dt><code>CAP_TTYHOOK</code></dt> 
<dd>Allow configuration of TTY hooks, such as snp(4), on the file descriptor.</dd> 
<dt><code>CAP_UNLINKAT</code></dt> 
<dd>Permit <a href="/docs/linux/man/2-unlinkat/">unlinkat</a>(2) and <a href="/docs/linux/man/2-renameat/">renameat</a>(2). This right is only required for <a href="/docs/linux/man/2-renameat/">renameat</a>(2) on the destination directory descriptor if the destination object already exists and will be removed by the rename. This right includes the <code>CAP_LOOKUP</code> right.</dd> 
<dt><code>CAP_WRITE</code></dt> 
<dd>Allow <a href="/docs/linux/man/2-aio_write/">aio_write</a>(2), <a href="/docs/linux/man/2-openat/">openat</a>(2) with <code>O_WRONLY</code> and <code>O_APPEND</code> flags set, <a href="/docs/linux/man/2-send/">send</a>(2), <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2), <a href="/docs/linux/man/2-sendto/">sendto</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), <a href="/docs/linux/man/2-writev/">writev</a>(2), <a href="/docs/linux/man/2-pwrite/">pwrite</a>(2), <a href="/docs/linux/man/2-pwritev/">pwritev</a>(2) and related system calls. For <a href="/docs/linux/man/2-sendto/">sendto</a>(2) with a non-NULL connection address, <code>CAP_CONNECT</code> is also required. For <a href="/docs/linux/man/2-openat/">openat</a>(2) with the <code>O_WRONLY</code> flag, but without the <code>O_APPEND</code> flag, <code>CAP_SEEK</code> is also required. For <a href="/docs/linux/man/2-aio_write/">aio_write</a>(2), <a href="/docs/linux/man/2-pwrite/">pwrite</a>(2) and <a href="/docs/linux/man/2-pwritev/">pwritev</a>(2) <code>CAP_SEEK</code> is also required.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-accept/">accept</a>(2), <a href="/docs/linux/man/2-accept4/">accept4</a>(2), <a href="/docs/linux/man/2-aio_fsync/">aio_fsync</a>(2), <a href="/docs/linux/man/2-aio_read/">aio_read</a>(2), <a href="/docs/linux/man/2-aio_write/">aio_write</a>(2), <a href="/docs/linux/man/2-bind/">bind</a>(2), <a href="/docs/linux/man/2-bindat/">bindat</a>(2), <a href="/docs/linux/man/2-cap_enter/">cap_enter</a>(2), <a href="/docs/linux/man/2-cap_fcntls_limit/">cap_fcntls_limit</a>(2), <a href="/docs/linux/man/2-cap_ioctls_limit/">cap_ioctls_limit</a>(2), <a href="/docs/linux/man/2-cap_rights_limit/">cap_rights_limit</a>(2), <a href="/docs/linux/man/2-chflagsat/">chflagsat</a>(2), <a href="/docs/linux/man/2-connect/">connect</a>(2), <a href="/docs/linux/man/2-connectat/">connectat</a>(2), <a href="/docs/linux/man/2-extattr_delete_fd/">extattr_delete_fd</a>(2), <a href="/docs/linux/man/2-extattr_get_fd/">extattr_get_fd</a>(2), <a href="/docs/linux/man/2-extattr_list_fd/">extattr_list_fd</a>(2), <a href="/docs/linux/man/2-extattr_set_fd/">extattr_set_fd</a>(2), <a href="/docs/linux/man/2-fchflags/">fchflags</a>(2), <a href="/docs/linux/man/2-fchmod/">fchmod</a>(2), <a href="/docs/linux/man/2-fchmodat/">fchmodat</a>(2), <a href="/docs/linux/man/2-fchown/">fchown</a>(2), <a href="/docs/linux/man/2-fchownat/">fchownat</a>(2), <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2), <a href="/docs/linux/man/2-fexecve/">fexecve</a>(2), <a href="/docs/linux/man/2-fhopen/">fhopen</a>(2), <a href="/docs/linux/man/2-flock/">flock</a>(2), <a href="/docs/linux/man/2-fpathconf/">fpathconf</a>(2), <a href="/docs/linux/man/2-fstat/">fstat</a>(2), <a href="/docs/linux/man/2-fstatat/">fstatat</a>(2), <a href="/docs/linux/man/2-fstatfs/">fstatfs</a>(2), <a href="/docs/linux/man/2-fsync/">fsync</a>(2), <a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2), <a href="/docs/linux/man/2-futimes/">futimes</a>(2), <a href="/docs/linux/man/2-getpeername/">getpeername</a>(2), <a href="/docs/linux/man/2-getsockname/">getsockname</a>(2), <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-kevent/">kevent</a>(2), <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2), <a href="/docs/linux/man/2-linkat/">linkat</a>(2), <a href="/docs/linux/man/2-listen/">listen</a>(2), <a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/2-mq_open/">mq_open</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-openat/">openat</a>(2), <a href="/docs/linux/man/2-pdfork/">pdfork</a>(2), <a href="/docs/linux/man/2-pdgetpid/">pdgetpid</a>(2), <a href="/docs/linux/man/2-pdkill/">pdkill</a>(2), pdwait4(2), <a href="/docs/linux/man/2-pipe/">pipe</a>(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/2-pread/">pread</a>(2), <a href="/docs/linux/man/2-preadv/">preadv</a>(2), <a href="/docs/linux/man/2-pwrite/">pwrite</a>(2), <a href="/docs/linux/man/2-pwritev/">pwritev</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-readv/">readv</a>(2), <a href="/docs/linux/man/2-recv/">recv</a>(2), <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2), <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2), <a href="/docs/linux/man/2-renameat/">renameat</a>(2), <a href="/docs/linux/man/2-sctp_peeloff/">sctp_peeloff</a>(2), <a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/2-send/">send</a>(2), <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2), <a href="/docs/linux/man/2-sendto/">sendto</a>(2), <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2), <a href="/docs/linux/man/2-shm_open/">shm_open</a>(2), <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2), <a href="/docs/linux/man/2-symlinkat/">symlinkat</a>(2), <a href="/docs/linux/man/2-unlinkat/">unlinkat</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), <a href="/docs/linux/man/2-writev/">writev</a>(2), acl_delete_fd_np(3), <a href="/docs/linux/man/3-acl_get_fd/">acl_get_fd</a>(3), acl_get_fd_np(3), <a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a>(3), acl_set_fd_np(3), acl_valid_fd_np(3), mac_get_fd(3), mac_set_fd(3), <a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a>(3), <a href="/docs/linux/man/3-sem_post/">sem_post</a>(3), <a href="/docs/linux/man/3-sem_trywait/">sem_trywait</a>(3), <a href="/docs/linux/man/3-sem_wait/">sem_wait</a>(3), capsicum(4), snp(4)</p> <h2>HISTORY</h2>
<p>Support for capabilities and capabilities mode was developed as part of the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>This manual page was created by Pawel Jakub Dawidek &lt;<a href="mailto:pawel@dawidek.net">pawel@dawidek.net</a>&gt; under sponsorship from the FreeBSD Foundation based on the cap_new(2) manual page by Robert Watson &lt;<a href="mailto:rwatson@FreeBSD.org">rwatson@FreeBSD.org</a>&gt;.</p>
