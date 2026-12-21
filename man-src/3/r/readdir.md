---
title: "readdir(3)"
name: "readdir"
section: "3"
letter: "r"
url: "/docs/linux/man/3-readdir/"
description: "readdir – read a directory"
---

<p>readdir – read a directory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dirent.h&gt;
struct dirent *readdir(DIR *dirp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>readdir</b>() function returns a pointer to a <i>dirent</i> structure representing the next directory entry in the directory stream pointed to by <i>dirp</i>. It returns NULL on reaching the end of the directory stream or if an error occurred.</p>
<p>In the glibc implementation, the <i>dirent</i> structure is defined as follows:</p>

<pre>struct dirent {
    ino_t          d_ino;       /* Inode number */
    off_t          d_off;       /* Not an offset; see below */
    unsigned short d_reclen;    /* Length of this record */
    unsigned char  d_type;      /* Type of file; not supported
                                   by all filesystem types */
    char           d_name[256]; /* Null-terminated filename */
};
</pre><p>The only fields in the <i>dirent</i> structure that are mandated by POSIX.1 are <i>.d_name</i> and <i>.d_ino</i>. The other fields are unstandardized, and not present on all systems; see VERSIONS.</p>
<p>The fields of the <i>dirent</i> structure are as follows:</p>
<dl> 
<dt><i>.d_ino</i></dt> 
<dd>This is the inode number of the file in the filesystem containing the directory on which <b>readdir</b>() was called. If the directory entry is a mount point, then <i>.d_ino</i> differs from <i>.st_ino</i> returned by <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) on this file: <i>.d_ino</i> is the inode number of the mount point, while <i>.st_ino</i> is the inode number of the root directory of the mounted filesystem.</dd> 
<dt><i>.d_off</i></dt> 
<dd>The value returned in <i>.d_off</i> is the same as would be returned by calling <b><a href="/docs/linux/man/3-telldir/">telldir</a></b>(3) at the current position in the directory stream. Be aware that despite its type and name, the <i>.d_off</i> field is seldom any kind of directory offset on modern filesystems. Applications should treat this field as an opaque value, making no assumptions about its contents; see also <b><a href="/docs/linux/man/3-telldir/">telldir</a></b>(3).</dd> 
<dt><i>.d_reclen</i></dt> 
<dd>This is the size (in bytes) of the returned record. This may not match the size of the structure definition shown above; see VERSIONS.</dd> 
<dt><i>.d_type</i></dt> 
<dd>This field contains a value indicating the file type, making it possible to avoid the expense of calling <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) if further actions depend on the type of the file.</dd>
<dd>When a suitable feature test macro is defined (<b>_DEFAULT_SOURCE</b> since glibc 2.19, or <b>_BSD_SOURCE</b> on glibc 2.19 and earlier), glibc defines the following macro constants for the value returned in <i>.d_type</i>:</dd></dl> <dl> 
<dt><b>DT_BLK</b></dt> 
<dd>This is a block device.</dd> 
<dt><b>DT_CHR</b></dt> 
<dd>This is a character device.</dd> 
<dt><b>DT_DIR</b></dt> 
<dd>This is a directory.</dd> 
<dt><b>DT_FIFO</b></dt> 
<dd>This is a named pipe (FIFO).</dd> 
<dt><b>DT_LNK</b></dt> 
<dd>This is a symbolic link.</dd> 
<dt><b>DT_REG</b></dt> 
<dd>This is a regular file.</dd> 
<dt><b>DT_SOCK</b></dt> 
<dd>This is a UNIX domain socket.</dd> 
<dt><b>DT_UNKNOWN</b></dt> 
<dd>The file type could not be determined.</dd>
<dd>Currently, only some filesystems (among them: Btrfs, ext2, ext3, and ext4) have full support for returning the file type in <i>.d_type</i>. All applications must properly handle a return of <b>DT_UNKNOWN</b>.</dd></dl>
<dl> 
<dt><i>.d_name</i></dt> 
<dd>This field contains the null terminated filename; see VERSIONS.</dd>
</dl>
<p>The data returned by <b>readdir</b>() may be overwritten by subsequent calls to <b>readdir</b>() for the same directory stream.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>readdir</b>() returns a pointer to a <i>dirent</i> structure. (This structure may be statically allocated; do not attempt to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) it.)</p>
<p>If the end of the directory stream is reached, NULL is returned and <i>errno</i> is not changed. If an error occurs, NULL is returned and <i>errno</i> is set to indicate the error. To distinguish end of stream from an error, set <i>errno</i> to zero before calling <b>readdir</b>() and then check the value of <i>errno</i> if NULL is returned.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>Invalid directory stream descriptor <i>dirp</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>readdir ()</td> <td>Thread safety</td> <td>MT-Unsafe race:dirstream</td> </tr>
</table>
<p>In the current POSIX.1 specification (POSIX.1-2008), <b>readdir</b>() is not required to be thread-safe. However, in modern implementations (including the glibc implementation), concurrent calls to <b>readdir</b>() that specify different directory streams are thread-safe. In cases where multiple threads must read from the same directory stream, using <b>readdir</b>() with external synchronization is still preferable to the use of the deprecated <b><a href="/docs/linux/man/3-readdir_r/">readdir_r</a></b>(3) function. It is expected that a future version of POSIX.1 will require that <b>readdir</b>() be thread-safe when concurrently employed on different directory streams.</p> <h2>VERSIONS</h2>
<p>Only the fields <i>.d_name</i> and (as an XSI extension) <i>.d_ino</i> are specified in POSIX.1. Other than Linux, the <i>.d_type</i> field is available mainly only on BSD systems. The remaining fields are available on many, but not all systems. Under glibc, programs can check for the availability of the fields not defined in POSIX.1 by testing whether the macros <b>_DIRENT_HAVE_D_NAMLEN</b>, <b>_DIRENT_HAVE_D_RECLEN</b>, <b>_DIRENT_HAVE_D_OFF</b>, or <b>_DIRENT_HAVE_D_TYPE</b> are defined.</p> <h3>The <i>.d_name</i> field</h3>
<p>The <i>dirent</i> structure definition shown above is taken from the glibc headers, and shows the <i>.d_name</i> field with a fixed size.</p>
<p><i>Warning</i>: applications should avoid any dependence on the size of the <i>.d_name</i> field. POSIX defines it as <i>char d_name[]</i>, a character array of unspecified size, with at most <b>NAME_MAX</b> characters preceding the terminating null byte ('\0').</p>
<p>POSIX.1 explicitly notes that this field should not be used as an lvalue. The standard also notes that the use of <i>sizeof(.d_name)</i> is incorrect; use <i>strlen(.d_name)</i> instead. (On some systems, this field is defined as <i>char d_name[1]</i>!) By implication, the use <i>sizeof(struct dirent)</i> to capture the size of the record including the size of <i>.d_name</i> is also incorrect.</p>
<p>Note that while the call</p>

