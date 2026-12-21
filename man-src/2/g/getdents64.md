---

title: "getdents64(2)"
name: "getdents64"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getdents64/"
description: "getdents, getdents64 – get directory entries"
---

<p>getdents, getdents64 – get directory entries</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_getdents, unsigned int fd, struct linux_dirent *dirp,
             unsigned int count);
#define _GNU_SOURCE           /* See feature_test_macros(7) */
#include &lt;dirent.h&gt;
ssize_t getdents64(size_t count;
                   int fd, void dirp[count], size_t count);</code></pre><p>Note: glibc provides no wrapper for getdents(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><p>Note: There is no definition of struct linux_dirent in glibc; see NOTES.</p><h2>DESCRIPTION</h2>
<p>These are not the interfaces you are interested in. Look at <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) for the POSIX-conforming C library interface.</p> <h3>getdents()</h3>
<p>The system call <b>getdents</b>() reads several <i>linux_dirent</i> structures from the directory referred to by the open file descriptor <i>fd</i> into the buffer pointed to by <i>dirp</i>. The argument <i>count</i> specifies the size of that buffer.</p>
<p>The <i>linux_dirent</i> structure is declared as follows:</p>

<pre>struct linux_dirent {
    unsigned long  d_ino;     /* Inode number */
    unsigned long  d_off;     /* Not an offset; see below */
    unsigned short d_reclen;  /* Length of this <i>linux_dirent</i> */
    char           d_name[];  /* Filename (null-terminated) */
                      /* length is actually (d_reclen - 2 -
                         offsetof(struct linux_dirent, d_name)) */
    /*
    char           pad;       // Zero padding byte
    char           d_type;    // File type (only since Linux
                              // 2.6.4); offset is (d_reclen - 1)
    */
}
</pre><p><i>d_ino</i> is an inode number. <i>d_off</i> is a filesystem-specific value with no specific meaning to user space, though on older filesystems it used to be the distance from the start of the directory to the start of the next <i>linux_dirent</i>; see <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3). <i>d_reclen</i> is the size of this entire <i>linux_dirent</i>. <i>d_name</i> is a null-terminated filename.</p>
<p><i>d_type</i> is a byte at the end of the structure that indicates the file type. It contains one of the following values (defined in <i>&lt;dirent.h&gt;</i>):</p>
<dl> 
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
<dd>The file type is unknown.</dd>
</dl>
<p>The <i>d_type</i> field is implemented since Linux 2.6.4. It occupies a space that was previously a zero-filled padding byte in the <i>linux_dirent</i> structure. Thus, on kernels up to and including Linux 2.6.3, attempting to access this field always provides the value 0 (<b>DT_UNKNOWN</b>).</p>
<p>Currently, only some filesystems (among them: Btrfs, ext2, ext3, and ext4) have full support for returning the file type in <i>d_type</i>. All applications must properly handle a return of <b>DT_UNKNOWN</b>.</p> <h3>getdents64()</h3>
<p>The original Linux <b>getdents</b>() system call did not handle large filesystems and large file offsets. Consequently, Linux 2.4 added <b>getdents64</b>(), with wider types for the <i>d_ino</i> and <i>d_off</i> fields. In addition, <b>getdents64</b>() supports an explicit <i>d_type</i> field.</p>
<p>The <b>getdents64</b>() system call is like <b>getdents</b>(), except that its second argument is a pointer to a buffer containing structures of the following type:</p>

<pre>struct linux_dirent64 {
    ino64_t        d_ino;    /* 64-bit inode number */
    loff_t         d_off;    /* Not an offset; see getdents() */
    unsigned short d_reclen; /* Size of this dirent */
    unsigned char  d_type;   /* File type */
    char           d_name[]; /* Filename (null-terminated) */
};
</pre><h2>RETURN VALUE</h2>
<p>On success, the number of bytes read is returned. On end of directory, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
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
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>getdents</b>()</dt> 
<dd>SVr4.</dd> 
<dt><b>getdents64</b>()</dt> 
<dd>glibc 2.30.</dd>
</dl> <h2>NOTES</h2>
<p>glibc does not provide a wrapper for <b>getdents</b>(); call <b>getdents</b>() using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2). In that case you will need to define the <i>linux_dirent</i> structure yourself.</p>
<p>The <b>getdents64</b>() system call accepts an <b>unsigned int</b> argument <i>count</i> and assumes that <i>count</i> does not exceed <b>INT_MAX</b>. The glibc wrapper function sets <i>count</i> to <b>INT_MAX</b> if it exceeds <b>INT_MAX</b>. glibc defines a <i>dirent64</i> structure, which is similar to <i>linux_dirent64</i> but with a 256-byte <i>d_name</i>.</p>
<p>Probably, you want to use <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) instead of these system calls.</p>
<p>These calls supersede <b><a href="/docs/linux/man/2-readdir/">readdir</a></b>(2).</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>getdents</b>(). The following output shows an example of what we see when running this program on an ext2 directory:</p>

<pre>$<b> ./a.out /testfs/</b>
--------------- nread=120 ---------------
inode#    file type  d_reclen  d_off   d_name
       2  directory    16         12  .
       2  directory    16         24  ..
      11  directory    24         44  lost+found
      12  regular      16         56  a
  228929  directory    16         68  sub
   16353  directory    16         80  sub2
  130817  directory    16       4096  sub3
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;dirent.h&gt;     /* Defines DT_* constants */
#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/syscall.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
struct linux_dirent {
    unsigned long  d_ino;
    off_t          d_off;
    unsigned short d_reclen;
    char           d_name[];
};
#define BUF_SIZE 1024
int
main(int argc, char *argv[])
{
    int                  fd;
    char                 d_type;
    char                 buf[BUF_SIZE];
    long                 nread;
    struct linux_dirent  *d;
    fd = open(argc &gt; 1 ? argv[1] : &quot;.&quot;, O_RDONLY | O_DIRECTORY);
    if (fd == -1)
        err(EXIT_FAILURE, &quot;open&quot;);
    for (;;) {
        nread = syscall(SYS_getdents, fd, buf, BUF_SIZE);
        if (nread == -1)
            err(EXIT_FAILURE, &quot;getdents&quot;);
        if (nread == 0)
            break;
        printf(&quot;--------------- nread=%ld ---------------\n&quot;, nread);
        printf(&quot;inode#    file type  d_reclen  d_off   d_name\n&quot;);
        for (size_t bpos = 0; bpos &lt; nread;) {
            d = (struct linux_dirent *) (buf + bpos);
            printf(&quot;%8lu  &quot;, d-&gt;d_ino);
            d_type = *(buf + bpos + d-&gt;d_reclen - 1);
            printf(&quot;%-10s &quot;, (d_type == DT_REG) ?  &quot;regular&quot; :
                             (d_type == DT_DIR) ?  &quot;directory&quot; :
                             (d_type == DT_FIFO) ? &quot;FIFO&quot; :
                             (d_type == DT_SOCK) ? &quot;socket&quot; :
                             (d_type == DT_LNK) ?  &quot;symlink&quot; :
                             (d_type == DT_BLK) ?  &quot;block dev&quot; :
                             (d_type == DT_CHR) ?  &quot;char dev&quot; : &quot;???&quot;);
            printf(&quot;%4d %10jd  %s\n&quot;, d-&gt;d_reclen,
                   (intmax_t) d-&gt;d_off, d-&gt;d_name);
            bpos += d-&gt;d_reclen;
        }
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-readdir/">readdir</a></b>(2), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7)</p>
