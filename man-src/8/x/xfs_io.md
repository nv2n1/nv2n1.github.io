---
title: "xfs_io(8)"
name: "xfs_io"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_io/"
description: "xfs_io – debug the I/O path of an XFS filesystem"
---

<p>xfs_io – debug the I/O path of an XFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_io [ -adfimrRstxT ] [ -c cmd ] ...
    [ -C cmd ] ... [ -p prog ] [ file ]
  
  xfs_io -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_io</b> is a debugging tool like <b><a href="/docs/linux/man/8-xfs_db/">xfs_db</a></b>(8), but is aimed at examining the regular file I/O paths rather than the raw XFS volume itself. These code paths include not only the obvious read/write/mmap interfaces for manipulating files, but also cover all of the XFS extensions (such as space preallocation, additional inode flags, etc).</p> <h2>OPTIONS</h2>
<p><b>xfs_io</b> commands may be run interactively (the default) or as arguments on the command line. Interactive mode always runs commands on the current open file, whilst commands run from the command line may be repeated on all open files rather than just the current open file. In general, open file iteration will occur for commands that operate on file content or state. In contrast, commands that operate on filesystem or system-wide state will only be run on the current file regardless of how many files are currently open. Multiple arguments may be given on the command line and they are run in the sequence given. The program exits one all commands have been run.</p>
<dl> 
<dt><b>-c</b><i> cmd</i></dt> 
<dd>Run the specified command on all currently open files. To maintain compatibility with historical usage, commands that can not be run on all open files will still be run but only execute once on the current open file. Multiple <b>-c</b> arguments may be given and may be interleaved on the command line in any order with <b>-C</b> commands.</dd> 
<dt><b>-C</b><i> cmd</i></dt> 
<dd>Run the specified command only on the current open file. Multiple <b>-C</b> arguments may be given and may be interleaved on the command line in any order with <b>-c</b> commands.</dd> 
<dt><b>-p</b><i> prog</i></dt> 
<dd>Set the program name for prompts and some error messages, the default value is <b>xfs_io</b>.</dd> 
<dt><b>-f</b></dt> 
<dd>Create <i>file</i> if it does not already exist.</dd> 
<dt><b>-r</b></dt> 
<dd>Open <i>file</i> read-only, initially. This is required if <i>file</i> is immutable or append-only.</dd> 
<dt><b>-i</b></dt> 
<dd>Start an idle thread. The purpose of this idle thread is to test io from a multi threaded process. With single threaded process, the file table is not shared and file structs are not reference counted. Spawning an idle thread can help detecting file struct reference leaks.</dd> 
<dt><b>-x</b></dt> 
<dd>Expert mode. Dangerous commands are only available in this mode. These commands also tend to require additional privileges.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl>
<p>The other <b><a href="/docs/linux/man/2-open/">open</a></b>(2) options described below are also available from the command line.</p> <h2>CONCEPTS</h2>
<p><b>xfs_io</b> maintains a number of open files and memory mappings. Files can be initially opened on the command line (optionally), and additional files can also be opened later.</p>
<p><b>xfs_io</b> commands can be broken up into three groups. Some commands are aimed at doing regular file I/O - read, write, sync, space preallocation, etc.</p>
<p>The second set of commands exist for manipulating memory mapped regions of a file - mapping, accessing, storing, unmapping, flushing, etc.</p>
<p>The remaining commands are for the navigation and display of data structures relating to the open files, mappings, and the filesystems where they reside.</p>
<p>Many commands have extensive online help. Use the <b>help</b> command for more details on any command.</p> <h2>FILE I/O COMMANDS</h2>
<dl> 
<dt><b>file [ </b><i>N</i><b> ]</b></dt> 
<dd>Display a list of all open files and (optionally) switch to an alternate current open file.</dd> 
<dt><b>open [[ -acdfrstRTPL ] </b><i>path</i><b> ]</b></dt> 
<dd>Closes the current file, and opens the file specified by <i>path</i> instead. Without any arguments, displays statistics about the current file - see the <b>stat</b> command.</dd>
</dl> <dl> 
<dt><b>-a</b></dt> 
<dd>opens append-only (O_APPEND).</dd> 
<dt><b>-d</b></dt> 
<dd>opens for direct I/O (O_DIRECT).</dd> 
<dt><b>-f</b></dt> 
<dd>creates the file if it doesn't already exist (O_CREAT).</dd> 
<dt><b>-r</b></dt> 
<dd>opens read-only (O_RDONLY).</dd> 
<dt><b>-s</b></dt> 
<dd>opens for synchronous I/O (O_SYNC).</dd> 
<dt><b>-t</b></dt> 
<dd>truncates on open (O_TRUNC).</dd> 
<dt><b>-n</b></dt> 
<dd>opens in non-blocking mode if possible (O_NONBLOCK).</dd> 
<dt><b>-T</b></dt> 
<dd>create a temporary file not linked into the filesystem namespace (O_TMPFILE). The pathname passed must refer to a directory which is treated as virtual parent for the newly created invisible file. Can not be used together with the <b>-r</b> option.</dd> 
<dt><b>-R</b></dt> 
<dd>marks the file as a realtime XFS file after opening it, if it is not already marked as such.</dd> 
<dt><b>-P</b></dt> 
<dd>opens the path as a referent only (O_PATH). This is incompatible with other flags specifying other O_xxx flags apart from <b>-L</b>.</dd> 
<dt><b>-L</b></dt> 
<dd>doesn't follow symlinks (O_NOFOLLOW). This is incompatible with other flags specifying other O_xxx flags apart from <b>-P</b>.</dd>
</dl> <dl> 
<dt><b>o</b></dt> 
<dd>See the <b>open</b> command.</dd> 
<dt><b>close</b></dt> 
<dd>Closes the current open file, marking the next open file as current (if one exists).</dd> 
<dt><b>c</b></dt> 
<dd>See the <b>close</b> command.</dd> 
<dt><b>chmod -r | -w</b></dt> 
<dd>Change the mode of the currently open file. The <b>-r</b> option will set the file permissions to read-only (0444), whilst the <b>-w</b> option will set the file permissions to read-write (0644). This allows xfs_io to set up mismatches between the file permissions and the open file descriptor read/write mode to exercise permission checks inside various syscalls.</dd> 
<dt><b>pread [ -b </b><i>bsize</i><b> ] [ -qUv ] [ -FBR [ -Z </b><i>seed</i><b> ] ] [ -V </b><i>vectors</i><b> ] </b><i>offset length</i></dt> 
<dd>Reads a range of bytes in a specified blocksize from the given <i>offset</i>.</dd>
</dl> <dl> 
<dt><b>-b</b></dt> 
<dd>can be used to set the blocksize into which the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) requests will be split. The default blocksize is 4096 bytes.</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode, do not write anything to standard output.</dd> 
<dt><b>-U</b></dt> 
<dd>Perform the <b><a href="/docs/linux/man/2-preadv2/">preadv2</a></b>(2) call with <i>RWF_DONTCACHE</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>dump the contents of the buffer after reading, by default only the count of bytes actually read is dumped.</dd> 
<dt><b>-F</b></dt> 
<dd>read the buffers in a forward sequential direction.</dd> 
<dt><b>-B</b></dt> 
<dd>read the buffers in a reverse sequential direction.</dd> 
<dt><b>-R</b></dt> 
<dd>read the buffers in the give range in a random order.</dd> 
<dt><b>-Z seed</b></dt> 
<dd>specify the random number seed used for random reads.</dd> 
<dt><b>-V vectors</b></dt> 
<dd>Use the vectored IO read syscall <b><a href="/docs/linux/man/2-preadv/">preadv</a></b>(2) with a number of blocksize length iovecs. The number of iovecs is set by the <i>vectors</i> parameter.</dd>
</dl> <dl> 
<dt><b>r</b></dt> 
<dd>See the <b>pread</b> command.</dd> 
<dt><b>pwrite [ -i </b><i>file</i><b> ] [ -qAdDwNOUW ] [ -s </b><i>skip</i><b> ] [ -b </b><i>size</i><b> ] [ -S </b><i>seed</i><b> ] [ -FBR [ -Z </b><i>zeed</i><b> ] ] [ -V </b><i>vectors</i><b> ] </b><i>offset length</i></dt> 
<dd>Writes a range of bytes in a specified blocksize from the given <i>offset</i>. The bytes written can be either a set pattern or read in from another file before writing.</dd>
</dl> <dl> 
<dt><b>-i</b></dt> 
<dd>allows an input <i>file</i> to be specified as the source of the data to be written.</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode, do not write anything to standard output.</dd> 
<dt><b>-d</b></dt> 
<dd>causes direct I/O, rather than the usual buffered I/O, to be used when reading the input file.</dd> 
<dt><b>-w</b></dt> 
<dd>call <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) once all writes are complete (included in timing results)</dd> 
<dt><b>-N</b></dt> 
<dd>Perform the <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2) call with <i>RWF_NOWAIT</i>.</dd> 
<dt><b>-D</b></dt> 
<dd>Perform the <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2) call with <i>RWF_DSYNC</i>.</dd> 
<dt><b>-A</b></dt> 
<dd>Perform the <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2) call with <i>RWF_ATOMIC</i>.</dd> 
<dt><b>-U</b></dt> 
<dd>Perform the <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2) call with <i>RWF_DONTCACHE</i>.</dd> 
<dt><b>-O</b></dt> 
<dd>perform pwrite once and return the (maybe partial) bytes written.</dd> 
<dt><b>-W</b></dt> 
<dd>call <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) once all writes are complete (included in timing results)</dd> 
<dt><b>-s</b></dt> 
<dd>specifies the number of bytes to <i>skip</i> from the start of the input file before starting to read.</dd> 
<dt><b>-b</b></dt> 
<dd>used to set the blocksize into which the <b><a href="/docs/linux/man/2-write/">write</a></b>(2) requests will be split. The default blocksize is 4096 bytes.</dd> 
<dt><b>-S</b></dt> 
<dd>used to set the (repeated) fill pattern which is used when the data to write is not coming from a file. The default buffer fill pattern value is 0xcdcdcdcd.</dd> 
<dt><b>-F</b></dt> 
<dd>write the buffers in a forward sequential direction.</dd> 
<dt><b>-B</b></dt> 
<dd>write the buffers in a reverse sequential direction.</dd> 
<dt><b>-R</b></dt> 
<dd>write the buffers in the give range in a random order.</dd> 
<dt><b>-Z seed</b></dt> 
<dd>specify the random number seed used for random write</dd> 
<dt><b>-V vectors</b></dt> 
<dd>Use the vectored IO write syscall <b><a href="/docs/linux/man/2-pwritev/">pwritev</a></b>(2) with a number of blocksize length iovecs. The number of iovecs is set by the <i>vectors</i> parameter.</dd>
</dl> <dl> 
<dt><b>w</b></dt> 
<dd>See the <b>pwrite</b> command.</dd> 
<dt><b>bmap [ -adelpv ] [ -n </b><i>nx</i><b> ]</b></dt> 
<dd>Prints the block mapping for the current open file. Refer to the <b><a href="/docs/linux/man/8-xfs_bmap/">xfs_bmap</a></b>(8) manual page for complete documentation.</dd> 
<dt><b>fiemap [ -alv ] [ -n </b><i>nx</i><b> ] [ </b><i>offset</i><b> [ </b><i>len</i><b> ]]</b></dt> 
<dd>Prints the block mapping for the current open file using the fiemap ioctl. Options behave as described in the <b><a href="/docs/linux/man/8-xfs_bmap/">xfs_bmap</a></b>(8) manual page.</dd>
</dl>