<pre>fpathconf(fd, _PC_NAME_MAX)
</pre><p>returns the value 255 for most filesystems, on some filesystems (e.g., CIFS, Windows SMB servers), the null-terminated filename that is (correctly) returned in <i>.d_name</i> can actually exceed this size. In such cases, the <i>.d_reclen</i> field will contain a value that exceeds the size of the glibc <i>dirent</i> structure shown above.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>NOTES</h2>
<p>A directory stream is opened using <b>opendir</b>(3).</p>
<p>The order in which filenames are read by successive calls to <b>readdir</b>() depends on the filesystem implementation; it is unlikely that the names will be sorted in any fashion.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getdents/">getdents</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/3-closedir/">closedir</a></b>(3), <b><a href="/docs/linux/man/3-dirfd/">dirfd</a></b>(3), <b><a href="/docs/linux/man/3-ftw/">ftw</a></b>(3), <b>offsetof</b>(3), <b>opendir</b>(3), <b><a href="/docs/linux/man/3-readdir_r/">readdir_r</a></b>(3), <b><a href="/docs/linux/man/3-rewinddir/">rewinddir</a></b>(3), <b><a href="/docs/linux/man/3-scandir/">scandir</a></b>(3), <b><a href="/docs/linux/man/3-seekdir/">seekdir</a></b>(3), <b><a href="/docs/linux/man/3-telldir/">telldir</a></b>(3)</p>
