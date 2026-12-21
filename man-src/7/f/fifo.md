---
title: "fifo(7)"
name: "fifo"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fifo/"
description: "fifo – first-in first-out special file, named pipe"
---

<p>fifo – first-in first-out special file, named pipe</p> <h2>DESCRIPTION</h2>
<p>A FIFO special file (a named pipe) is similar to a pipe, except that it is accessed as part of the filesystem. It can be opened by multiple processes for reading or writing. When processes are exchanging data via the FIFO, the kernel passes all data internally without writing it to the filesystem. Thus, the FIFO special file has no contents on the filesystem; the filesystem entry merely serves as a reference point so that processes can access the pipe using a name in the filesystem.</p>
<p>The kernel maintains exactly one pipe object for each FIFO special file that is opened by at least one process. The FIFO must be opened on both ends (reading and writing) before data can be passed. Normally, opening the FIFO blocks until the other end is opened also.</p>
<p>A process can open a FIFO in nonblocking mode. In this case, opening for read-only succeeds even if no one has opened on the write side yet and opening for write-only fails with <b>ENXIO</b> (no such device or address) unless the other end has already been opened.</p>
<p>Under Linux, opening a FIFO for read and write will succeed both in blocking and nonblocking mode. POSIX leaves this behavior undefined. This can be used to open a FIFO for writing while there are no readers available. A process that uses both ends of the connection in order to communicate with itself should be very careful to avoid deadlocks.</p> <h2>NOTES</h2>
<p>For details of the semantics of I/O on FIFOs, see <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7).</p>
<p>When a process tries to write to a FIFO that is not opened for read on the other side, the process is sent a <b>SIGPIPE</b> signal.</p>
<p>FIFO special files can be created by <b><a href="/docs/linux/man/3-mkfifo/">mkfifo</a></b>(3), and are indicated by <i>ls -l</i> with the file type 'p'.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkfifo/">mkfifo</a></b>(1), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-socketpair/">socketpair</a></b>(2), <b><a href="/docs/linux/man/3-mkfifo/">mkfifo</a></b>(3), <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7)</p>