<p>Optionally, this command also supports passing the start offset from where to begin the mapping and the length of that region. The kernel will return any full extents which intersect with the requested range, and the <b>fiemap</b> command will print them in their entirety. If the requested range starts or ends in a hole, <b>fiemap</b> will print the hole, truncated to the requested range.</p>
<dl> 
<dt><b>extsize [ -R | -D ] [ </b><i>value</i><b> ]</b></dt> 
<dd>Display and/or modify the preferred extent size used when allocating space for the currently open file. If the <b>-R</b> option is specified, a recursive descent is performed for all directory entries below the currently open file (<b>-D</b> can be used to restrict the output to directories only). If the target file is a directory, then the inherited extent size is set for that directory (new files created in that directory inherit that extent size). The <i>value</i> should be specified in bytes, or using one of the usual units suffixes (k, m, g, b, etc). The extent size is always reported in units of bytes.</dd> 
<dt><b>cowextsize [ -R | -D ] [ </b><i>value</i><b> ]</b></dt> 
<dd>Display and/or modify the preferred copy-on-write extent size used when allocating space for the currently open file. If the <b>-R</b> option is specified, a recursive descent is performed for all directory entries below the currently open file (<b>-D</b> can be used to restrict the output to directories only). If the target file is a directory, then the inherited CoW extent size is set for that directory (new files created in that directory inherit that CoW extent size). The <i>value</i> should be specified in bytes, or using one of the usual units suffixes (k, m, g, b, etc). The extent size is always reported in units of bytes.</dd> 
<dt><b>allocsp </b><i>size</i><b> 0</b></dt> 
<dd>Sets the size of the file to <i>size</i> and zeroes any additional space allocated using the XFS_IOC_ALLOCSP/XFS_IOC_FREESP system call described in the <b><a href="/docs/linux/man/3-xfsctl/">xfsctl</a></b>(3) manual page. <b>allocsp</b> and <b>freesp</b> do exactly the same thing. <p>These commands are no longer supported as of Linux 5.17.</p> </dd> 
<dt><b>freesp </b><i>size</i><b> 0</b></dt> 
<dd>See the <b>allocsp</b> command.</dd> 
<dt><b>fadvise [ -r | -s | [[ -d | -n | -w ] </b><i>offset length </i><b>]]</b></dt> 
<dd>On platforms which support it, allows hints be given to the system regarding the expected I/O patterns on the file. The range arguments are required by some advise commands ([*] below), and the others must have no range arguments. With no arguments, the POSIX_FADV_NORMAL advice is implied (default readahead).</dd>
</dl> <dl> 
<dt><b>-d</b></dt> 
<dd>the data will not be accessed again in the near future (POSIX_FADV_DONTNEED[*]).</dd> 
<dt><b>-n</b></dt> 
<dd>data will be accessed once and not be reused (POSIX_FADV_NOREUSE[*]).</dd> 
<dt><b>-r</b></dt> 
<dd>expect access to data in random order (POSIX_FADV_RANDOM), which sets readahead to zero.</dd> 
<dt><b>-s</b></dt> 
<dd>expect access to data in sequential order (POSIX_FADV_SEQUENTIAL), which doubles the default readahead on the file.</dd> 
<dt><b>-w</b></dt> 
<dd>advises the specified data will be needed again (POSIX_FADV_WILLNEED[*]) which forces the maximum readahead.</dd>
</dl> <dl> 
<dt><b>fdatasync</b></dt> 
<dd>Calls <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) to flush the file's in-core data to disk.</dd> 
<dt><b>fsync</b></dt> 
<dd>Calls <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) to flush all in-core file state to disk.</dd> 
<dt><b>s</b></dt> 
<dd>See the <b>fsync</b> command.</dd> 
<dt><b>sync_range [ -a | -b | -w ] offset length </b></dt> 
<dd>On platforms which support it, allows control of syncing a range of the file to disk. With no options, SYNC_FILE_RANGE_WRITE is implied on the range supplied.</dd>
</dl> <dl> 
<dt><b>-a</b></dt> 
<dd>wait for IO in the given range to finish after writing (SYNC_FILE_RANGE_WAIT_AFTER).</dd> 
<dt><b>-b</b></dt> 
<dd>wait for IO in the given range to finish before writing (SYNC_FILE_RANGE_WAIT_BEFORE).</dd> 
<dt><b>-w</b></dt> 
<dd>start writeback of dirty data in the given range (SYNC_FILE_RANGE_WRITE).</dd>
</dl> <dl> 
<dt><b>sync</b></dt> 
<dd>Calls <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2) to flush all filesystems' in-core data to disk.</dd> 
<dt><b>syncfs</b></dt> 
<dd>Calls <b><a href="/docs/linux/man/2-syncfs/">syncfs</a></b>(2) to flush this filesystem's in-core data to disk.</dd> 
<dt><b>resvsp</b><i> offset length</i></dt> 
<dd>Allocates reserved, unwritten space for part of a file using the XFS_IOC_RESVSP system call described in the <b><a href="/docs/linux/man/3-xfsctl/">xfsctl</a></b>(3) manual page.</dd> 
<dt><b>unresvsp</b><i> offset length</i></dt> 
<dd>Frees reserved space for part of a file using the XFS_IOC_UNRESVSP system call described in the <b><a href="/docs/linux/man/3-xfsctl/">xfsctl</a></b>(3) manual page.</dd> 
<dt><b>falloc [ -k ]</b><i> offset length</i></dt> 
<dd>Allocates reserved, unwritten space for part of a file using the fallocate routine as described in the <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) manual page.</dd>
</dl> <dl> 
<dt><b>-k</b></dt> 
<dd>will set the FALLOC_FL_KEEP_SIZE flag as described in <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2).</dd>
</dl> <dl> 
<dt><b>fcollapse</b><i> offset length</i></dt> 
<dd>Call fallocate with FALLOC_FL_COLLAPSE_RANGE flag as described in the <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) manual page to de-allocates blocks and eliminates the hole created in this process by shifting data blocks into the hole.</dd> 
<dt><b>finsert</b><i> offset length</i></dt> 
<dd>Call fallocate with FALLOC_FL_INSERT_RANGE flag as described in the <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) manual page to create the hole by shifting data blocks.</dd> 
<dt><b>fpunch</b><i> offset length</i></dt> 
<dd>Punches (de-allocates) blocks in the file by calling fallocate with the FALLOC_FL_PUNCH_HOLE flag as described in the <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) manual page.</dd> 
<dt><b>funshare</b><i> offset length</i></dt> 
<dd>Call fallocate with FALLOC_FL_UNSHARE_RANGE flag as described in the <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) manual page to unshare all shared blocks within the range.</dd> 
<dt><b>fzero [ -k ]</b><i> offset length</i></dt> 
<dd>Call fallocate with FALLOC_FL_ZERO_RANGE flag as described in the <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) manual page to allocate and zero blocks within the range. With the <b>-k</b> option, use the FALLOC_FL_KEEP_SIZE flag as well.</dd> 
<dt><b>fwzero</b><i> offset length</i></dt> 
<dd>Call fallocate with FALLOC_FL_WRITE_ZEROES flag as described in the <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) manual page to allocate and zero blocks within the range by submitting write zeroes.</dd> 
<dt><b>zero</b><i> offset length</i></dt> 
<dd>Call xfsctl with <b>XFS_IOC_ZERO_RANGE</b> as described in the <b><a href="/docs/linux/man/3-xfsctl/">xfsctl</a></b>(3) manual page to allocate and zero blocks within the range.</dd> 
<dt><b>truncate</b><i> offset</i></dt> 
<dd>Truncates the current file at the given offset using <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2).</dd> 
<dt><b>sendfile [ -q ] -i </b><i>srcfile</i><b> | -f </b><i>N</i><b> [ </b><i>offset length </i><b>]</b></dt> 
<dd>On platforms which support it, allows a direct in-kernel copy between two file descriptors. The current open file is the target, the source must be specified as another open file (<b>-f</b>) or by path (<b>-i</b>).</dd>
</dl>
<p><b>-q</b> quiet mode, do not write anything to standard output.</p>
<dl> 
<dt><b>readdir [ -v ] [ -o </b><i>offset</i><b> ] [ -l </b><i>length</i><b> ] </b></dt> 
<dd>Read a range of directory entries from a given offset of a directory.</dd>
</dl> <dl> 
<dt><b>-v</b></dt> 
<dd>verbose mode - dump dirent content as defined in <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3)</dd> 
<dt><b>-o</b></dt> 
<dd>specify starting <i>offset</i></dd> 
<dt><b>-l</b></dt> 
<dd>specify total <i>length</i> to read (in bytes)</dd>
</dl> <dl> 
<dt><b>seek -a | -d | -h [ -r ] [ -s ] offset</b></dt> 
<dd>On platforms that support the <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) <b>SEEK_DATA</b> and <b>SEEK_HOLE</b> options, display the offsets of the specified segments.</dd>
</dl> <dl> 
<dt><b>-a</b></dt> 
<dd>Display both <b>data</b> and <b>hole</b> segments starting at the specified <b>offset.</b></dd> 
<dt><b>-d</b></dt> 
<dd>Display the <b>data</b> segment starting at the specified <b>offset.</b></dd> 
<dt><b>-h</b></dt> 
<dd>Display the <b>hole</b> segment starting at the specified <b>offset.</b></dd> 
<dt><b>-r</b></dt> 
<dd>Recursively display all the specified segments starting at the specified <b>offset.</b></dd> 
<dt><b>-s</b></dt> 
<dd>Display the starting <a href="/docs/linux/man/2-lseek/">lseek</a>(2) offset. This offset will be a calculated value when both data and holes are displayed together or performing a recusively display.</dd>
</dl> <dl> 
<dt><b>reflink [ -C ] [ -q ] src_file [src_offset dst_offset length]</b></dt> 
<dd>On filesystems that support the <b>FICLONERANGE</b> or <b>BTRFS_IOC_CLONE_RANGE</b> ioctls, map <i>length</i> bytes at offset <i>dst_offset</i> in the open file to the same physical blocks that are mapped at offset <i>src_offset</i> in the file <i>src_file</i> , replacing any contents that may already have been there. If a program writes into a reflinked block range of either file, the dirty blocks will be cloned, written to, and remapped (&quot;copy on write&quot;) in the affected file, leaving the other file(s) unchanged. If src_offset, dst_offset, and length are omitted, all contents of src_file will be reflinked into the open file.</dd>
</dl> <dl> 
<dt><b>-C</b></dt> 
<dd>Print timing statistics in a condensed format.</dd> 
<dt><b>-q</b></dt> 
<dd>Do not print timing statistics at all.</dd>
</dl> <dl> 
<dt><b>dedupe [ -C ] [ -q ] src_file src_offset dst_offset length</b></dt> 
<dd>On filesystems that support the <b>FIDEDUPERANGE</b> or <b>BTRFS_IOC_FILE_EXTENT_SAME</b> ioctls, map <i>length</i> bytes at offset <i>dst_offset</i> in the open file to the same physical blocks that are mapped at offset <i>src_offset</i> in the file <i>src_file</i> , but only if the contents of both ranges are identical. This is known as block-based deduplication. If a program writes into a reflinked block range of either file, the dirty blocks will be cloned, written to, and remapped (&quot;copy on write&quot;) in the affected file, leaving the other file(s) unchanged.</dd>
</dl> <dl> 
<dt><b>-C</b></dt> 
<dd>Print timing statistics in a condensed format.</dd> 
<dt><b>-q</b></dt> 
<dd>Do not print timing statistics at all.</dd>
</dl> <dl> 
<dt><b>copy_range [ -s </b><i>src_offset</i><b> ] [ -d </b><i>dst_offset</i><b> ] [ -l </b><i>length</i><b> ] src_file | -f </b><i>N</i></dt> 
<dd>On filesystems that support the <b><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a></b>(2) system call, copies data from the source file into the current open file. The source must be specified either by path (<b>src_file</b>) or as another open file (<b>-f</b>). If <i>length</i> is not specified, this command copies data from <i>src_offset</i> to the end of <b>src_file</b> into the dst_file at <i>dst_offset</i>.</dd>
</dl> <dl> 
<dt><b>-s</b></dt> 
<dd>Copy data from <i>src_file</i> beginning from <i>src_offset</i>.</dd> 
<dt><b>-d</b></dt> 
<dd>Copy data into the open file beginning at <i>dst_offset</i>.</dd> 
<dt><b>-l</b></dt> 
<dd>Copy up to <i>length</i> bytes of data.</dd>
</dl> <dl> 
<dt><b>swapext</b><i> donor_file </i></dt> 
<dd>Swaps extent forks between files. The current open file is the target. The donor file is specified by path. Note that file data is not copied (file content moves with the fork(s)).</dd> 
<dt><b>exchangerange [OPTIONS]</b><i>donor_file</i><b></b></dt> 
<dd>Exchanges contents between files. The current open file is the target. The donor file is specified by path. Note that file data is not copied (file content moves with the fork(s)). Options include:</dd>
</dl> <dl> 
<dt><b>-C</b></dt> 
<dd>Print timing information in a condensed format.</dd> 
<dt><b>-c</b></dt> 
<dd>Exchange contents only if file2 has not changed.</dd> 
<dt><b>-d</b><i> dest_offset</i></dt> 
<dd>Swap extents with open file beginning at <i>dest_offset</i>.</dd> 
<dt><b>-f</b></dt> 
<dd>Flush changed file data and file metadata to disk.</dd> 
<dt><b>-l</b><i> length</i></dt> 
<dd>Swap up to <i>length</i> bytes of data.</dd> 
<dt><b>-n</b></dt> 
<dd>Perform all the parameter validation checks but don't change anything.</dd> 
<dt><b>-s</b><i> src_offset</i></dt> 
<dd>Swap extents with donor file beginning at <i>src_offset</i>.</dd> 
<dt><b>-t</b></dt> 
<dd>Print timing information.</dd> 
<dt><b>-w</b></dt> 
<dd>Only exchange written ranges in the supplied file.</dd>
</dl> <dl> 
<dt><b>set_encpolicy [ -c </b><i>mode</i><b> ] [ -n </b><i>mode</i><b> ] [ -f </b><i>flags</i><b> ] [ -s </b><i>log2_dusize</i><b> ] [ -v </b><i>version</i><b> ] [ </b><i>keyspec</i><b> ]</b></dt> 
<dd>On filesystems that support encryption, assign an encryption policy to the current file. <i>keyspec</i> is a hex string which specifies the encryption key to use. For v1 encryption policies, <i>keyspec</i> must be a 16-character hex string (8 bytes). For v2 policies, <i>keyspec</i> must be a 32-character hex string (16 bytes). If unspecified, an all-zeroes value is used.</dd>
</dl> <dl> 
<dt><b>-c</b><i> mode</i></dt> 
<dd>contents encryption mode (e.g. AES-256-XTS)</dd> 
<dt><b>-n</b><i> mode</i></dt> 
<dd>filenames encryption mode (e.g. AES-256-CTS)</dd> 
<dt><b>-f</b><i> flags</i></dt> 
<dd>policy flags (numeric)</dd> 
<dt><b>-s</b><i> log2_dusize</i></dt> 
<dd>log2 of data unit size. Not supported by v1 policies.</dd> 
<dt><b>-v</b><i> version</i></dt> 
<dd>policy version. Defaults to 1 or 2 depending on the length of <i>keyspec</i>; or to 1 if <i>keyspec</i> is unspecified.</dd>
</dl> <dl> 
<dt><b>get_encpolicy [ -1 ] [ -t ]</b></dt> 
<dd>On filesystems that support encryption, display the encryption policy of the current file.</dd>
</dl> <dl> 
<dt><b>-1</b></dt> 
<dd>Use only the old ioctl to get the encryption policy. This only works if the file has a v1 encryption policy.</dd> 
<dt><b>-t</b></dt> 
<dd>Test whether v2 encryption policies are supported. Prints &quot;supported&quot;, &quot;unsupported&quot;, or an error message.</dd>
</dl> <dl> 
<dt><b>add_enckey [ -d </b><i>descriptor</i><b> ] [ -k </b><i>key_id</i><b> ]</b></dt> 
<dd>On filesystems that support encryption, add an encryption key to the filesystem containing the currently open file. By default, the raw key in binary (typically 64 bytes long) is read from standard input.</dd>
</dl> <dl> 
<dt><b>-d</b><i> descriptor</i></dt> 
<dd>key descriptor, as a 16-character hex string (8 bytes). If given, the key will be available for use by v1 encryption policies that use this descriptor. Otherwise, the key is added as a v2 policy key, and on success the resulting &quot;key identifier&quot; will be printed.</dd> 
<dt><b>-k</b><i> key_id</i></dt> 
<dd>ID of kernel keyring key of type &quot;fscrypt-provisioning&quot;. If given, the raw key will be taken from here rather than from standard input.</dd>
</dl> <dl> 
<dt><b>rm_enckey [ -a ] </b><i>keyspec</i></dt> 
<dd>On filesystems that support encryption, remove an encryption key from the filesystem containing the currently open file. <i>keyspec</i> is a hex string specifying the key to remove, as a 16-character &quot;key descriptor&quot; or a 32-character &quot;key identifier&quot;.</dd>
</dl> <dl> 
<dt><b>-a</b></dt> 
<dd>Remove the key for all users who have added it, not just the current user. This is a privileged operation.</dd>
</dl> <dl> 
<dt><b>enckey_status </b><i>keyspec</i></dt> 
<dd>On filesystems that support encryption, display the status of an encryption key. <i>keyspec</i> is a hex string specifying the key for which to display the status, as a 16-character &quot;key descriptor&quot; or a 32-character &quot;key identifier&quot;.</dd> 
<dt><b>lsattr</b> [ <b>-R</b> | <b>-D</b> | <b>-a</b> | <b>-v</b> ]</dt> 
<dd>List extended inode flags on the currently open file. If the <b>-R</b> option is specified, a recursive descent is performed for all directory entries below the currently open file (<b>-D</b> can be used to restrict the output to directories only). This is a depth first descent, it does not follow symlinks and it also does not cross mount points. <p>The current inode flag letters are documented below. Please refer to the <b>ioctl_xfs_fsgetxattr</b>(2) documentation for more details about what they mean.</p>  </dd>
</dl> <dl> 
<dt><b>r</b></dt> 
<dd>realtime file (XFS_XFLAG_REALTIME)  </dd> 
<dt><b>p</b></dt> 
<dd>prealloc (XFS_XFLAG_PREALLOC)  </dd> 
<dt><b>i</b></dt> 
<dd>immutable (XFS_XFLAG_IMMUTABLE)  </dd> 
<dt><b>a</b></dt> 
<dd>append only (XFS_XFLAG_APPEND)  </dd> 
<dt><b>s</b></dt> 
<dd>synchronous file writes (XFS_XFLAG_SYNC)  </dd> 
<dt><b>A</b></dt> 
<dd>noatime (XFS_XFLAG_NOATIME)  </dd> 
<dt><b>d</b></dt> 
<dd>nodump (XFS_XFLAG_NODUMP)  </dd> 
<dt><b>t</b></dt> 
<dd>inherit realtime flag (XFS_XFLAG_RTINHERIT)&quot;  </dd> 
<dt><b>P</b></dt> 
<dd>inherit project id (XFS_XFLAG_PROJINHERIT)  </dd> 
<dt><b>n</b></dt> 
<dd>no symlink creation (XFS_XFLAG_NOSYMLINKS)  </dd> 
<dt><b>e</b></dt> 
<dd>extent size hint (XFS_XFLAG_EXTSIZE)  </dd> 
<dt><b>E</b></dt> 
<dd>inherit extent size hint (XFS_XFLAG_EXTSZINHERIT)  </dd> 
<dt><b>f</b></dt> 
<dd>nodefrag (XFS_XFLAG_NODEFRAG)  </dd> 
<dt><b>S</b></dt> 
<dd>filestream allocator (XFS_XFLAG_FILESTREAM)  </dd> 
<dt><b>x</b></dt> 
<dd>direct access persistent memory (XFS_XFLAG_DAX)  </dd> 
<dt><b>C</b></dt> 
<dd>copy on write extent hint (XFS_XFLAG_COWEXTSIZE)  </dd> 
<dt><b>X</b></dt> 
<dd>has extended attributes (XFS_XFLAG_HASATTR)</dd>
</dl> 
<dl> 
<dt><b>chattr</b> [ <b>-R</b> | <b>-D</b> ] [ <b>+</b>/<b>-riasAdtPneEfSxC</b> ]</dt> 
<dd>Change extended inode flags on the currently open file. The <b>-R</b> and <b>-D</b> options have the same meaning as above. <p>See the <b>lsattr</b> command above for the list of inode flag letters.</p>  </dd> 
<dt><b>flink </b><i>path</i></dt> 
<dd>Link the currently open file descriptor into the filesystem namespace.</dd> 
<dt><b>stat</b> [ <b>-v</b>|<b>-r</b> ]</dt> 
<dd>Selected statistics from <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) and the XFS_IOC_GETXATTR system call on the current file. If the <b>-v</b> option is specified, the atime (last access), mtime (last modify), and ctime (last change) timestamps are also displayed. The <b>-r</b> option dumps raw fields from the stat structure.</dd> 
<dt><b>statx [ -v|-r ][ -m </b><i>basic</i><b> | -m </b><i>all</i><b> | -m </b><i>&lt;mask&gt;</i><b> ][ -FD ]</b></dt> 
<dd>Selected statistics from <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) and the XFS_IOC_GETXATTR system call on the current file.</dd>
</dl> <dl> 
<dt><b>-v</b></dt> 
<dd>Show timestamps.</dd> 
<dt><b>-r</b></dt> 
<dd>Dump raw statx structure values.</dd> 
<dt><b>-m basic</b></dt> 
<dd>Set the field mask for the statx call to STATX_BASIC_STATS.</dd> 
<dt><b>-m all</b></dt> 
<dd>Set all bits in the field mask for the statx call except for STATX__RESERVED. If no <b>-m</b> arguments are specified, the default is STATX_BASIC_STATS and STATX_BTIME.</dd> 
<dt><b>-m &lt;mask&gt;</b></dt> 
<dd>Specify a numeric field mask for the statx call.</dd> 
<dt><b>-m +</b><i>value</i></dt> 
<dd>Add this value to the statx field value. Values can be numeric, or they can be words describing the desired fields. See the help command output for a list of recognized words.</dd> 
<dt><b>-m -</b><i>value</i></dt> 
<dd>Remove this value from the statx field value.</dd> 
<dt><b>-m +</b><i>value</i><b>,-</b><i>value</i></dt> 
<dd>Add and remove multiple values from the statx field value.</dd> 
<dt><b>-F</b></dt> 
<dd>Force the attributes to be synced with the server.</dd> 
<dt><b>-D</b></dt> 
<dd>Don't sync attributes with the server.</dd>
</dl> <dl> 
<dt><b>chproj</b> [ <b>-R</b>|<b>-D</b> ]</dt> 
<dd>Modifies the project identifier associated with the current path. The <b>-R</b> option will recursively descend if the current path is a directory. The <b>-D</b> option will also recursively descend, only setting modifying projects on subdirectories. See the <b><a href="/docs/linux/man/8-xfs_quota/">xfs_quota</a></b>(8) manual page for more information about project identifiers.</dd> 
<dt><b>lsproj</b> [ <b>-R</b>|<b>-D</b> ]</dt> 
<dd>Displays the project identifier associated with the current path. The <b>-R</b> and <b>-D</b> options behave as described above, in <b>chproj.</b></dd> 
<dt><b>parent</b> [ <b>-fpz</b> ] [ <b>-b</b> bufsize ] [ <b>-i</b> ino ] [ <b>-n</b> name ] [<b> ino gen </b>]</dt> 
<dd>By default this command prints out the parent inode numbers, inode generation numbers and basenames of all the hardlinks which point to the inode of the current file. <p>If the optional <b>ino</b> and <b>gen</b> parameters are provided, they will be used to create a file handle on the same filesystem as the open file. The parents of the file represented by the handle will be reported instead of the open file.</p>  </dd>
</dl> <dl> 
<dt><b>-b</b></dt> 
<dd>Use a buffer of this size to receive parent pointer records from the kernel.</dd> 
<dt><b>-i</b></dt> 
<dd>Only show parent pointer records containing this inode number.</dd> 
<dt><b>-n</b></dt> 
<dd>Only show parent pointer records containing this directory entry name.</dd> 
<dt><b>-p</b></dt> 
<dd>the output is similar to the default output except pathnames up to the mount-point are printed out instead of the component name.</dd> 
<dt><b>-s</b></dt> 
<dd>Print records in short format: ino/gen/namelen/name</dd> 
<dt><b>-z</b></dt> 
<dd>Print only the first path from the root.</dd>
</dl> <dl> 
<dt><b>utimes</b><i> atime_sec atime_nsec mtime_sec mtime_nsec</i></dt> 
<dd>The utimes command changes the atime and mtime of the current file. sec uses UNIX timestamp notation and is the seconds elapsed since 1970-01-01 00:00:00 UTC. nsec is the nanoseconds since the sec. This value needs to be in the range 0-999999999 with UTIME_NOW and UTIME_OMIT being exceptions. Each (sec, nsec) pair constitutes a single timestamp value.</dd> 
<dt><b>startupdate [ </b><i>-e</i><b>]</b></dt> 
<dd>Create a temporary clone of a file in which to stage file updates. The <b>-e</b> option creates an empty staging file.</dd> 
<dt><b>cancelupdate</b></dt> 
<dd>Abandon changes from a update staging file.</dd> 
<dt><b>commitupdate [</b><i>OPTIONS</i><b>]</b></dt> 
<dd>Commit changes from a update staging file to the real file.</dd>
</dl> <dl> 
<dt><b>-C</b></dt> 
<dd>Print timing information in a condensed format.</dd> 
<dt><b>-h</b></dt> 
<dd>Only swap ranges in the update staging file that were actually written.</dd> 
<dt><b>-k</b></dt> 
<dd>Do not change file size.</dd> 
<dt><b>-n</b></dt> 
<dd>Check parameters without changing anything.</dd> 
<dt><b>-q</b></dt> 
<dd>Do not print timing information at all.</dd>
</dl> <dl> 
<dt><b>cachestat off len</b></dt> 
<dd>Print page cache statistics for the given file range.  </dd>
</dl> <h2>MEMORY MAPPED I/O COMMANDS</h2>
<dl> 
<dt><b>mmap [ </b><i>N</i><b> | [[ -rwxS ] [-s </b><i>size</i><b> ] </b><i>offset length </i><b>]]</b></dt> 
<dd>With no arguments, <b>mmap</b> shows the current mappings. Specifying a single numeric argument <i>N</i> sets the current mapping. If two arguments are specified (a range specified by <i>offset</i> and <i>length</i>), a new mapping is created spanning the range, and the protection mode can be given as a combination of PROT_READ (<b>-r</b>), PROT_WRITE (<b>-w</b>), and PROT_EXEC (<b>-x</b>). The mapping will be created with the MAP_SHARED flag by default, or with the Linux specific (MAP_SYNC | MAP_SHARED_VALIDATE) flags if <b>-S</b> is given. <b>-s</b><i> size</i> is used to do a mmap(size) &amp;&amp; munmap(size) operation at first, try to reserve some extendible free memory space, if <i>size</i> is bigger than <i>length</i> parameter. But there's not guarantee that the memory after <i>length</i> ( up to <i>size</i> ) will stay free. <b>e.g.</b> &quot;mmap -rw -s 8192 1024&quot; will mmap 0 ~ 1024 bytes memory, but try to reserve 1024 ~ 8192 free space(no guarantee). This free space will helpful for &quot;mremap 8192&quot; without MREMAP_MAYMOVE flag.</dd> 
<dt><b>mm</b></dt> 
<dd>See the <b>mmap</b> command.</dd> 
<dt><b>mremap [ -f &lt;new_address&gt; ] [ -m ] </b><i>new_length</i></dt> 
<dd>Changes the current mapping size to <i>new_length</i>. Whether the mapping may be moved is controlled by the flags passed; MREMAP_FIXED (<b>-f</b>), or MREMAP_MAYMOVE (<b>-m</b>). <i>new_length</i> specifies a page-aligned address to which the mapping must be moved. It can be set to 139946004389888, 4096k or 1g etc.</dd> 
<dt><b>mrm</b></dt> 
<dd>See the <b>mremap</b> command.</dd> 
<dt><b>munmap</b></dt> 
<dd>Unmaps the current memory mapping.</dd> 
<dt><b>mu</b></dt> 
<dd>See the <b>munmap</b> command.</dd> 
<dt><b>mread [ -f | -v ] [ -r ] [</b><i> offset length </i><b>]</b></dt> 
<dd>Accesses a segment of the current memory mapping, optionally dumping it to the standard output stream (with <b>-v</b> or <b>-f</b> option) for inspection. The accesses are performed sequentially from the start <i>offset</i> by default, but can also be done from the end backwards through the mapping if the <b>-r</b> option in specified. The two verbose modes differ only in the relative offsets they display, the <b>-f</b> option is relative to file start, whereas <b>-v</b> shows offsets relative to the start of the mapping.</dd> 
<dt><b>mr</b></dt> 
<dd>See the <b>mread</b> command.</dd> 
<dt><b>mwrite [ -r ] [ -S </b><i>seed</i><b> ] [ </b><i>offset length </i><b>]</b></dt> 
<dd>Stores a byte into memory for a range within a mapping. The default stored value is 'X', repeated to fill the range specified, but this can be changed using the <b>-S</b> option. The memory stores are performed sequentially from the start offset by default, but can also be done from the end backwards through the mapping if the <b>-r</b> option in specified.</dd> 
<dt><b>mw</b></dt> 
<dd>See the <b>mwrite</b> command.</dd> 
<dt><b>msync [ -i ] [ -a | -s ] [ </b><i>offset length </i><b>]</b></dt> 
<dd>Writes all modified copies of pages over the specified range (or entire mapping if no range specified) to their backing storage locations. Also, optionally invalidates (<b>-i</b>) so that subsequent references to the pages will be obtained from their backing storage locations (instead of cached copies). The flush can be done synchronously (<b>-s)</b> or asynchronously (<b>-a</b>).</dd> 
<dt><b>ms</b></dt> 
<dd>See the <b>msync</b> command.</dd> 
<dt><b>madvise [ -d | -r | -s | -w ] [ </b><i>offset length </i><b>]</b></dt> 
<dd>Modifies page cache behavior when operating on the current mapping. The range arguments are required by some advise commands ([*] below). With no arguments, the POSIX_MADV_NORMAL advice is implied (default readahead).</dd>
</dl> <dl> 
<dt><b>-d</b></dt> 
<dd>the pages will not be needed (POSIX_MADV_DONTNEED[*]).</dd> 
<dt><b>-r</b></dt> 
<dd>expect random page references (POSIX_MADV_RANDOM), which sets readahead to zero.</dd> 
<dt><b>-s</b></dt> 
<dd>expect sequential page references (POSIX_MADV_SEQUENTIAL), which doubles the default readahead on the file.</dd> 
<dt><b>-w</b></dt> 
<dd>advises the specified pages will be needed again (POSIX_MADV_WILLNEED[*]) which forces the maximum readahead.</dd>
</dl> <dl> 
<dt><b>mincore</b></dt> 
<dd>Dumps a list of pages or ranges of pages that are currently in core, for the current memory mapping.  </dd>
</dl> <h2>FILESYSTEM COMMANDS</h2>
<dl> 
<dt><b>aginfo [ -a </b><i>agno</i><b> ]</b></dt> 
<dd>Show information about or update the state of allocation groups.</dd>
</dl><dl> 
<dt><b>-a</b></dt> 
<dd>Act only on a specific allocation group.</dd>
</dl> 
<dl> 
<dt><b>bulkstat [ -a </b><i>agno</i><b> ] [ -d ] [ -e </b><i>endino</i><b> ] [ -m ] [ -n </b><i>batchsize</i><b> ] [ -q ] [ -s </b><i>startino</i><b> ] [ -v </b><i>version&quot;</i><b>]</b></dt> 
<dd>Display raw stat information about a bunch of inodes in an XFS filesystem. Options are as follows:</dd>
</dl> <dl> 
<dt><b>-a</b><i> agno</i></dt> 
<dd>Display only results from the given allocation group. If not specified, all results returned will be displayed.</dd> 
<dt><b>-d</b></dt> 
<dd>Print debugging information about call results.</dd> 
<dt><b>-e</b><i> endino</i></dt> 
<dd>Stop displaying records when this inode number is reached. Defaults to stopping when the system call stops returning results.</dd> 
<dt><b>-m</b></dt> 
<dd>Include metadata directories in the output.</dd> 
<dt><b>-n</b><i> batchsize</i></dt> 
<dd>Retrieve at most this many records per call. Defaults to 4,096.</dd> 
<dt><b>-q</b></dt> 
<dd>Run quietly. Does not parse or output retrieved bulkstat information.</dd> 
<dt><b>-s</b><i> startino</i></dt> 
<dd>Display inode allocation records starting with this inode. Defaults to the first inode in the filesystem. If the given inode is not allocated, results will begin with the next allocated inode in the filesystem.</dd> 
<dt><b>-v</b><i> version</i></dt> 
<dd>Use a particular version of the kernel interface. Currently supported versions are 1 and 5.</dd>
</dl> <dl> 
<dt><b>bulkstat_single [ -d ] [ -m ] [ -v </b><i>version</i><b> ] [ </b><i>inum...</i><b> | </b><i>special...</i><b> ]</b></dt> 
<dd>Display raw stat information about individual inodes in an XFS filesystem. The <b>-d</b>, <b>-m</b>, and <b>-v</b> options are the same as the <b>bulkstat</b> command. Arguments must be inode numbers or any of the special values:</dd>
</dl> <dl> 
<dt><b>root</b></dt> 
<dd>Display information about the root directory inode.</dd>
</dl> <dl> 
<dt><b>freeze</b></dt> 
<dd>Suspend all write I/O requests to the filesystem of the current file. Only available in expert mode and requires privileges.</dd> 
<dt><b>thaw</b></dt> 
<dd>Undo the effects of a filesystem freeze operation. Only available in expert mode and requires privileges.</dd> 
<dt><b>inject [ </b><i>tag</i><b> ]</b></dt> 
<dd>Inject errors into a filesystem to observe filesystem behavior at specific points under adverse conditions. Without the <i>tag</i> argument, displays the list of error tags available. Only available in expert mode and requires privileges.  </dd> 
<dt><b>rginfo [ -r </b><i>rgno</i><b> ]</b></dt> 
<dd>Show information about or update the state of realtime allocation groups.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>Act only on a specific realtime group.</dd>
</dl> 
<dl> 
<dt><b>resblks [ </b><i>blocks</i><b> ]</b></dt> 
<dd>Get and/or set count of reserved filesystem blocks using the XFS_IOC_GET_RESBLKS or XFS_IOC_SET_RESBLKS system calls. Note -- this can be useful for exercising out of space behavior. Only available in expert mode and requires privileges.</dd> 
<dt><b>shutdown</b> [ <b>-f</b> ]</dt> 
<dd>Force the filesystem to shut down, preventing any further IO. XFS and other filesystems implement this functionality, although implementation details may differ slightly. Only available in expert mode and requires privileges.</dd>
</dl>

