---
title: "S_ISSOCK(3)"
name: "s_issock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s_issock/"
description: "inode – file inode information"
---

<p>inode – file inode information</p> <h2>DESCRIPTION</h2>
<p>Each file has an inode containing metadata about the file. An application can retrieve this metadata using <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) (or related calls), which returns a <i>stat</i> structure, or <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2), which returns a <i>statx</i> structure.</p>
<p>The following is a list of the information typically found in, or associated with, the file inode, with the names of the corresponding structure fields returned by <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) and <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2):</p>
<dl> 
<dt>Device where inode resides</dt> 
<dd><i>stat.st_dev</i>; <i>statx.stx_dev_minor</i> and <i>statx.stx_dev_major</i></dd>
<dd>Each inode (as well as the associated file) resides in a filesystem that is hosted on a device. That device is identified by the combination of its major ID (which identifies the general class of device) and minor ID (which identifies a specific instance in the general class).</dd></dl>
<dl> 
<dt>Inode number</dt> 
<dd><i>stat.st_ino</i>; <i>statx.stx_ino</i></dd>
<dd>Each file in a filesystem has a unique inode number. Inode numbers are guaranteed to be unique only within a filesystem (i.e., the same inode numbers may be used by different filesystems, which is the reason that hard links may not cross filesystem boundaries). This field contains the file's inode number.</dd></dl>
<dl> 
<dt>File type and mode</dt> 
<dd><i>stat.st_mode</i>; <i>statx.stx_mode</i></dd>
<dd>See the discussion of file type and mode, below.</dd></dl>
<dl> 
<dt>Link count</dt> 
<dd><i>stat.st_nlink</i>; <i>statx.stx_nlink</i></dd>
<dd>This field contains the number of hard links to the file. Additional links to an existing file are created using <b><a href="/docs/linux/man/2-link/">link</a></b>(2).</dd></dl>
<dl> 
<dt>User ID</dt> 
<dd><i>stat.st_uid</i>; <i>statx.stx_uid</i></dd>
<dd>This field records the user ID of the owner of the file. For newly created files, the file user ID is the effective user ID of the creating process. The user ID of a file can be changed using <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2).</dd></dl>
<dl> 
<dt>Group ID</dt> 
<dd><i>stat.st_gid</i>; <i>statx.stx_gid</i></dd>
<dd>The inode records the ID of the group owner of the file. For newly created files, the file group ID is either the group ID of the parent directory or the effective group ID of the creating process, depending on whether or not the set-group-ID bit is set on the parent directory (see below). The group ID of a file can be changed using <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2).</dd></dl>
<dl> 
<dt>Device represented by this inode</dt> 
<dd><i>stat.st_rdev</i>; <i>statx.stx_rdev_minor</i> and <i>statx.stx_rdev_major</i></dd>
<dd>If this file (inode) represents a device, then the inode records the major and minor ID of that device.</dd></dl>
<dl> 
<dt>File size</dt> 
<dd><i>stat.st_size</i>; <i>statx.stx_size</i></dd>
<dd>This field gives the size of the file (if it is a regular file or a symbolic link) in bytes. The size of a symbolic link is the length of the pathname it contains, without a terminating null byte.</dd></dl>
<dl> 
<dt>Preferred block size for I/O</dt> 
<dd><i>stat.st_blksize</i>; <i>statx.stx_blksize</i></dd>
<dd>This field gives the &quot;preferred&quot; blocksize for efficient filesystem I/O. (Writing to a file in smaller chunks may cause an inefficient read-modify-rewrite.)</dd></dl>
<dl> 
<dt>Number of blocks allocated to the file</dt> 
<dd><i>stat.st_blocks</i>; <i>statx.stx_blocks</i></dd>
<dd>This field indicates the number of blocks allocated to the file, 512-byte units, (This may be smaller than <i>st_size</i>/512 when the file has holes.)</dd> 
 
<dd>The POSIX.1 standard notes that the unit for the <i>st_blocks</i> member of the <i>stat</i> structure is not defined by the standard. On many implementations it is 512 bytes; on a few systems, a different unit is used, such as 1024. Furthermore, the unit may differ on a per-filesystem basis.</dd></dl>
<dl> 
<dt>Last access timestamp (atime)</dt> 
<dd><i>stat.st_atime</i>; <i>statx.stx_atime</i></dd>
<dd>This is the file's last access timestamp. It is changed by file accesses, for example, by <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2), and <b><a href="/docs/linux/man/2-read/">read</a></b>(2) (of more than zero bytes). Other interfaces, such as <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), may or may not update the atime timestamp</dd> 
 
<dd>Some filesystem types allow mounting in such a way that file and/or directory accesses do not cause an update of the atime timestamp. (See <i>noatime</i>, <i>nodiratime</i>, and <i>relatime</i> in <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), and related information in <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2).) In addition, the atime timestamp is not updated if a file is opened with the <b>O_NOATIME</b> flag; see <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd></dl>
<dl> 
<dt>File creation (birth) timestamp (btime)</dt> 
<dd>(not returned in the <i>stat</i> structure); <i>statx.stx_btime</i></dd>
<dd>The file's creation timestamp. This is set on file creation and not changed subsequently.</dd> 
 
