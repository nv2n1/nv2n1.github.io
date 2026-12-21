---

title: "fallocate(1)"
name: "fallocate"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fallocate/"
description: "fallocate – preallocate or deallocate space to a file"
---

<p>fallocate – preallocate or deallocate space to a file</p> <h2>SYNOPSIS</h2>
<p>fallocate [-c|-p|-z|-w] [-o offset] -l length [-n] filename</p><p>fallocate -d [-o offset] [-l length] filename</p><p>fallocate -r [-o offset] filename</p><p>fallocate -x [-o offset] -l length filename</p><h2>DESCRIPTION</h2>
<p><b>fallocate</b> is used to manipulate the allocated disk space for a file, either to deallocate or preallocate it. For filesystems which support the <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) system call, preallocation is done quickly by allocating blocks and marking them as uninitialized, requiring no IO to the data blocks. This is much faster than creating a file by filling it with zeroes.</p>
<p>The exit status returned by <b>fallocate</b> is 0 on success and 1 on failure.</p> <h2>OPTIONS</h2>
<p>The <i>length</i> and <i>offset</i> arguments may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB, and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;) or the suffixes KB (=1000), MB (=1000*1000), and so on for GB, TB, PB, EB, ZB, and YB.</p>
<p>The options <b>--collapse-range</b>, <b>--dig-holes</b>, <b>--report-holes</b>, <b>--punch-hole</b>, <b>--zero-range</b>, <b>--write-zeroes</b> and <b>--posix</b> are mutually exclusive.</p>
<p><b>-c</b>, <b>--collapse-range</b></p>
<p>Removes a byte range from a file, without leaving a hole. The byte range to be collapsed starts at <i>offset</i> and continues for <i>length</i> bytes. At the completion of the operation, the contents of the file starting at the location <i>offset</i>+<i>length</i> will be appended at the location <i>offset</i>, and the file will be <i>length</i> bytes smaller. The option <b>--keep-size</b> may not be specified for the collapse-range operation.</p><p>Available since Linux 3.15 for ext4 (only for extent-based files) and XFS.</p>
<p>A filesystem may place limitations on the granularity of the operation, in order to ensure efficient implementation. Typically, <i>offset</i> and <i>length</i> must be a multiple of the filesystem logical block size, which varies according to the filesystem type and configuration. If a filesystem has such a requirement, the operation will fail with the error <b>EINVAL</b> if this requirement is violated.</p> <p><b>-d</b>, <b>--dig-holes</b></p>
<p>Detect and dig holes. This makes the file sparse in-place, without using extra disk space. The minimum size of the hole depends on filesystem I/O block size (usually 4096 bytes). Also, when using this option, <b>--keep-size</b> is implied. If no range is specified by <b>--offset</b> and <b>--length</b>, then the entire file is analyzed for holes.</p><p>You can think of this option as doing a &quot;<b>cp --sparse</b>&quot; and then renaming the destination file to the original, without the need for extra disk space.</p>
<p>See <b>--punch-hole</b> for a list of supported filesystems.</p> <p><b>-r</b>, <b>--report-holes</b></p>
<p>Scan the file and report the distribution of holes without modifying it. Two kinds of holes are shown: file holes – blocks that the filesystem has not allocated (reported by SEEK_HOLE); data holes – ranges inside the file which are logically filled with zero bytes but still occupy disk space.</p><p>For each hole the offset, end and size in bytes are printed in verbose mode, followed by a summary that gives the total size and percentage of the file that each hole type represents by default. If no offset is specified with <b>--offset</b>, the whole file is scanned.</p>
<p>This option is read-only and can be used on any file to estimate how much space could be reclaimed by <b>--dig-holes</b>.</p>
<p>See <b>--punch-hole</b> for a list of supported filesystems.</p> <p><b>-i</b>, <b>--insert-range</b></p>
<p>Insert a hole of <i>length</i> bytes from <i>offset</i>, shifting existing data.</p><p>Supported for XFS (since Linux 4.1) and ext4 (since Linux 4.2).</p> <p><b>-l</b>, <b>--length</b> <i>length</i></p>
<p>Specifies the length of the range, in bytes.</p>
<p><b>-n</b>, <b>--keep-size</b></p>
<p>Do not modify the apparent length of the file. This may effectively allocate blocks past EOF, which can be removed with a truncate.</p>
<p><b>-o</b>, <b>--offset</b> <i>offset</i></p>
<p>Specifies the beginning offset of the range, in bytes.</p>
<p><b>-p</b>, <b>--punch-hole</b></p>
<p>Deallocates space (i.e., creates a hole) in the byte range starting at <i>offset</i> and continuing for <i>length</i> bytes. Within the specified range, partial filesystem blocks are zeroed, and whole filesystem blocks are removed from the file. After a successful call, subsequent reads from this range will return zeroes. This option may not be specified at the same time as the <b>--zero-range</b> option. Also, when using this option, <b>--keep-size</b> is implied.</p><p>Supported for XFS (since Linux 2.6.38), ext4 (since Linux 3.0), Btrfs (since Linux 3.7), tmpfs (since Linux 3.5) and gfs2 (since Linux 4.16).</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Enable verbose mode.</p>
<p><b>-w</b>, <b>--write-zeroes</b></p>
<p>Zeroes space in the byte range starting at <i>offset</i> and continuing for <i>length</i> bytes. Within the specified range, written blocks are preallocated for the regions that span the holes in the file. After a successful call, subsequent reads from this range will return zeroes and subsequent writes to that range do not require further changes to the file mapping metadata.</p><p>Zeroing is done within the filesystem. The filesystem may use a hardware-accelerated zeroing command or may submit regular writes. The behavior depends on the filesystem design and the available hardware.</p>
<p>Option <b>--keep-size</b> cannot be specified for the write-zeroes operation because allocating written blocks beyond the inode size is not permitted.</p> <p><b>-x</b>, <b>--posix</b></p>
<p>Enable POSIX operation mode. In that mode allocation operation always completes, but it may take longer time when fast allocation is not supported by the underlying filesystem.</p>
<p><b>-z</b>, <b>--zero-range</b></p>
<p>Zeroes space in the byte range starting at <i>offset</i> and continuing for <i>length</i> bytes. Within the specified range, blocks are preallocated for the regions that span the holes in the file. After a successful call, subsequent reads from this range will return zeroes.</p><p>Zeroing is done within the filesystem preferably by converting the range into unwritten extents. This approach means that the specified range will not be physically zeroed out on the device (except for partial blocks at either end of the range), and I/O is (otherwise) required only to update metadata.</p>
<p>Option <b>--keep-size</b> can be specified to prevent file length modification.</p>
<p>Available since Linux 3.14 for ext4 (only for extent-based files) and XFS.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>AUTHORS</h2>
<p><i>Eric Sandeen</i> &lt;sandeen@redhat.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-truncate/">truncate</a></b>(1), <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2), <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>fallocate</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
