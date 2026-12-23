---
title: "proc_pid_mounts(5)"
name: "proc_pid_mounts"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_mounts/"
description: "/proc/pid/mounts – mounted filesystems"
---

<p>/proc/pid/mounts – mounted filesystems</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/mounts</i> (since Linux 2.4.19)</dt> 
<dd>This file lists all the filesystems currently mounted in the process's mount namespace (see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)). The format of this file is documented in <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5).</dd>
<dd>Since Linux 2.6.15, this file is pollable: after opening the file for reading, a change in this file (i.e., a filesystem mount or unmount) causes <b><a href="/docs/linux/man/2-select/">select</a></b>(2) to mark the file descriptor as having an exceptional condition, and <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) and <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2) mark the file as having a priority event (<b>POLLPRI</b>). (Before Linux 2.6.30, a change in this file was indicated by the file descriptor being marked as readable for <b><a href="/docs/linux/man/2-select/">select</a></b>(2), and being marked as having an error condition for <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) and <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2).)</dd></dl>
<dl> 
<dt><i>/proc/mounts</i></dt> 
<dd>Before Linux 2.4.19, this file was a list of all the filesystems currently mounted on the system. With the introduction of per-process mount namespaces in Linux 2.4.19 (see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)), this file became a link to <i>/proc/self/mounts</i>, which lists the mounts of the process's own mount namespace. The format of this file is documented in <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
