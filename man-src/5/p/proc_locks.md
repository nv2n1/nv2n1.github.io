---
title: "proc_locks(5)"
name: "proc_locks"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_locks/"
description: "/proc/locks – current file locks and leases"
---

<p>/proc/locks – current file locks and leases</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/locks</i></dt> 
<dd>This file shows current file locks (<b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) and <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)) and leases (<b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)).</dd>
<dd>An example of the content shown in this file is the following:</dd> 
 
<dd><pre>1: POSIX  ADVISORY  READ  5433 08:01:7864448 128 128
2: FLOCK  ADVISORY  WRITE 2001 08:01:7864554 0 EOF
3: FLOCK  ADVISORY  WRITE 1568 00:2f:32388 0 EOF
4: POSIX  ADVISORY  WRITE 699 00:16:28457 0 EOF
5: POSIX  ADVISORY  WRITE 764 00:16:21448 0 0
6: POSIX  ADVISORY  READ  3548 08:01:7867240 1 1
7: POSIX  ADVISORY  READ  3548 08:01:7865567 1826 2335
8: OFDLCK ADVISORY  WRITE -1 08:01:8713209 128 191
    </pre> </dd> 
 
<dd>The fields shown in each line are as follows:</dd></dl> <dl> 
<dt>[1]</dt> 
<dd>The ordinal position of the lock in the list.</dd> 
<dt>[2]</dt> 
<dd>The lock type. Values that may appear here include:</dd>
</dl> <dl> 
<dt><b>FLOCK</b></dt> 
<dd>This is a BSD file lock created using <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2).</dd> 
<dt><b>OFDLCK</b></dt> 
<dd>This is an open file description (OFD) lock created using <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</dd> 
<dt><b>POSIX</b></dt> 
<dd>This is a POSIX byte-range lock created using <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</dd>
</dl> <dl> 
<dt>[3]</dt> 
<dd>Among the strings that can appear here are the following:</dd>
</dl> <dl> 
<dt><b>ADVISORY</b></dt> 
<dd>This is an advisory lock.</dd> 
<dt><b>MANDATORY</b></dt> 
<dd>This is a mandatory lock.</dd>
</dl> <dl> 
<dt>[4]</dt> 
<dd>The type of lock. Values that can appear here are:</dd>
</dl> <dl> 
<dt><b>READ</b></dt> 
<dd>This is a POSIX or OFD read lock, or a BSD shared lock.</dd> 
<dt><b>WRITE</b></dt> 
<dd>This is a POSIX or OFD write lock, or a BSD exclusive lock.</dd>
</dl> <dl> 
<dt>[5]</dt> 
<dd>The PID of the process that owns the lock.</dd> 
 
<dd>Because OFD locks are not owned by a single process (since multiple processes may have file descriptors that refer to the same open file description), the value -1 is displayed in this field for OFD locks. (Before Linux 4.14, a bug meant that the PID of the process that initially acquired the lock was displayed instead of the value -1.)</dd> 
<dt>[6]</dt> 
<dd>Three colon-separated subfields that identify the major and minor device ID of the device containing the filesystem where the locked file resides, followed by the inode number of the locked file.</dd> 
<dt>[7]</dt> 
<dd>The byte offset of the first byte of the lock. For BSD locks, this value is always 0.</dd> 
<dt>[8]</dt> 
<dd>The byte offset of the last byte of the lock. <b>EOF</b> in this field means that the lock extends to the end of the file. For BSD locks, the value shown is always <i>EOF</i>.</dd>
<dd>Since Linux 4.9, the list of locks shown in <i>/proc/locks</i> is filtered to show just the locks for the processes in the PID namespace (see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7)) for which the <i>/proc</i> filesystem was mounted. (In the initial PID namespace, there is no filtering of the records shown in this file.)</dd> 
 
<dd>The <b><a href="/docs/linux/man/8-lslocks/">lslocks</a></b>(8) command provides a bit more information about each lock.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
