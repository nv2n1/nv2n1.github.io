---
title: "f2fs_io(8)"
name: "f2fs_io"
section: "8"
letter: "f"
url: "/docs/linux/man/8-f2fs_io/"
description: "f2fs_io – f2fs ioctl utility"
---

<p>f2fs_io – f2fs ioctl utility</p> <h2>DESCRIPTION</h2>
<p><b>f2fs_io</b> is used to send various commands to the f2fs file system for administrative purposes.</p> <h2>AVAILABLE COMMANDS</h2>
<dl> 
<dt><b>set_verity</b> <i>[file]</i></dt> 
<dd>Set the verity flags associated with the specified file.</dd> 
<dt><b>getflags</b> <i>[file]</i></dt> 
<dd>Get the flags associated with the specified file.</dd> 
<dt><b>setflags</b> <i>[flag] [file]</i></dt> 
<dd>Set an f2fs file on specified file. The flag can be casefold, compression, and nocompression.</dd> 
<dt><b>shutdown</b> <i>shutdown filesystem</i></dt> 
<dd>Freeze and stop all IOs for the file system mounted on <i>dir.</i> The level parameter can be:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>going down with full sync</dd> 
<dt>1</dt> 
<dd>going down with checkpoint only</dd> 
<dt>2</dt> 
<dd>going down with no sync</dd> 
<dt>3</dt> 
<dd>going down with metadata flush</dd> 
<dt>4</dt> 
<dd>going down with fsck mark</dd>
</dl> <dl> 
<dt><b>pinfile</b> <i>[get|set] [file]</i></dt> 
<dd>Get or set the pinning status on a file.</dd> 
<dt><b>fallocate</b> <i>[keep_size] [offset] [length] [file]</i></dt> 
<dd>Request that space be allocated on a file. The <i>keep_size</i> parameter can be either 1 or 0.</dd> 
<dt><b>write</b> <i>[chunk_size in 4kb] [offset in chunk_size] [count] [pattern] [IO] [file_path]</i></dt> 
<dd>Write a given pattern to <i>file_path</i>. The <i>pattern</i> parameter can be:</dd>
</dl> <dl> 
<dt><b>zero</b></dt> 
<dd>zeros</dd> 
<dt><b>inc_num</b></dt> 
<dd>incrementing numbers</dd> 
<dt><b>rand</b></dt> 
<dd>random numbers</dd>
<dd>The <i>IO</i> parameter can be:</dd></dl> <dl> 
<dt><b>buffered</b></dt> 
<dd>buffered I/O</dd> 
<dt><b>dio</b></dt> 
<dd>direct I/O</dd> 
<dt><b>dsync</b></dt> 
<dd>direct I/O with O_DSYNC</dd>
</dl> <dl> 
<dt><b>read</b> <i>[chunk_size in 4kb] [offset in chunk_size] [count] [IO] [print_nbytes] [file_path]</i></dt> 
<dd>Read data in <i>file_path</i> and print <i>print_nbytes</i>. The <i>IO</i> options can be:</dd>
</dl> <dl> 
<dt><b>buffered</b></dt> 
<dd>buffered I/O</dd> 
<dt><b>dio</b></dt> 
<dd>direct I/O</dd>
</dl> <dl> 
<dt><b>fiemap</b> <i>[offset in 4kb] [count] [file_path]</i></dt> 
<dd>get block address in file</dd> 
<dt><b>gc_urgent</b> <i>dev [start|end|run] [time in sec]</i></dt> 
<dd>Start, end, or run gc_urgent for a given time period</dd> 
<dt><b>defrag_file</b> <i>[start] [length] [file_path]</i></dt> 
<dd>Defragment a file.</dd> 
<dt><b>copy</b> <i>[-d] [-m] [-s] [src_path] [dst_path]</i></dt> 
<dd>Copy file from src_path to dst_path. The <i>pattern</i> parameter can be:</dd>
</dl> <dl> 
<dt><b>-d</b></dt> 
<dd>use direct I/O</dd> 
<dt><b>-m</b></dt> 
<dd>use mmap for source file</dd> 
<dt><b>-s</b></dt> 
<dd>use sendfile to transfer data</dd>
</dl> <dl> 
<dt><b>get_cblocks</b> <i>[file]</i></dt> 
<dd>Get the number of compressed blocks.</dd> 
<dt><b>release_cblocks</b> <i>[file]</i></dt> 
<dd>Release compressed blocks to get free space.</dd> 
<dt><b>reserve_cblocks</b> <i>[file]</i></dt> 
<dd>Reserve free blocks to prepare decompressing blocks in the file.</dd> 
<dt><b>gc</b> <i>[sync_mode] [file]</i></dt> 
<dd>Trigger filesystem GC</dd>
</dl> <h2>AUTHOR</h2>
<p>This version of <b>f2fs_io</b> has been written by Jaegeuk Kim &lt;jaegeuk@kernel.org&gt;.</p> <h2>AVAILABILITY</h2>
<p><b>f2fs_io</b> is available from git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs-tools.git.</p>
