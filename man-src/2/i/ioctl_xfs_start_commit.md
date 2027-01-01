---
title: "ioctl_xfs_start_commit(2)"
name: "ioctl_xfs_start_commit"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_start_commit/"
description: "ioctl_xfs_commit_range – conditionally exchange the contents of parts of two files ioctl_xfs_start_commit – prepare to exchange the contents of two files"
---

<p>ioctl_xfs_commit_range – conditionally exchange the contents of parts of two files ioctl_xfs_start_commit - prepare to exchange the contents of two files</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/ioctl.h&gt;
#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int file2_fd, XFS_IOC_START_COMMIT, struct xfs_commit_range *arg);
int ioctl(int file2_fd, XFS_IOC_COMMIT_RANGE, struct xfs_commit_range *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Given a range of bytes in a first file <b>file1_fd</b> and a second range of bytes in a second file <b>file2_fd</b>, this <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) exchanges the contents of the two ranges if <b>file2_fd</b> passes certain freshness criteria.</p>
<p>Before exchanging the contents, the program must call the <b>XFS_IOC_START_COMMIT</b> ioctl to sample freshness data for <b>file2_fd</b>. If the sampled metadata does not match the file metadata at commit time, <b>XFS_IOC_COMMIT_RANGE</b> will return <b>EBUSY</b>.</p>
<p>Exchanges are atomic with regards to concurrent file operations. Implementations must guarantee that readers see either the old contents or the new contents in their entirety, even if the system fails.</p>
<p>The system call parameters are conveyed in structures of the following form:</p>

<pre>struct xfs_commit_range {
    __s32    file1_fd;
    __u32    pad;
    __u64    file1_offset;
    __u64    file2_offset;
    __u64    length;
    __u64    flags;
    __u64    file2_freshness[5];
};
</pre><p>The field <i>pad</i> must be zero.</p>
<p>The fields <i>file1_fd</i>, <i>file1_offset</i>, and <i>length</i> define the first range of bytes to be exchanged.</p>
<p>The fields <i>file2_fd</i>, <i>file2_offset</i>, and <i>length</i> define the second range of bytes to be exchanged.</p>
<p>The field <i>file2_freshness</i> is an opaque field whose contents are determined by the kernel. These file attributes are used to confirm that <b>file2_fd</b> has not changed by another thread since the current thread began staging its own update.</p>
<p>Both files must be from the same filesystem mount. If the two file descriptors represent the same file, the byte ranges must not overlap. Most disk-based filesystems require that the starts of both ranges must be aligned to the file block size. If this is the case, the ends of the ranges must also be so aligned unless the <b>XFS_EXCHANGE_RANGE_TO_EOF</b> flag is set.</p>

<p>The field <i>flags</i> control the behavior of the exchange operation.</p> <dl> 
<dt><b>XFS_EXCHANGE_RANGE_TO_EOF</b></dt> 
<dd>Ignore the <i>length</i> parameter. All bytes in <i>file1_fd</i> from <i>file1_offset</i> to EOF are moved to <i>file2_fd</i>, and file2's size is set to (<i>file2_offset</i>+(<i>file1_length</i>-<i>file1_offset</i>)). Meanwhile, all bytes in file2 from <i>file2_offset</i> to EOF are moved to file1 and file1's size is set to (<i>file1_offset</i>+(<i>file2_length</i>-<i>file2_offset</i>)).</dd> 
<dt><b>XFS_EXCHANGE_RANGE_DSYNC</b></dt> 
<dd>Ensure that all modified in-core data in both file ranges and all metadata updates pertaining to the exchange operation are flushed to persistent storage before the call returns. Opening either file descriptor with <b>O_SYNC</b> or <b>O_DSYNC</b> will have the same effect.</dd> 
<dt><b>XFS_EXCHANGE_RANGE_FILE1_WRITTEN</b></dt> 
<dd>Only exchange sub-ranges of <i>file1_fd</i> that are known to contain data written by application software. Each sub-range may be expanded (both upwards and downwards) to align with the file allocation unit. For files on the data device, this is one filesystem block. For files on the realtime device, this is the realtime extent size. This facility can be used to implement fast atomic scatter-gather writes of any complexity for software-defined storage targets if all writes are aligned to the file allocation unit.</dd> 
<dt><b>XFS_EXCHANGE_RANGE_DRY_RUN</b></dt> 
<dd>Check the parameters and the feasibility of the operation, but do not change anything.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>file1_fd</i> is not open for reading and writing or is open for append-only writes; or <i>file2_fd</i> is not open for reading and writing or is open for append-only writes.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>The file2 inode number and timestamps supplied do not match <i>file2_fd</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The parameters are not correct for these files. This error can also appear if either file descriptor represents a device, FIFO, or socket. Disk filesystems generally require the offset and length arguments to be aligned to the fundamental block sizes of both files.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred.</dd> 
<dt><b>EISDIR</b></dt> 
<dd>One of the files is a directory.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel was unable to allocate sufficient memory to perform the operation.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>There is not enough free space in the filesystem exchange the contents safely.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The filesystem does not support exchanging bytes between the two files.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>file1_fd</i> or <i>file2_fd</i> are immutable.</dd> 
<dt><b>ETXTBSY</b></dt> 
<dd>One of the files is a swap file.</dd> 
<dt><b>EUCLEAN</b></dt> 
<dd>The filesystem is corrupt.</dd> 
<dt><b>EXDEV</b></dt> 
<dd><i>file1_fd</i> and <i>file2_fd</i> are not on the same mounted filesystem.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is XFS-specific.</p> <h2>USE CASES</h2>
<p>Several use cases are imagined for this system call. Coordination between multiple threads is performed by the kernel.</p>
<p>The first is a filesystem defragmenter, which copies the contents of a file into another file and wishes to exchange the space mappings of the two files, provided that the original file has not changed.</p>
<p>An example program might look like this:</p>

