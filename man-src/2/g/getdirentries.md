---
title: "getdirentries(2)"
name: "getdirentries"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getdirentries/"
description: "getdirentries, getdents – get directory entries in a file system independent format"
---

<p><code>getdirentries</code>, <code>getdents</code> – get directory entries in a file system independent format</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;dirent.h&gt;
ssize_t
getdirentries(int fd, char *buf, size_t nbytes, off_t *basep);
ssize_t
getdents(int fd, char *buf, size_t nbytes);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getdirentries</code>() and <code>getdents</code>() system calls read directory entries from the directory referenced by the file descriptor <var>fd</var> into the buffer pointed to by <var>buf</var>, in a file system independent format. Up to <var>nbytes</var> of data will be transferred. The <var>nbytes</var> argument must be greater than or equal to the block size associated with the file, see <a href="/docs/linux/man/2-stat/">stat</a>(2). Some file systems may not support these system calls with buffers smaller than this size.</p>
<p>The data in the buffer is a series of <var>dirent</var> structures each containing the following entries:</p> <pre>ino_t	d_fileno;
off_t	d_off;
uint16_t	d_reclen;
uint8_t	d_type;
uint16_t	d_namlen;
char	d_name[MAXNAMLEN + 1];	/* see below */</pre> <p>The <var>d_fileno</var> entry is a number which is unique for each distinct file in the file system. Files that are linked by hard links (see <a href="/docs/linux/man/2-link/">link</a>(2)) have the same <var>d_fileno</var>. The <var>d_off</var> field returns a cookie which can be used with <a href="/docs/linux/man/2-lseek/">lseek</a>(2) to position the directory descriptor to the next entry. The <var>d_reclen</var> entry is the length, in bytes, of the directory record. The <var>d_type</var> entry is the type of the file pointed to by the directory record. The file type values are defined in <var>&lt;sys/dirent.h&gt;</var>. The <var>d_name</var> entry contains a null terminated file name. The <var>d_namlen</var> entry specifies the length of the file name excluding the null byte. Thus the actual size of <var>d_name</var> may vary from 1 to <code>MAXNAMLEN</code> + 1.</p>
<p>Entries may be separated by extra space. The <var>d_reclen</var> entry may be used as an offset from the start of a <var>dirent</var> structure to the next structure, if any.</p>
<p>The actual number of bytes transferred is returned. The current position pointer associated with <var>fd</var> is set to point to the next block of entries. The pointer may not advance by the number of bytes returned by <code>getdirentries</code>() or <code>getdents</code>(). A value of zero is returned when the end of the directory has been reached.</p>
<p>If the <var>basep</var> pointer value is non-NULL , the <code>getdirentries</code>() system call writes the position of the block read into the location pointed to by <var>basep</var>. Alternatively, the current position pointer may be set and retrieved by <a href="/docs/linux/man/2-lseek/">lseek</a>(2). The current position pointer should only be set to a value returned by <a href="/docs/linux/man/2-lseek/">lseek</a>(2), a value returned in the location pointed to by <var>basep</var> (<code>getdirentries</code>() only), a value returned in the <var>d_off</var> field, or zero.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>The <var>d_off</var> field is being used as a cookie to readdir for nfs servers. These cookies can be cached and allow to read directory entries at a specific offset on demand.</p> <h2>RETURN VALUES</h2>
<p>If successful, the number of bytes actually transferred is returned. Otherwise, -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>getdirentries</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid file descriptor open for reading.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>Either <var>buf</var> or non-NULL <var>basep</var> point outside the allocated address space.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The file referenced by <var>fd</var> is not a directory, or <var>nbytes</var> is too small for returning a directory entry or block of entries, or the current position pointer is invalid.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-lseek/">lseek</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2)</p> <h2>HISTORY</h2>
<p>The <code>getdirentries</code>() system call first appeared in 4.4BSD. The <code>getdents</code>() system call first appeared in FreeBSD 3.0.</p>