<dd>The btime timestamp was not historically present on UNIX systems and is not currently supported by most Linux filesystems.</dd></dl>
<dl> 
<dt>Last modification timestamp (mtime)</dt> 
<dd><i>stat.st_mtime</i>; <i>statx.stx_mtime</i></dd>
<dd>This is the file's last modification timestamp. It is changed by file modifications, for example, by <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2), <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2), and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) (of more than zero bytes). Moreover, the mtime timestamp of a directory is changed by the creation or deletion of files in that directory. The mtime timestamp is <i>not</i> changed for changes in owner, group, hard link count, or mode.</dd></dl>
<dl> 
<dt>Last status change timestamp (ctime)</dt> 
<dd><i>stat.st_ctime</i>; <i>statx.stx_ctime</i></dd>
<dd>This is the file's last status change timestamp. It is changed by writing or by setting inode information (i.e., owner, group, link count, mode, etc.).</dd></dl>
<p>The timestamp fields report time measured with a zero point at the <i>Epoch</i>, 1970-01-01 00:00:00 +0000, UTC (see <b><a href="/docs/linux/man/7-time/">time</a></b>(7)).</p>
<p>Nanosecond timestamps are supported on XFS, JFS, Btrfs, and ext4 (since Linux 2.6.23). Nanosecond timestamps are not supported in ext2, ext3, and Reiserfs. In order to return timestamps with nanosecond precision, the timestamp fields in the <i>stat</i> and <i>statx</i> structures are defined as structures that include a nanosecond component. See <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) and <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2) for details. On filesystems that do not support subsecond timestamps, the nanosecond fields in the <i>stat</i> and <i>statx</i> structures are returned with the value 0.</p> <h3>The file type and mode</h3>
<p>The <i>stat.st_mode</i> field (for <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2), the <i>statx.stx_mode</i> field) contains the file type and mode.</p>
<p>POSIX refers to the <i>stat.st_mode</i> bits corresponding to the mask <b>S_IFMT</b> (see below) as the <i>file type</i>, the 12 bits corresponding to the mask 07777 as the <i>file mode bits</i> and the least significant 9 bits (0777) as the <i>file permission bits</i>.</p>
<p>The following mask values are defined for the file type: <br/>
</p>
<table> <tr> <td><b>S_IFMT</b></td> <td>0170000</td> <td>bit mask for the file type bit field</td> </tr> <tr> <td><b></b></td> </tr> <tr> <td><b>S_IFSOCK</b></td> <td>0140000</td> <td>socket</td> </tr> <tr> <td><b>S_IFLNK</b></td> <td>0120000</td> <td>symbolic link</td> </tr> <tr> <td><b>S_IFREG</b></td> <td>0100000</td> <td>regular file</td> </tr> <tr> <td><b>S_IFBLK</b></td> <td>0060000</td> <td>block device</td> </tr> <tr> <td><b>S_IFDIR</b></td> <td>0040000</td> <td>directory</td> </tr> <tr> <td><b>S_IFCHR</b></td> <td>0020000</td> <td>character device</td> </tr> <tr> <td><b>S_IFIFO</b></td> <td>0010000</td> <td>FIFO</td> </tr>
</table><p>Thus, to test for a regular file (for example), one could write:</p>

<pre>stat(pathname, &amp;sb);
if ((sb.st_mode &amp; S_IFMT) == S_IFREG) {
    /* Handle regular file */
}
</pre><p>Because tests of the above form are common, additional macros are defined by POSIX to allow the test of the file type in <i>st_mode</i> to be written more concisely:</p> <dl> 
<dt><b>S_ISREG</b>(m)</dt> 
<dd>is it a regular file?</dd> 
<dt><b>S_ISDIR</b>(m)</dt> 
<dd>directory?</dd> 
<dt><b>S_ISCHR</b>(m)</dt> 
<dd>character device?</dd> 
<dt><b>S_ISBLK</b>(m)</dt> 
<dd>block device?</dd> 
<dt><b>S_ISFIFO</b>(m)</dt> 
<dd>FIFO (named pipe)?</dd> 
<dt><b>S_ISLNK</b>(m)</dt> 
<dd>symbolic link? (Not in POSIX.1-1996.)</dd> 
<dt><b>S_ISSOCK</b>(m)</dt> 
<dd>socket? (Not in POSIX.1-1996.)</dd>
</dl> <p>The preceding code snippet could thus be rewritten as:</p>

