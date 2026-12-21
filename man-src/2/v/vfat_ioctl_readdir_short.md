---
title: "VFAT_IOCTL_READDIR_SHORT(2)"
name: "vfat_ioctl_readdir_short"
section: "2"
letter: "v"
url: "/docs/linux/man/2-vfat_ioctl_readdir_short/"
description: "VFAT_IOCTL_READDIR_BOTH, VFAT_IOCTL_READDIR_SHORT – read filenames of a directory in a FAT filesystem"
---

<p>VFAT_IOCTL_READDIR_BOTH, VFAT_IOCTL_READDIR_SHORT – read filenames of a directory in a FAT filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/msdos_fs.h&gt;  /* Definition of VFAT_* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, VFAT_IOCTL_READDIR_BOTH,
          struct __fat_dirent entry[2]);
int ioctl(int fd, VFAT_IOCTL_READDIR_SHORT,
          struct __fat_dirent entry[2]);</code></pre><h2>DESCRIPTION</h2>
<p>A file or directory on a FAT filesystem always has a short filename consisting of up to 8 capital letters, optionally followed by a period and up to 3 capital letters for the file extension. If the actual filename does not fit into this scheme, it is stored as a long filename of up to 255 UTF-16 characters.</p>
<p>The short filenames in a directory can be read with <b>VFAT_IOCTL_READDIR_SHORT</b>. <b>VFAT_IOCTL_READDIR_BOTH</b> reads both the short and the long filenames.</p>
<p>The <i>fd</i> argument must be a file descriptor for a directory. It is sufficient to create the file descriptor by calling <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with the <b>O_RDONLY</b> flag. The file descriptor can be used only once to iterate over the directory entries by calling <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) repeatedly.</p>
<p>The <i>entry</i> argument is a two-element array of the following structures:</p>

<pre>struct __fat_dirent {
    long            d_ino;
    __kernel_off_t  d_off;
    uint32_t short  d_reclen;
    char            d_name[256];
};
</pre><p>The first entry in the array is for the short filename. The second entry is for the long filename.</p>
<p>The <i>d_ino</i> and <i>d_off</i> fields are filled only for long filenames. The <i>d_ino</i> field holds the inode number of the directory. The <i>d_off</i> field holds the offset of the file entry in the directory. As these values are not available for short filenames, the user code should simply ignore them.</p>
<p>The field <i>d_reclen</i> contains the length of the filename in the field <i>d_name</i>. To keep backward compatibility, a length of 0 for the short filename signals that the end of the directory has been reached. However, the preferred method for detecting the end of the directory is to test the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) return value. If no long filename exists, field <i>d_reclen</i> is set to 0 and <i>d_name</i> is a character string of length 0 for the long filename.</p> <h2>RETURN VALUE</h2>
<p>A return value of 1 signals that a new directory entry has been read and a return value of 0 signals that the end of the directory has been reached.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd><i>fd</i> refers to a removed, but still open directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>fd</i> does not refer to a directory.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.0.</p> <h2>EXAMPLES</h2>
<p>The following program demonstrates the use of <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) to list a directory.</p>
<p>The following was recorded when applying the program to the directory <i>/mnt/user</i>:</p>

<pre>$<b> ./fat_dir /mnt/user</b>;
. -&gt; ''
.. -&gt; ''
ALONGF~1.TXT -&gt; 'a long filename.txt'
UPPER.TXT -&gt; ''
LOWER.TXT -&gt; 'lower.txt'
</pre><h3>Program source</h3>
<pre>#include &lt;fcntl.h&gt;
#include &lt;linux/msdos_fs.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int                  fd;
    int                  ret;
    struct __fat_dirent  entry[2];
    if (argc != 2) {
        printf(&quot;Usage: %s DIRECTORY\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    /*
     * Open file descriptor for the directory.
     */
    fd = open(argv[1], O_RDONLY | O_DIRECTORY);
    if (fd == -1) {
        perror(&quot;open&quot;);
        exit(EXIT_FAILURE);
    }
    for (;;) {
        /*
         * Read next directory entry.
         */
        ret = ioctl(fd, VFAT_IOCTL_READDIR_BOTH, entry);
        /*
         * If an error occurs, the return value is -1.
         * If the end of the directory list has been reached,
         * the return value is 0.
         * For backward compatibility the end of the directory
         * list is also signaled by d_reclen == 0.
         */
        if (ret &lt; 1)
            break;
        /*
         * Write both the short name and the long name.
         */
        printf(&quot;%s -&gt; '%s'\n&quot;, entry[0].d_name, entry[1].d_name);
    }
    if (ret == -1) {
        perror(&quot;VFAT_IOCTL_READDIR_BOTH&quot;);
        exit(EXIT_FAILURE);
    }
    /*
     * Close the file descriptor.
     */
    close(fd);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_fat/">ioctl_fat</a></b>(2)</p>