<pre>int fd = open(&quot;/some/file&quot;, O_RDWR);
int temp_fd = open(&quot;/some&quot;, O_TMPFILE | O_RDWR);
struct stat sb;
struct xfs_commit_range args = {
    .flags = XFS_EXCHANGE_RANGE_TO_EOF,
};
/* gather file2's freshness information */
ioctl(fd, XFS_IOC_START_COMMIT, &amp;args);
fstat(fd, &amp;sb);
/* make a fresh copy of the file with terrible alignment to avoid reflink */
clone_file_range(fd, NULL, temp_fd, NULL, 1, 0);
clone_file_range(fd, NULL, temp_fd, NULL, sb.st_size - 1, 0);
/* commit the entire update */
args.file1_fd = temp_fd;
ret = ioctl(fd, XFS_IOC_COMMIT_RANGE, &amp;args);
if (ret &amp;&amp; errno == EBUSY)
    printf(&quot;file changed while defrag was underway\n&quot;);
</pre><p>The second is a data storage program that wants to commit non-contiguous updates to a file atomically. This program cannot coordinate updates to the file and therefore relies on the kernel to reject the COMMIT_RANGE command if the file has been updated by someone else. This can be done by creating a temporary file, calling <b><a href="/docs/linux/man/2-ficlone/">FICLONE</a></b>(2) to share the contents, and staging the updates into the temporary file. The <b>FULL_FILES</b> flag is recommended for this purpose. The temporary file can be deleted or punched out afterwards.</p>
<p>An example program might look like this:</p>

<pre>int fd = open(&quot;/some/file&quot;, O_RDWR);
int temp_fd = open(&quot;/some&quot;, O_TMPFILE | O_RDWR);
struct xfs_commit_range args = {
    .flags = XFS_EXCHANGE_RANGE_TO_EOF,
};
/* gather file2's freshness information */
ioctl(fd, XFS_IOC_START_COMMIT, &amp;args);
ioctl(temp_fd, FICLONE, fd);
/* append 1MB of records */
lseek(temp_fd, 0, SEEK_END);
write(temp_fd, data1, 1000000);
/* update record index */
pwrite(temp_fd, data1, 600, 98765);
pwrite(temp_fd, data2, 320, 54321);
pwrite(temp_fd, data2, 15, 0);
/* commit the entire update */
args.file1_fd = temp_fd;
ret = ioctl(fd, XFS_IOC_COMMIT_RANGE, &amp;args);
if (ret &amp;&amp; errno == EBUSY)
    printf(&quot;file changed before commit; will roll back\n&quot;);
</pre><h2>NOTES</h2>
<p>Some filesystems may limit the amount of data or the number of extents that can be exchanged in a single call.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
