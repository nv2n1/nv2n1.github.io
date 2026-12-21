---

title: "fallocate(2)"
name: "fallocate"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fallocate/"
description: "fallocate – manipulate file space"
---

<p>fallocate – manipulate file space</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;fcntl.h&gt;
int fallocate(int fd, int mode, off_t offset, off_t size);</code></pre><h2>DESCRIPTION</h2>
<p>This is a nonportable, Linux-specific system call. For the portable, POSIX.1-specified method of ensuring that space is allocated for a file, see <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3).</p>
<p><b>fallocate</b>() allows the caller to directly manipulate the allocated disk space for the file referred to by <i>fd</i> for the byte range starting at <i>offset</i> and continuing for <i>size</i> bytes.</p>
<p>The <i>mode</i> argument determines the operation to be performed on the given range. Details of the supported operations are given in the subsections below.</p> <h3>Allocating disk space</h3>
<p>The default operation (i.e., <i>mode</i> is zero) of <b>fallocate</b>() allocates the disk space within the range specified by <i>offset</i> and <i>size</i>. The file size (as reported by <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)) will be changed if <i>offset</i>+<i>size</i> is greater than the file size. Any subregion within the range specified by <i>offset</i> and <i>size</i> that did not contain data before the call will be initialized to zero. This default behavior closely resembles the behavior of the <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3) library function, and is intended as a method of optimally implementing that function.</p>
<p>After a successful call, subsequent writes into the range specified by <i>offset</i> and <i>size</i> are guaranteed not to fail because of lack of disk space.</p>
<p>If the <b>FALLOC_FL_KEEP_SIZE</b> flag is specified in <i>mode</i>, the behavior of the call is similar, but the file size will not be changed even if <i>offset</i>+<i>size</i> is greater than the file size. Preallocating zeroed blocks beyond the end of the file in this manner is useful for optimizing append workloads.</p>
<p>If the <b>FALLOC_FL_UNSHARE_RANGE</b> flag is specified in <i>mode</i>, shared file data extents will be made private to the file to guarantee that a subsequent write will not fail due to lack of space. Typically, this will be done by performing a copy-on-write operation on all shared data in the file. This flag may not be supported by all filesystems.</p>
<p>Because allocation is done in block size chunks, <b>fallocate</b>() may allocate a larger range of disk space than was specified.</p> <h3>Deallocating file space</h3>
<p>Specifying the <b>FALLOC_FL_PUNCH_HOLE</b> flag (available since Linux 2.6.38) in <i>mode</i> deallocates space (i.e., creates a hole) in the byte range starting at <i>offset</i> and continuing for <i>size</i> bytes. Within the specified range, partial filesystem blocks are zeroed, and whole filesystem blocks are removed from the file. After a successful call, subsequent reads from this range will return zeros.</p>
<p>The <b>FALLOC_FL_PUNCH_HOLE</b> flag must be ORed with <b>FALLOC_FL_KEEP_SIZE</b> in <i>mode</i>; in other words, even when punching off the end of the file, the file size (as reported by <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)) does not change.</p>
<p>Not all filesystems support <b>FALLOC_FL_PUNCH_HOLE</b>; if a filesystem doesn't support the operation, an error is returned. The operation is supported on at least the following filesystems:</p>
<dl> 
<dt>•</dt> 
<dd>XFS (since Linux 2.6.38)</dd> 
<dt>•</dt> 
<dd>ext4 (since Linux 3.0)</dd> 
<dt>•</dt> 
<dd>Btrfs (since Linux 3.7)</dd> 
<dt>•</dt> 
<dd><b>tmpfs</b>(5) (since Linux 3.5)</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/5-gfs2/">gfs2</a></b>(5) (since Linux 4.16)</dd>
</dl> <h3>Collapsing file space</h3>
<p>Specifying the <b>FALLOC_FL_COLLAPSE_RANGE</b> flag (available since Linux 3.15) in <i>mode</i> removes a byte range from a file, without leaving a hole. The byte range to be collapsed starts at <i>offset</i> and continues for <i>size</i> bytes. At the completion of the operation, the contents of the file starting at the location <i>offset+size</i> will be appended at the location <i>offset</i>, and the file will be <i>size</i> bytes smaller.</p>
<p>A filesystem may place limitations on the granularity of the operation, in order to ensure efficient implementation. Typically, <i>offset</i> and <i>size</i> must be a multiple of the filesystem logical block size, which varies according to the filesystem type and configuration. If a filesystem has such a requirement, <b>fallocate</b>() fails with the error <b>EINVAL</b> if this requirement is violated.</p>
<p>If the region specified by <i>offset</i> plus <i>size</i> reaches or passes the end of file, an error is returned; instead, use <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2) to truncate a file.</p>
<p>No other flags may be specified in <i>mode</i> in conjunction with <b>FALLOC_FL_COLLAPSE_RANGE</b>.</p>
<p>As at Linux 3.15, <b>FALLOC_FL_COLLAPSE_RANGE</b> is supported by ext4 (only for extent-based files) and XFS.</p> <h3>Zeroing file space</h3>
<p>Specifying the <b>FALLOC_FL_ZERO_RANGE</b> flag (available since Linux 3.15) in <i>mode</i> zeros space in the byte range starting at <i>offset</i> and continuing for <i>size</i> bytes. Within the specified range, blocks are preallocated for the regions that span the holes in the file. After a successful call, subsequent reads from this range will return zeros.</p>
<p>Zeroing is done within the filesystem preferably by converting the range into unwritten extents. This approach means that the specified range will not be physically zeroed out on the device (except for partial blocks at the either end of the range), and I/O is (otherwise) required only to update metadata.</p>
<p>If the <b>FALLOC_FL_KEEP_SIZE</b> flag is additionally specified in <i>mode</i>, the behavior of the call is similar, but the file size will not be changed even if <i>offset</i>+<i>size</i> is greater than the file size. This behavior is the same as when preallocating space with <b>FALLOC_FL_KEEP_SIZE</b> specified.</p>
<p>Not all filesystems support <b>FALLOC_FL_ZERO_RANGE</b>; if a filesystem doesn't support the operation, an error is returned. The operation is supported on at least the following filesystems:</p>
<dl> 
<dt>•</dt> 
<dd>XFS (since Linux 3.15)</dd> 
<dt>•</dt> 
<dd>ext4, for extent-based files (since Linux 3.15)</dd> 
<dt>•</dt> 
<dd>SMB3 (since Linux 3.17)</dd> 
<dt>•</dt> 
<dd>Btrfs (since Linux 4.16)</dd>
</dl> <h3>Increasing file space</h3>
<p>Specifying the <b>FALLOC_FL_INSERT_RANGE</b> flag (available since Linux 4.1) in <i>mode</i> increases the file space by inserting a hole within the file size without overwriting any existing data. The hole will start at <i>offset</i> and continue for <i>size</i> bytes. When inserting the hole inside file, the contents of the file starting at <i>offset</i> will be shifted upward (i.e., to a higher file offset) by <i>size</i> bytes. Inserting a hole inside a file increases the file size by <i>size</i> bytes.</p>
<p>This mode has the same limitations as <b>FALLOC_FL_COLLAPSE_RANGE</b> regarding the granularity of the operation. If the granularity requirements are not met, <b>fallocate</b>() fails with the error <b>EINVAL</b>. If the <i>offset</i> is equal to or greater than the end of file, an error is returned. For such operations (i.e., inserting a hole at the end of file), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2) should be used.</p>
<p>No other flags may be specified in <i>mode</i> in conjunction with <b>FALLOC_FL_INSERT_RANGE</b>.</p>
<p><b>FALLOC_FL_INSERT_RANGE</b> requires filesystem support. Filesystems that support this operation include XFS (since Linux 4.1) and ext4 (since Linux 4.2).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>fallocate</b>() returns zero. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor, or is not opened for writing.</dd> 
<dt><b>EFBIG</b></dt> 
<dd><i>offset</i>+<i>size</i> exceeds the maximum file size.</dd> 
<dt><b>EFBIG</b></dt> 
<dd><i>mode</i> is <b>FALLOC_FL_INSERT_RANGE</b>, and the current file size+<i>len</i> exceeds the maximum file size.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal was caught during execution; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>offset</i> was less than 0, or <i>size</i> was less than or equal to 0.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is <b>FALLOC_FL_COLLAPSE_RANGE</b> and the range specified by <i>offset</i> plus <i>size</i> reaches or passes the end of the file.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is <b>FALLOC_FL_INSERT_RANGE</b> and the range specified by <i>offset</i> reaches or passes the end of the file.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is <b>FALLOC_FL_COLLAPSE_RANGE</b> or <b>FALLOC_FL_INSERT_RANGE</b>, but either <i>offset</i> or <i>size</i> is not a multiple of the filesystem block size.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> contains one of <b>FALLOC_FL_COLLAPSE_RANGE</b> or <b>FALLOC_FL_INSERT_RANGE</b> and also other flags; no other flags are permitted with <b>FALLOC_FL_COLLAPSE_RANGE</b> or <b>FALLOC_FL_INSERT_RANGE</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is <b>FALLOC_FL_COLLAPSE_RANGE</b>, <b>FALLOC_FL_ZERO_RANGE</b>, or <b>FALLOC_FL_INSERT_RANGE</b>, but the file referred to by <i>fd</i> is not a regular file.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from or writing to a filesystem.</dd> 
<dt><b>ENODEV</b></dt> 
<dd><i>fd</i> does not refer to a regular file or a directory. (If <i>fd</i> is a pipe or FIFO, a different error results.)</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>There is not enough space left on the device containing the file referred to by <i>fd</i>.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>This kernel does not implement <b>fallocate</b>().</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The filesystem containing the file referred to by <i>fd</i> does not support this operation; or the <i>mode</i> is not supported by the filesystem containing the file referred to by <i>fd</i>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The file referred to by <i>fd</i> is marked immutable (see <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1)).</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>mode</i> specifies <b>FALLOC_FL_PUNCH_HOLE</b>, <b>FALLOC_FL_COLLAPSE_RANGE</b>, or <b>FALLOC_FL_INSERT_RANGE</b> and the file referred to by <i>fd</i> is marked append-only (see <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1)).</dd> 
<dt><b>EPERM</b></dt> 
<dd>The operation was prevented by a file seal; see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</dd> 
<dt><b>ESPIPE</b></dt> 
<dd><i>fd</i> refers to a pipe or FIFO.</dd> 
<dt><b>ETXTBSY</b></dt> 
<dd><i>mode</i> specifies <b>FALLOC_FL_COLLAPSE_RANGE</b> or <b>FALLOC_FL_INSERT_RANGE</b>, but the file referred to by <i>fd</i> is currently being executed.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>fallocate</b>()</dt> 
<dd>Linux 2.6.23, glibc 2.10.</dd> 
<dt><b>FALLOC_FL_*</b></dt> 
<dd>glibc 2.18.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fallocate/">fallocate</a></b>(1), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2), <b>posix_fadvise</b>(3), <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3)</p>
