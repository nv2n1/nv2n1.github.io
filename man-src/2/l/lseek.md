---

title: "lseek(2)"
name: "lseek"
section: "2"
letter: "l"
url: "/docs/linux/man/2-lseek/"
description: "lseek – reposition read/write file offset"
---

<p>lseek – reposition read/write file offset</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
off_t lseek(int fd, off_t offset, int whence);</code></pre><h2>DESCRIPTION</h2>
<p><b>lseek</b>() repositions the file offset of the open file description associated with the file descriptor <i>fd</i> to the argument <i>offset</i> according to the directive <i>whence</i> as follows:</p>
<dl> 
<dt><b>SEEK_SET</b></dt> 
<dd>The file offset is set to <i>offset</i> bytes.</dd> 
<dt><b>SEEK_CUR</b></dt> 
<dd>The file offset is set to its current location plus <i>offset</i> bytes.</dd> 
<dt><b>SEEK_END</b></dt> 
<dd>The file offset is set to the size of the file plus <i>offset</i> bytes.</dd>
</dl>
<p><b>lseek</b>() allows the file offset to be set beyond the end of the file (but this does not change the size of the file). If data is later written at this point, subsequent reads of the data in the gap (a &quot;hole&quot;) return null bytes ('\0') until data is actually written into the gap.</p> <h3>Seeking file data and holes</h3>
<p>Since Linux 3.1, Linux supports the following additional values for <i>whence</i>:</p>
<dl> 
<dt><b>SEEK_DATA</b></dt> 
<dd>Adjust the file offset to the next location in the file greater than or equal to <i>offset</i> containing data. If <i>offset</i> points to data, then the file offset is set to <i>offset</i>.</dd> 
<dt><b>SEEK_HOLE</b></dt> 
<dd>Adjust the file offset to the next hole in the file greater than or equal to <i>offset</i>. If <i>offset</i> points into the middle of a hole, then the file offset is set to <i>offset</i>. If there is no hole past <i>offset</i>, then the file offset is adjusted to the end of the file (i.e., there is an implicit hole at the end of any file).</dd>
</dl>
<p>In both of the above cases, <b>lseek</b>() fails if <i>offset</i> points past the end of the file.</p>
<p>These operations allow applications to map holes in a sparsely allocated file. This can be useful for applications such as file backup tools, which can save space when creating backups and preserve holes, if they have a mechanism for discovering holes.</p>
<p>For the purposes of these operations, a hole is a sequence of zeros that (normally) has not been allocated in the underlying file storage. However, a filesystem is not obliged to report holes, so these operations are not a guaranteed mechanism for mapping the storage space actually allocated to a file. (Furthermore, a sequence of zeros that actually has been written to the underlying storage may not be reported as a hole.) In the simplest implementation, a filesystem can support the operations by making <b>SEEK_HOLE</b> always return the offset of the end of the file, and making <b>SEEK_DATA</b> always return <i>offset</i> (i.e., even if the location referred to by <i>offset</i> is a hole, it can be considered to consist of data that is a sequence of zeros).</p>
<p>The <b>_GNU_SOURCE</b> feature test macro must be defined in order to obtain the definitions of <b>SEEK_DATA</b> and <b>SEEK_HOLE</b> from <i>&lt;unistd.h&gt;</i>.</p>
<p>The <b>SEEK_HOLE</b> and <b>SEEK_DATA</b> operations are supported for the following filesystems:</p>
<dl> 
<dt>•</dt> 
<dd>Btrfs (since Linux 3.1)</dd> 
<dt>•</dt> 
<dd>OCFS (since Linux 3.2)</dd> 
<dt>•</dt> 
<dd>XFS (since Linux 3.5)</dd> 
<dt>•</dt> 
<dd>ext4 (since Linux 3.8)</dd> 
<dt>•</dt> 
<dd><b>tmpfs</b>(5) (since Linux 3.8)</dd> 
<dt>•</dt> 
<dd>NFS (since Linux 3.18)</dd> 
<dt>•</dt> 
<dd>FUSE (since Linux 4.5)</dd> 
<dt>•</dt> 
<dd>GFS2 (since Linux 4.15)</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>lseek</b>() returns the resulting offset location as measured in bytes from the beginning of the file. On error, the value <i>(off_t) -1</i> is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not an open file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>whence</i> is not valid. Or: the resulting file offset would be negative, or beyond the end of a seekable device.</dd> 
<dt><b>ENXIO</b></dt> 
<dd><i>whence</i> is <b>SEEK_DATA</b> or <b>SEEK_HOLE</b>, and <i>offset</i> is beyond the end of the file, or <i>whence</i> is <b>SEEK_DATA</b> and <i>offset</i> is within a hole at the end of the file.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The resulting file offset cannot be represented in an <i>off_t</i>.</dd> 
<dt><b>ESPIPE</b></dt> 
<dd><i>fd</i> is associated with a pipe, socket, or FIFO.</dd>
</dl> <h2>VERSIONS</h2>
<p>On Linux, using <b>lseek</b>() on a terminal device fails with the error <b>ESPIPE</b>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>4.3BSD, SVr4, POSIX.1-1988.</p>
<dl> 
<dt><b>SEEK_DATA</b></dt> 
 
<dt><b>SEEK_HOLE</b></dt> 
<dd>Solaris 10, FreeBSD 7.0, DragonFly BSD 2.3.1, POSIX.1-2024.</dd>
</dl> <h2>NOTES</h2>
<p>See <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for a discussion of the relationship between file descriptors, open file descriptions, and files.</p>
<p>If the <b>O_APPEND</b> file status flag is set on the open file description, then a <b><a href="/docs/linux/man/2-write/">write</a></b>(2) <i>always</i> moves the file offset to the end of the file, regardless of the use of <b>lseek</b>().</p>
<p>Some devices are incapable of seeking and POSIX does not specify which devices must support <b>lseek</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-dup/">dup</a></b>(2), <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3), <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3)</p>
