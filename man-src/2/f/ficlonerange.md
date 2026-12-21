---
title: "FICLONERANGE(2)"
name: "ficlonerange"
section: "2"
letter: "f"
url: "/docs/linux/man/2-ficlonerange/"
description: "FICLONE, FICLONERANGE – share some the data of one file with another file"
---

<p>FICLONE, FICLONERANGE – share some the data of one file with another file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/fs.h&gt;  /* Definition of FICLONE* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int dest_fd, FICLONERANGE, struct file_clone_range *arg);
int ioctl(int dest_fd, FICLONE, int src_fd);</code></pre><h2>DESCRIPTION</h2>
<p>If a filesystem supports files sharing physical storage between multiple files (&quot;reflink&quot;), this <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation can be used to make some of the data in the <i>src_fd</i> file appear in the <i>dest_fd</i> file by sharing the underlying storage, which is faster than making a separate physical copy of the data. Both files must reside within the same filesystem. If a file write should occur to a shared region, the filesystem must ensure that the changes remain private to the file being written. This behavior is commonly referred to as &quot;copy on write&quot;.</p>
<p>This ioctl reflinks up to <i>src_length</i> bytes from file descriptor <i>src_fd</i> at offset <i>src_offset</i> into the file <i>dest_fd</i> at offset <i>dest_offset</i>, provided that both are files. If <i>src_length</i> is zero, the ioctl reflinks to the end of the source file. This information is conveyed in a structure of the following form:</p>

<pre>struct file_clone_range {
    __s64 src_fd;
    __u64 src_offset;
    __u64 src_length;
    __u64 dest_offset;
};
</pre><p>Clones are atomic with regards to concurrent writes, so no locks need to be taken to obtain a consistent cloned copy.</p>
<p>The <b>FICLONE</b> ioctl clones entire files.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>src_fd</i> is not open for reading; <i>dest_fd</i> is not open for writing or is open for append-only writes; or the filesystem which <i>src_fd</i> resides on does not support reflink.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The filesystem does not support reflinking the ranges of the given files. This error can also appear if either file descriptor represents a device, FIFO, or socket. Disk filesystems generally require the offset and length arguments to be aligned to the fundamental block size. XFS and Btrfs do not support overlapping reflink ranges in the same file.</dd> 
<dt><b>EISDIR</b></dt> 
<dd>One of the files is a directory and the filesystem does not support shared regions in directories.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>This can appear if the filesystem does not support reflinking either file descriptor, or if either file descriptor refers to special inodes.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>dest_fd</i> is immutable.</dd> 
<dt><b>ETXTBSY</b></dt> 
<dd>One of the files is a swap file. Swap files cannot share storage.</dd> 
<dt><b>EXDEV</b></dt> 
<dd><i>dest_fd</i> and <i>src_fd</i> are not on the same mounted filesystem.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.5.</p>
<p>They were previously known as <b>BTRFS_IOC_CLONE</b> and <b>BTRFS_IOC_CLONE_RANGE</b>, and were private to Btrfs.</p> <h2>CAVEATS</h2>
<p>Because a copy-on-write operation requires the allocation of new storage, the <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) operation may unshare shared blocks to guarantee that subsequent writes will not fail because of lack of disk space.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