<p>By default, the filesystem will not attempt to flush completed transactions to disk before shutting down the filesystem. This simulates a disk failure or crash.</p> <dl> 
<dt><b>-f</b></dt> 
<dd>Force the filesystem to flush all completed transactions to disk before shutting down, matching XFS behavior when critical corruption is encountered.</dd>
</dl> <dl> 
<dt><b>statfs [ -c ] [ -g ] [ -s ]</b></dt> 
<dd>Report selected statistics on the filesystem where the current file resides. The default behavior is to enable all three reporting options:</dd>
</dl> <dl> 
<dt><b>-c</b></dt> 
<dd>Display <b>XFS_IOC_FSCOUNTERS</b> summary counter data.</dd> 
<dt><b>-g</b></dt> 
<dd>Display <b>XFS_IOC_FSGEOMETRY</b> filesystem geometry data.</dd> 
<dt><b>-s</b></dt> 
<dd>Display <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2) data.</dd>
</dl> <dl> 
<dt><b>inode [ [ -n ] </b><i>number</i><b> ] [ -v ]</b></dt> 
<dd>The inode command queries physical information about an inode. With no arguments, it will return 1 or 0, indicating whether or not any inode numbers greater than 32 bits are currently in use in the filesystem. If given an inode <i>number</i> as an argument, the command will return the same inode <i>number</i> if it is in use, or 0 if not. With <b>-n</b><i> number</i> , the next used inode number after this <i>number</i> will be returned, or zero if the supplied inode number is the highest one in use. With <b>-v</b> the command will also report the number of bits (32 or 64) used by the inode <i>number</i> printed in the result; if no inode <i>number</i> was specified on the command line, the maximum possible inode number in the system will be printed along with its size.</dd> 
<dt><b>inumbers [ -a </b><i>agno</i><b> ] [ -d ] [ -e </b><i>endino</i><b> ] [ -n </b><i>batchsize</i><b> ] [ -s </b><i>startino</i><b> ] [ -v </b><i>version</i><b> ]</b></dt> 
<dd>Prints allocation information about groups of inodes in an XFS filesystem. Callers can use this information to figure out which inodes are allocated. Options are as follows:</dd>
</dl> <dl> 
<dt><b>-a</b><i> agno</i></dt> 
<dd>Display only results from the given allocation group. If not specified, all results returned will be displayed.</dd> 
<dt><b>-d</b></dt> 
<dd>Print debugging information about call results.</dd> 
<dt><b>-e</b><i> endino</i></dt> 
<dd>Stop displaying records when this inode number is reached. Defaults to stopping when the system call stops returning results.</dd> 
<dt><b>-n</b><i> batchsize</i></dt> 
<dd>Retrieve at most this many records per call. Defaults to 4,096.</dd> 
<dt><b>-s</b><i> startino</i></dt> 
<dd>Display inode allocation records starting with this inode. Defaults to the first inode in the filesystem. If the given inode is not allocated, results will begin with the next allocated inode in the filesystem.</dd> 
<dt><b>-v</b><i> version</i></dt> 
<dd>Use a particular version of the kernel interface. Currently supported versions are 1 and 5.</dd>
</dl> <dl> 
<dt><b>scrub </b><i>type</i><b> [ </b><i>agnumber</i><b> | </b><i>rgnumber</i><b> | </b><i>ino</i><b> </b><i>gen</i><b> | </b><i>metapath</i><b> [ </b><i>rgnumber</i><b> ] ]</b></dt> 
<dd>Scrub internal XFS filesystem metadata. The <b>type</b> parameter specifies which type of metadata to scrub. For AG metadata, one AG number must be specified. For realtime group metadata, one rtgroup number must be specified. For file metadata, the scrub is applied to the open file unless the inode number and generation number are specified. For metapath, the name of a file or a raw number must be specified. If the metapath file is a per-rtgroup file, the group number must be specified.</dd>
</dl><dl> 
<dt><b>scrubv [ -b NN ] [ -d ] [ -m oflags ] [ -r ] [ -v NN ] [ -w ms ] </b><i>group</i><b> [ </b><i>agnumber</i><b> | </b><i>ino</i><b> </b><i>gen</i><b> ]</b></dt> 
<dd>Scrub a bunch of internal XFS filesystem metadata. The <b>group</b> parameter specifies which group of metadata to scrub. Valid groups are <i>ag</i>, <i>agheader</i>, <i>inode</i>, <i>iscan</i>, <i>fs</i>, <i>probe</i>, <i>rtgroup</i>, or <i>summary</i>. <p>For <b>ag</b> and <b>agheader</b> metadata, one AG number must be specified. For <b>inode</b> metadata, the scrub is applied to the open file unless the inode number and generation number are specified. For <b>rtgroup</b> metadata, one rt group number must be specified.</p>  </dd>
</dl> <dl> 
<dt><b>-b </b><i>NN</i></dt> 
<dd>Inject scrub barriers into the vector stream at the given interval. Barriers abort vector processing if any previous scrub function found corruption.</dd> 
<dt><b>-d</b></dt> 
<dd>Enables debug mode.</dd> 
<dt><b>-m</b></dt> 
<dd>Fail scrub barriers if any of these scrub output flags are seen.</dd> 
<dt><b>-r</b></dt> 
<dd>Repair metadata if corruptions are found. This option requires expert mode.</dd> 
<dt><b>-v </b><i>NN</i></dt> 
<dd>Force a particular API version. <b>single</b> selects XFS_SCRUB_METADATA (one-by-one). <b>vector</b> selects XFS_SCRUBV_METADATA (vectored). If no option is specified, vector mode will be used, with a fallback to single mode if the kernel doesn't recognize the vector mode ioctl.</dd> 
<dt><b>-w </b><i>us</i></dt> 
<dd>Wait the given number of microseconds between each scrub function.</dd>
</dl> <dl> 
<dt><b>repair </b><i>type</i><b> [ </b><i>agnumber</i><b> | </b><i>ino</i><b> </b><i>gen</i><b> ]</b></dt> 
<dd>Repair internal XFS filesystem metadata. The <b>type</b> parameter specifies which type of metadata to repair. For AG metadata, one AG number must be specified. For file metadata, the repair is applied to the open file unless the inode number and generation number are specified. The <b>-R</b> option can be specified to force rebuilding of a metadata structure.</dd> 
<dt><b>label</b><i> </i><b>[ -c | -s </b><i>label</i><b> ] </b></dt> 
<dd>On filesystems that support online label manipulation, get, set, or clear the filesystem label. With no options, print the current filesystem label. The <b>-c</b> option clears the filesystem label by setting it to the null string. The <b>-s </b><i>label</i> option sets the filesystem label to <i>label</i>. If the label is longer than the filesystem will accept, <b>xfs_io</b> will print an error message. XFS filesystem labels can be at most 12 characters long.</dd> 
<dt><b>fsmap [ -d | -l | -r ] [ -m | -v ] [ -n </b><i>nx</i><b> ] [ </b><i>start</i><b> ] [ </b><i>end</i><b> ]</b></dt> 
<dd>Prints the mapping of disk blocks used by the filesystem hosting the current file. The map lists each extent used by files, allocation group metadata, journalling logs, and static filesystem metadata, as well as any regions that are unused. Each line of the listings takes the following form:</dd>
</dl>