<pre>stat(pathname, &amp;sb);
if (S_ISREG(sb.st_mode)) {
    /* Handle regular file */
}
</pre><p>The definitions of most of the above file type test macros are provided if any of the following feature test macros is defined: <b>_BSD_SOURCE</b> (in glibc 2.19 and earlier), <b>_SVID_SOURCE</b> (in glibc 2.19 and earlier), or <b>_DEFAULT_SOURCE</b> (in glibc 2.20 and later). In addition, definitions of all of the above macros except <b>S_IFSOCK</b> and <b>S_ISSOCK</b>() are provided if <b>_XOPEN_SOURCE</b> is defined.</p>
<p>The definition of <b>S_IFSOCK</b> can also be exposed either by defining <b>_XOPEN_SOURCE</b> with a value of 500 or greater or (since glibc 2.24) by defining both <b>_XOPEN_SOURCE</b> and <b>_XOPEN_SOURCE_EXTENDED</b>.</p>
<p>The definition of <b>S_ISSOCK</b>() is exposed if any of the following feature test macros is defined: <b>_BSD_SOURCE</b> (in glibc 2.19 and earlier), <b>_DEFAULT_SOURCE</b> (in glibc 2.20 and later), <b>_XOPEN_SOURCE</b> with a value of 500 or greater, <b>_POSIX_C_SOURCE</b> with a value of 200112L or greater, or (since glibc 2.24) by defining both <b>_XOPEN_SOURCE</b> and <b>_XOPEN_SOURCE_EXTENDED</b>.</p>
<p>The following mask values are defined for the file mode component of the <i>st_mode</i> field: <br/>
</p>
<table> <tr> <td><b>S_ISUID</b></td> <td> 04000</td> <td>set-user-ID bit (see execve (2))</td> </tr> <tr> <td><b>S_ISGID</b></td> <td> 02000</td> <td>set-group-ID bit (see below)</td> </tr> <tr> <td><b>S_ISVTX</b></td> <td> 01000</td> <td>sticky bit (see below)</td> </tr> <tr> <td><b></b></td> </tr> <tr> <td><b>S_IRWXU</b></td> <td> 00700</td> <td>owner has read, write, and execute permission</td> </tr> <tr> <td><b>S_IRUSR</b></td> <td> 00400</td> <td>owner has read permission</td> </tr> <tr> <td><b>S_IWUSR</b></td> <td> 00200</td> <td>owner has write permission</td> </tr> <tr> <td><b>S_IXUSR</b></td> <td> 00100</td> <td>owner has execute permission</td> </tr> <tr> <td><b></b></td> </tr> <tr> <td><b>S_IRWXG</b></td> <td> 00070</td> <td>group has read, write, and execute permission</td> </tr> <tr> <td><b>S_IRGRP</b></td> <td> 00040</td> <td>group has read permission</td> </tr> <tr> <td><b>S_IWGRP</b></td> <td> 00020</td> <td>group has write permission</td> </tr> <tr> <td><b>S_IXGRP</b></td> <td> 00010</td> <td>group has execute permission</td> </tr> <tr> <td><b></b></td> </tr> <tr> <td><b>S_IRWXO</b></td> <td> 00007</td> <td>others (not in group) have read, write, and execute permission</td> </tr> <tr> <td><b>S_IROTH</b></td> <td> 00004</td> <td>others have read permission</td> </tr> <tr> <td><b>S_IWOTH</b></td> <td> 00002</td> <td>others have write permission</td> </tr> <tr> <td><b>S_IXOTH</b></td> <td> 00001</td> <td>others have execute permission</td> </tr>
</table><p>The set-group-ID bit (<b>S_ISGID</b>) has several special uses. For a directory, it indicates that BSD semantics are to be used for that directory: files created there inherit their group ID from the directory, not from the effective group ID of the creating process, and directories created there will also get the <b>S_ISGID</b> bit set. For an executable file, the set-group-ID bit causes the effective group ID of a process that executes the file to change as described in <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). For a file that does not have the group execution bit (<b>S_IXGRP</b>) set, the set-group-ID bit indicates mandatory file/record locking.</p>
<p>The sticky bit (<b>S_ISVTX</b>) on a directory means that a file in that directory can be renamed or deleted only by the owner of the file, by the owner of the directory, and by a privileged process.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>POSIX.1-1990 did not describe the <b>S_IFMT</b>, <b>S_IFSOCK</b>, <b>S_IFLNK</b>, <b>S_IFREG</b>, <b>S_IFBLK</b>, <b>S_IFDIR</b>, <b>S_IFCHR</b>, <b>S_IFIFO</b>, and <b>S_ISVTX</b> constants, but instead specified the use of the macros <b>S_ISDIR</b>() and so on.</p>
<p>The <b>S_ISLNK</b>() and <b>S_ISSOCK</b>() macros were not in POSIX.1-1996; the former is from SVID 4, the latter from SUSv2.</p>
<p>UNIX V7 (and later systems) had <b>S_IREAD</b>, <b>S_IWRITE</b>, <b>S_IEXEC</b>, and where POSIX prescribes the synonyms <b>S_IRUSR</b>, <b>S_IWUSR</b>, and <b>S_IXUSR</b>.</p> <h2>NOTES</h2>
<p>For pseudofiles that are autogenerated by the kernel, the file size (<i>stat.st_size</i>; <i>statx.stx_size</i>) reported by the kernel is not accurate. For example, the value 0 is returned for many files under the <i>/proc</i> directory, while various files under <i>/sys</i> report a size of 4096 bytes, even though the file content is smaller. For such files, one should simply try to read as many bytes as possible (and append '\0' to the returned buffer if it is to be interpreted as a string).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-stat/">stat</a></b>(1), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
