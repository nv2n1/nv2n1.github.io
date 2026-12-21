---

title: "ustat(2)"
name: "ustat"
section: "2"
letter: "u"
url: "/docs/linux/man/2-ustat/"
description: "ustat – get filesystem statistics"
---

<p>ustat – get filesystem statistics</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;    /* libc[45] */
#include &lt;ustat.h&gt;     /* glibc2 */
[[deprecated]] int ustat(dev_t dev, struct ustat *ubuf);</code></pre><h2>DESCRIPTION</h2>
<p><b>ustat</b>() returns information about a mounted filesystem. <i>dev</i> is a device number identifying a device containing a mounted filesystem. <i>ubuf</i> is a pointer to a <i>ustat</i> structure that contains the following members:</p>

<pre>daddr_t f_tfree;      /* Total free blocks */
ino_t   f_tinode;     /* Number of free inodes */
char    f_fname[6];   /* Filsys name */
char    f_fpack[6];   /* Filsys pack name */
</pre><p>The last two fields, <i>f_fname</i> and <i>f_fpack</i>, are not implemented and will always be filled with null bytes ('\0').</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned and the <i>ustat</i> structure pointed to by <i>ubuf</i> will be filled in. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>ubuf</i> points outside of your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>dev</i> does not refer to a device containing a mounted filesystem.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The mounted filesystem referenced by <i>dev</i> does not support this operation, or any version of Linux before Linux 1.3.16.</dd>
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4. Removed in glibc 2.28.</p>
<p><b>ustat</b>() is deprecated and has been provided only for compatibility. All new programs should use <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2) instead.</p> <h3>HP-UX notes</h3>
<p>The HP-UX version of the <i>ustat</i> structure has an additional field, <i>f_blksize</i>, that is unknown elsewhere. HP-UX warns: For some filesystems, the number of free inodes does not change. Such filesystems will return -1 in the field <i>f_tinode</i>. For some filesystems, inodes are dynamically allocated. Such filesystems will return the current number of free inodes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2)</p>