<p><i>extent</i>: <i>major</i>:<i>minor</i> [<i>startblock</i>..<i>endblock</i>]: <i>owner</i> <i>startoffset</i>..<i>endoffset</i> <i>length</i></p><p>Static filesystem metadata, allocation group metadata, btrees, journalling logs, and free space are marked by replacing the <i>startoffset</i>..<i>endoffset</i> with the appropriate marker. All blocks, offsets, and lengths are specified in units of 512-byte blocks, no matter what the filesystem's block size is. The optional <i>start</i> and <i>end</i> arguments can be used to constrain the output to a particular range of disk blocks. If these two options are specified, exactly one of <b>-d</b>, <b>-l</b>, or <b>-r</b> must also be set.</p> <dl> 
<dt><b>-d</b></dt> 
<dd>Display only extents from the data device. This option only applies for XFS filesystems.</dd> 
<dt><b>-l</b></dt> 
<dd>Display only extents from the external log device. This option only applies to XFS filesystems.</dd> 
<dt><b>-r</b></dt> 
<dd>Display only extents from the realtime device. This option only applies to XFS filesystems.</dd> 
<dt><b>-m</b></dt> 
<dd>Display results in a machine readable format (CSV). This option is not compatible with the <b>-v</b> flag. The columns of the output are: extent number, device major, device minor, physical start, physical end, owner, offset start, offset end, length. The start, end, and length numbers are provided in units of 512b. The owner field is a special string that takes the form:  </dd>
</dl> <dl> 
<dt><i>inode_%lld_data</i></dt> 
<dd>for inode data.</dd> 
<dt><i>inode_%lld_data_bmbt</i></dt> 
<dd>for inode data extent maps.</dd> 
<dt><i>inode_%lld_attr</i></dt> 
<dd>for inode extended attribute data.</dd> 
<dt><i>inode_%lld_attr_bmbt</i></dt> 
<dd>for inode extended attribute extent maps.</dd> 
<dt><i>special_%u:%u</i></dt> 
<dd>for other filesystem metadata.</dd>
</dl> 
<dl> 
<dt><b>-n</b><i> num_extents</i></dt> 
<dd>If this option is given, <b>fsmap</b> obtains the extent list of the file in groups of <i>num_extents</i> extents. In the absence of <b>-n</b>, <b>fsmap</b> queries the system for extents in groups of 131,072 records.</dd> 
<dt><b>-v</b></dt> 
<dd>Shows verbose information. When this flag is specified, additional AG specific information is appended to each line in the following form:</dd>
</dl>
<p><i>agno</i> (<i>startagblock</i>..<i>endagblock</i>) <i>nblocks</i> <i>flags</i></p>
<dl> 
 
