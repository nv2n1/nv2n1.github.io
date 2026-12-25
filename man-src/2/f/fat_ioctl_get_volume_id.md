---
title: "FAT_IOCTL_GET_VOLUME_ID(2)"
name: "fat_ioctl_get_volume_id"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fat_ioctl_get_volume_id/"
description: "FAT_IOCTL_GET_VOLUME_ID – read the volume ID in a FAT filesystem"
---

<p>FAT_IOCTL_GET_VOLUME_ID – read the volume ID in a FAT filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/msdos_fs.h&gt;  /* Definition of FAT_* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, FAT_IOCTL_GET_VOLUME_ID, uint32_t *id);</code></pre><h2>DESCRIPTION</h2>
<p>FAT filesystems are identified by a volume ID. The volume ID can be read with <b>FAT_IOCTL_GET_VOLUME_ID</b>.</p>
<p>The <i>fd</i> argument can be a file descriptor for any file or directory of the filesystem. It is sufficient to create the file descriptor by calling <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with the <b>O_RDONLY</b> flag.</p>
<p>The <i>id</i> argument is a pointer to the field that will be filled with the volume ID. Typically the volume ID is displayed to the user as a group of two 16-bit fields:</p>

<pre>printf(&quot;Volume ID %04x-%04x\n&quot;, id &gt;&gt; 16, id &amp; 0xFFFF);
</pre><h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.11.</p> <h2>EXAMPLES</h2>
<p>The following program demonstrates the use of <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) to display the volume ID of a FAT filesystem.</p>
<p>The following output was recorded when applying the program for directory <i>/mnt/user</i>:</p>

<pre>$ ./display_fat_volume_id /mnt/user
Volume ID 6443-6241
</pre><h3>Program source (display_fat_volume_id.c)</h3>

<pre>#include &lt;fcntl.h&gt;
#include &lt;linux/msdos_fs.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int       fd;
    int       ret;
    uint32_t  id;
    if (argc != 2) {
        printf(&quot;Usage: %s FILENAME\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    fd = open(argv[1], O_RDONLY);
    if (fd == -1) {
        perror(&quot;open&quot;);
        exit(EXIT_FAILURE);
    }
    /*
     * Read volume ID.
     */
    ret = ioctl(fd, FAT_IOCTL_GET_VOLUME_ID, &amp;id);
    if (ret == -1) {
        perror(&quot;ioctl&quot;);
        exit(EXIT_FAILURE);
    }
    /*
     * Format the output as two groups of 16 bits each.
     */
    printf(&quot;Volume ID %04x-%04x\n&quot;, id &gt;&gt; 16, id &amp; 0xFFFF);
    close(fd);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_fat/">ioctl_fat</a></b>(2)</p>
