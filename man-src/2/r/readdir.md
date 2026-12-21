---

title: "readdir(2)"
name: "readdir"
section: "2"
letter: "r"
url: "/docs/linux/man/2-readdir/"
description: "readdir – read directory entry"
---

<p>readdir – read directory entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_readdir, unsigned int fd,
            struct old_linux_dirent *dirp, unsigned int count);</code></pre><p>Note: There is no definition of struct old_linux_dirent; see VERSIONS.</p><h2>DESCRIPTION</h2>
<p>This is not the function you are interested in. Look at <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) for the POSIX conforming C library interface. This page documents the bare kernel system call interface, which is superseded by <b><a href="/docs/linux/man/2-getdents/">getdents</a></b>(2).</p>
<p><b>readdir</b>() reads one <i>old_linux_dirent</i> structure from the directory referred to by the file descriptor <i>fd</i> into the buffer pointed to by <i>dirp</i>. The argument <i>count</i> is ignored; at most one <i>old_linux_dirent</i> structure is read.</p>
<p>The <i>old_linux_dirent</i> structure is declared (privately in Linux kernel file <b>fs/readdir.c</b>) as follows:</p>

<pre>struct old_linux_dirent {
    unsigned long d_ino;     /* inode number */
    unsigned long d_offset;  /* offset to this <i>old_linux_dirent</i> */
    unsigned short d_namlen; /* length of this <i>d_name</i> */
    char  d_name[1];         /* filename (null-terminated) */
}
</pre><p><i>d_ino</i> is an inode number. <i>d_offset</i> is the distance from the start of the directory to this <i>old_linux_dirent</i>. <i>d_reclen</i> is the size of <i>d_name</i>, not counting the terminating null byte ('\0'). <i>d_name</i> is a null-terminated filename.</p> <h2>RETURN VALUE</h2>
<p>On success, 1 is returned. On end of directory, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>Invalid file descriptor <i>fd</i>.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Argument points outside the calling process's address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Result buffer is too small.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>No such directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>File descriptor does not refer to a directory.</dd>
</dl> <h2>VERSIONS</h2>
<p>You will need to define the <i>old_linux_dirent</i> structure yourself. However, probably you should use <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) instead.</p>
<p>This system call does not exist on x86-64.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getdents/">getdents</a></b>(2), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3)</p>
