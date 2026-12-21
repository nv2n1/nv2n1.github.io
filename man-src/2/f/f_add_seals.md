---
title: "F_ADD_SEALS(2)"
name: "f_add_seals"
section: "2"
letter: "f"
url: "/docs/linux/man/2-f_add_seals/"
description: "F_GET_SEALS, F_ADD_SEALS – get/add file seals"
---

<p>F_GET_SEALS, F_ADD_SEALS – get/add file seals</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
int fcntl(int fd, F_ADD_SEALS, int arg);
int fcntl(int fd, F_GET_SEALS);</code></pre><h2>DESCRIPTION</h2>
<p>File seals limit the set of allowed operations on a given file. For each seal that is set on a file, a specific set of operations will fail with <b>EPERM</b> on this file from now on. The file is said to be sealed. The default set of seals depends on the type of the underlying file and filesystem. For an overview of file sealing, a discussion of its purpose, and some code examples, see <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2).</p>
<p>Currently, file seals can be applied only to a file descriptor returned by <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2) (if the <b>MFD_ALLOW_SEALING</b> was employed). On other filesystems, all <b>fcntl</b>() operations that operate on seals will return <b>EINVAL</b>.</p>
<p>Seals are a property of an inode. Thus, all open file descriptors referring to the same inode share the same set of seals. Furthermore, seals can never be removed, only added.</p>
<dl> 
<dt><b>F_ADD_SEALS</b></dt> 
<dd>Add the seals given in the bit-mask argument <i>arg</i> to the set of seals of the inode referred to by the file descriptor <i>fd</i>. Seals cannot be removed again. Once this call succeeds, the seals are enforced by the kernel immediately. If the current set of seals includes <b>F_SEAL_SEAL</b> (see below), then this call will be rejected with <b>EPERM</b>. Adding a seal that is already set is a no-op, in case <b>F_SEAL_SEAL</b> is not set already. In order to place a seal, the file descriptor <i>fd</i> must be writable.</dd> 
<dt><b>F_GET_SEALS</b></dt> 
<dd>Return (as the function result) the current set of seals of the inode referred to by <i>fd</i>. If no seals are set, 0 is returned. If the file does not support sealing, -1 is returned and <i>errno</i> is set to <b>EINVAL</b>.</dd>
</dl>
<p>The following seals are available:</p>
<dl> 
<dt><b>F_SEAL_SEAL</b></dt> 
<dd>If this seal is set, any further call to <b>fcntl</b>() with <b>F_ADD_SEALS</b> fails with the error <b>EPERM</b>. Therefore, this seal prevents any modifications to the set of seals itself. If the initial set of seals of a file includes <b>F_SEAL_SEAL</b>, then this effectively causes the set of seals to be constant and locked.</dd> 
<dt><b>F_SEAL_SHRINK</b></dt> 
<dd>If this seal is set, the file in question cannot be reduced in size. This affects <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with the <b>O_TRUNC</b> flag as well as <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2) and <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2). Those calls fail with <b>EPERM</b> if you try to shrink the file in question. Increasing the file size is still possible.</dd> 
<dt><b>F_SEAL_GROW</b></dt> 
<dd>If this seal is set, the size of the file in question cannot be increased. This affects <b><a href="/docs/linux/man/2-write/">write</a></b>(2) beyond the end of the file, <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2), and <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2). These calls fail with <b>EPERM</b> if you use them to increase the file size. If you keep the size or shrink it, those calls still work as expected.</dd> 
<dt><b>F_SEAL_WRITE</b></dt> 
<dd>If this seal is set, you cannot modify the contents of the file. Note that shrinking or growing the size of the file is still possible and allowed. Thus, this seal is normally used in combination with one of the other seals. This seal affects <b><a href="/docs/linux/man/2-write/">write</a></b>(2) and <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) (only in combination with the <b>FALLOC_FL_PUNCH_HOLE</b> flag). Those calls fail with <b>EPERM</b> if this seal is set. Furthermore, trying to create new shared, writable memory-mappings via <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) will also fail with <b>EPERM</b>.</dd>
<dd>Using the <b>F_ADD_SEALS</b> operation to set the <b>F_SEAL_WRITE</b> seal fails with <b>EBUSY</b> if any writable, shared mapping exists. Such mappings must be unmapped before you can add this seal. Furthermore, if there are any asynchronous I/O operations (<b><a href="/docs/linux/man/2-io_submit/">io_submit</a></b>(2)) pending on the file, all outstanding writes will be discarded.</dd></dl>
<dl> 
<dt><b>F_SEAL_FUTURE_WRITE</b> (since Linux 5.1)</dt> 
<dd>The effect of this seal is similar to <b>F_SEAL_WRITE</b>, but the contents of the file can still be modified via shared writable mappings that were created prior to the seal being set. Any attempt to create a new writable mapping on the file via <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) will fail with <b>EPERM</b>. Likewise, an attempt to write to the file via <b><a href="/docs/linux/man/2-write/">write</a></b>(2) will fail with <b>EPERM</b>.</dd>
<dd>Using this seal, one process can create a memory buffer that it can continue to modify while sharing that buffer on a &quot;read-only&quot; basis with other processes.</dd></dl>
<dl> 
<dt><b>F_SEAL_EXEC</b> (since Linux 6.3)</dt> 
<dd>If this seal is set, the execute mode bits of the file cannot be modified. Attempting to change the execute mode bits via <b><a href="/docs/linux/man/2-fchmod/">fchmod</a></b>(2) or similar will fail with <b>EPERM</b>. This results in a memfd that is either permanently executable or permanently not executable.</dd>
<dd>Adding this seal implicitly adds <b>F_SEAL_GROW</b>, <b>F_SEAL_SHRINK</b>, <b>F_SEAL_WRITE</b>, and <b>F_SEAL_FUTURE_WRITE</b>. This ensures that the executable code is not writeable. All the pre-requisites to add the implied seals must be met to successfully add <b>F_SEAL_EXEC</b>.</dd></dl> <h2>RETURN VALUE</h2>
<dl> 
<dt><b>F_GET_SEALS</b></dt> 
<dd>A bit mask identifying the seals that have been set for the inode referred to by <i>fd</i>.</dd> 
<dt><b>F_ADD_SEALS</b></dt> 
<dd>Zero.</dd>
</dl>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</p>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd><i>op</i> is <b>F_ADD_SEALS</b>, <i>arg</i> includes <b>F_SEAL_WRITE</b>, and there exists a writable, shared mapping on the file referred to by <i>fd</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> is <b>F_ADD_SEALS</b> and <i>arg</i> includes an unrecognized sealing bit.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The filesystem containing the inode referred to by <i>fd</i> does not support sealing.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>op</i> was <b>F_ADD_SEALS</b>, but <i>fd</i> was not open for writing or the current set of seals on the file already includes <b>F_SEAL_SEAL</b>.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.17.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)</p>