<dd>A second <b>-v</b> option will print out the <i>flags</i> legend. This option is not compatible with the <b>-m</b> flag.</dd>
</dl> <dl> 
<dt><b>fsuuid</b></dt> 
<dd>Print the mounted filesystem UUID.</dd> 
<dt><b>sysfspath</b></dt> 
<dd>Print the sysfs or debugfs path for the mounted filesystem. <p>The <b>-d</b> option selects debugfs instead of sysfs.</p> </dd> 
<dt><b>getfsprops </b><i>name</i><b> [ </b><i>names</i><b>... ]</b></dt> 
<dd>Retrieve the values of the given filesystem properties.</dd> 
<dt><b>listfsprops [ </b><i>-v</i><b> ]</b></dt> 
<dd>List all filesystem properties that have been stored in the filesystem. If the <b>-v</b> flag is specified, prints the values of the properties.</dd> 
<dt><b>setfsprops </b><i>name</i><b>=</b><i>value</i><b> [ </b><i>name</i><b>=</b><i>value</i><b>... ]</b></dt> 
<dd>Set the given filesystem properties to the specified values.</dd> 
<dt><b>removefsprops </b><i>name</i><b> [ </b><i>names</i><b>... ]</b></dt> 
<dd>Remove the given filesystem properties.  </dd>
</dl> <h2>OTHER COMMANDS</h2>
<dl> 
<dt><b>help [ </b>command<b> ]</b></dt> 
<dd>Display a brief description of one or all commands.</dd> 
<dt><b>print</b></dt> 
<dd>Display a list of all open files and memory mapped regions. The current file and current mapping are distinguishable from any others.</dd> 
<dt><b>p</b></dt> 
<dd>See the <b>print</b> command.</dd> 
<dt><b>quit</b></dt> 
<dd>Exit <b>xfs_io</b>.</dd> 
<dt><b>q</b></dt> 
<dd>See the <b>quit</b> command.</dd> 
<dt><b>log_writes -d </b><i>device</i><b> -m </b><i>mark</i></dt> 
<dd>Create a mark named <i>mark</i> in the dm-log-writes log specified by <i>device.</i> This is intended to be equivalent to the shell command: <p><b>dmsetup message</b> <i>device</i> <b>0 mark</b> <i>mark</i></p> </dd>
</dl><dl> 
<dt><b>lw</b></dt> 
<dd>See the <b>log_writes</b> command.</dd> 
<dt><b>crc32cselftest</b></dt> 
<dd>Test the internal crc32c implementation to make sure that it computes results correctly.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mkfs.xfs</b>(8), <b><a href="/docs/linux/man/3-xfsctl/">xfsctl</a></b>(3), <b><a href="/docs/linux/man/8-xfs_bmap/">xfs_bmap</a></b>(8), <b><a href="/docs/linux/man/8-xfs_db/">xfs_db</a></b>(8), <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5), <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2), <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/2-fstatfs/">fstatfs</a></b>(2), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2), <b><a href="/docs/linux/man/3-futimens/">futimens</a></b>(3), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2), <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), <b><a href="/docs/linux/man/8-dmsetup/">dmsetup</a></b>(8).</p>
