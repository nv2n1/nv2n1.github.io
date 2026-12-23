---
title: "proc_pid_io(5)"
name: "proc_pid_io"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_io/"
description: "/proc/pid/io – I/O statistics"
---

<p>/proc/pid/io – I/O statistics</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/io</i> (since Linux 2.6.20)</dt> 
<dd>This file contains I/O statistics for the process and its waited-for children, for example:</dd>
<dd><pre>#<b> cat /proc/3828/io</b>
rchar: 323934931
wchar: 323929600
syscr: 632687
syscw: 632675
read_bytes: 0
write_bytes: 323932160
cancelled_write_bytes: 0
    </pre> </dd> 
 
<dd>The fields are as follows:</dd></dl> <dl> 
<dt><i>rchar</i>: characters read</dt> 
<dd>The number of bytes returned by successful <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and similar system calls.</dd> 
<dt><i>wchar</i>: characters written</dt> 
<dd>The number of bytes returned by successful <b><a href="/docs/linux/man/2-write/">write</a></b>(2) and similar system calls.</dd> 
<dt><i>syscr</i>: read syscalls</dt> 
<dd>The number of &quot;file read&quot; system calls—those from the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) family, <b><a href="/docs/linux/man/2-sendfile/">sendfile</a></b>(2), <b><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a></b>(2), and <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) <b>BTRFS_IOC_ENCODED_READ</b>[<b>_32</b>] (including when invoked by the kernel as part of other syscalls).</dd> 
<dt><i>syscw</i>: write syscalls</dt> 
<dd>The number of &quot;file write&quot; system calls—those from the <b><a href="/docs/linux/man/2-write/">write</a></b>(2) family, <b><a href="/docs/linux/man/2-sendfile/">sendfile</a></b>(2), <b><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a></b>(2), and <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) <b>BTRFS_IOC_ENCODED_WRITE</b>[<b>_32</b>] (including when invoked by the kernel as part of other syscalls).</dd> 
<dt><i>read_bytes</i>: bytes read</dt> 
<dd>The number of bytes really fetched from the storage layer. This is accurate for block-backed filesystems.</dd> 
<dt><i>write_bytes</i>: bytes written</dt> 
<dd>The number of bytes really sent to the storage layer.</dd> 
<dt><i>cancelled_write_bytes</i>:</dt> 
<dd>The above statistics fail to account for truncation: if a process writes 1 MB to a regular file and then removes it, said 1 MB will not be written, but <i>will</i> have nevertheless been accounted as a 1 MB write. This field represents the number of bytes &quot;saved&quot; from I/O writeback. This can yield to having done negative I/O if caches dirtied by another process are truncated. <i>cancelled_write_bytes</i> applies to I/O already accounted-for in <i>write_bytes</i>.</dd>
<dd>Permission to access this file is governed by <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) access mode <b>PTRACE_MODE_READ_FSCREDS</b>.</dd></dl> <h2>CAVEATS</h2>
<p>These counters are not atomic: on systems where 64-bit integer operations may tear, a counter could be updated simultaneously with a read, yielding an incorrect intermediate value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
