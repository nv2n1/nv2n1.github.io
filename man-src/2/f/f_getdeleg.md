---
title: "F_GETDELEG(2)"
name: "f_getdeleg"
section: "2"
letter: "f"
url: "/docs/linux/man/2-f_getdeleg/"
description: "F_GETDELEG, F_SETDELEG – delegations"
---

<p>F_GETDELEG, F_SETDELEG – delegations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#include &lt;fcntl.h&gt;
int fcntl(int fd, F_SETDELEG, const struct delegation *deleg);
int fcntl(int fd, F_GETDELEG, struct delegation *deleg);
struct delegation {
	__u32  d_flags;
	__u16  d_type;
	__u16  __pad;
};</code></pre><h2>DESCRIPTION</h2>
<p><b>F_SETDELEG</b> and <b>F_GETDELEG</b> are used to establish a new delegation, and retrieve the current delegation, on the open file description referred to by the file descriptor <i>fd</i>.</p>
<p>A file delegation is a mechanism whereby the process holding the delegation (the &quot;delegation holder&quot;) is notified (via delivery of a signal) when a process (the &quot;delegation breaker&quot;) tries to <b><a href="/docs/linux/man/2-open/">open</a></b>(2) or <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2) the file referred to by that file descriptor, or tries to <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2) or <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) the dentry that was originally opened for the file.</p>
<p>Delegations can also be set on directory file descriptors. The holder of a directory delegation will be notified if there is a create, delete, or rename of a dirent within the directory.</p>
<dl> 
<dt><b>F_SETDELEG</b></dt> 
<dd>Set or remove a file or directory delegation according to the value specified in <i>deleg-&gt;d_type</i>:</dd>
</dl> <dl> 
<dt><b>F_RDLCK</b></dt> 
<dd>Establish a read delegation. This will cause the calling process to be notified when the file is opened for writing, or is truncated, unlinked or renamed. A read delegation can be placed only on a file descriptor that is opened read-only.</dd>
<dd>If <i>fd</i> refers to a directory, then the calling process will be notified if there are changes to filenames within the directory, or when the directory itself is renamed.</dd></dl>
<dl> 
<dt><b>F_WRLCK</b></dt> 
<dd>Establish a write delegation. This will cause the caller to be notified when the file is opened for reading or writing, or is truncated, renamed or unlinked. A write delegation may be placed on a file only if there are no other open file descriptors for the file. The file must be opened for write in order to set a write delegation on it. Write delegations cannot be set on directory file descriptors.</dd> 
<dt><b>F_UNLCK</b></dt> 
<dd>Remove our delegation from the file.</dd>
</dl> <p>Like leases, delegations are associated with an open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)). This means that duplicate file descriptors (created by, for example, <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) or <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2)) refer to the same delegation, and this delegation may be modified or released using any of these descriptors. Furthermore, the delegation is released by either an explicit <b>F_UNLCK</b> operation on any of these duplicate file descriptors, or when all such file descriptors have been closed.</p>
<p>An unprivileged process may establish a delegation only on a file whose UID (owner) matches the filesystem UID of the process. A process with the <b>CAP_LEASE</b> capability may establish delegations on arbitrary files and directories.</p>
<dl> 
<dt><b>F_GETDELEG</b></dt> 
<dd>Indicates what type of delegation is associated with the file descriptor <i>fd</i> by setting <i>deleg-&gt;d_type</i> to either <b>F_RDLCK</b>, <b>F_WRLCK</b>, or <b>F_UNLCK</b>, indicating, respectively, a read delegation, a write delegation, or no delegation.</dd>
</dl>
<p>When a process (the &quot;delegation breaker&quot;) performs an activity that conflicts with a delegation established via <b>F_SETDELEG</b>, the system call is blocked by the kernel and the kernel notifies the delegation holder by sending it a signal (<b>SIGIO</b> by default). The delegation holder should respond to receipt of this signal by doing whatever cleanup is required in preparation for the file to be accessed by another process (e.g., flushing cached buffers) and then either remove or downgrade its delegation. A delegation is removed by performing an <b>F_SETDELEG</b> operation specifying <i>deleg-&gt;d_type</i> as <b>F_UNLCK</b>. If the delegation holder currently holds a write delegation on the file, and the delegation breaker is opening the file for reading, then it is sufficient for the delegation holder to downgrade the delegation to a read delegation. This is done by performing an <b>F_SETDELEG</b> operation specifying <i>deleg-&gt;d_type</i> as <b>F_RDLCK</b>.</p>
<p>If the delegation holder fails to downgrade or remove the delegation within the number of seconds specified in <i>/proc/sys/fs/lease-break-time</i>, then the kernel forcibly removes or downgrades the delegation holder's delegation.</p>
<p>Once a delegation break has been initiated, <b>F_GETDELEG</b> returns the target delegation type in the <i>deleg-&gt;d_type</i> (either <b>F_RDLCK</b> or <b>F_UNLCK</b>, depending on what would be compatible with the delegation breaker) until the delegation holder voluntarily downgrades or removes the delegation or the kernel forcibly does so after the delegation break timer expires.</p>
<p>Once the delegation has been voluntarily or forcibly removed or downgraded, and assuming the delegation breaker has not unblocked its system call, the kernel permits the delegation breaker's system call to proceed.</p>
<p>If the delegation breaker's blocked system call is interrupted by a signal handler, then the system call fails with the error <b>EINTR</b>, but the other steps still occur as described above. If the delegation breaker is killed by a signal while blocked in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) or <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2), then the other steps still occur as described above. If the delegation breaker specifies the <b>O_NONBLOCK</b> flag when calling <b><a href="/docs/linux/man/2-open/">open</a></b>(2), then the call immediately fails with the error <b>EWOULDBLOCK</b>, but the other steps still occur as described above.</p>
<p>The default signal used to notify the delegation holder is <b>SIGIO</b>, but this can be changed using <b><a href="/docs/linux/man/2-f_setsig/">F_SETSIG</a></b>(2const). If a <b><a href="/docs/linux/man/2-f_setsig/">F_SETSIG</a></b>(2const) operation is performed (even one specifying <b>SIGIO</b>), and the signal handler is established using <b>SA_SIGINFO</b>, then the handler will receive a <i>siginfo_t</i> structure as its second argument, and the <i>si_fd</i> field of this argument will hold the file descriptor of the file with the delegation that has been accessed by another process. (This is useful if the caller holds delegations against multiple files.)</p> <h2>NOTES</h2>
<p>Delegations were designed to implement NFSv4 (RFC 8881) delegations for the Linux NFS server.</p> <h2>RETURN VALUE</h2>
<p>On success zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error. A successful <b>F_GETDELEG</b> call will also update the <i>deleg-&gt;d_type</i> field.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2). These operations can also return the following errors:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The file was held open in a way that conflicts with the requested delegation.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The caller tried to set a <b>F_WRLCK</b> delegation and <i>fd</i> represents a directory.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> doesn't represent a file or directory.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The underlying filesystem doesn't support delegations.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux, IETF RFC 8881.</p> <h2>HISTORY</h2>
<p>Linux 6.19.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)<b>,</b> <b><a href="/docs/linux/man/2-f_setlease/">F_SETLEASE</a></b>(2const)</p>
