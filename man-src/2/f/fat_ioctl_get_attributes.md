---
title: "FAT_IOCTL_GET_ATTRIBUTES(2)"
name: "fat_ioctl_get_attributes"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fat_ioctl_get_attributes/"
description: "FAT_IOCTL_GET_ATTRIBUTES, FAT_IOCTL_SET_ATTRIBUTES – get and set file attributes in a FAT filesystem"
---

<p>FAT_IOCTL_GET_ATTRIBUTES, FAT_IOCTL_SET_ATTRIBUTES – get and set file attributes in a FAT filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/msdos_fs.h&gt;  /* Definition of FAT_* and
                                ATTR_* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, FAT_IOCTL_GET_ATTRIBUTES, uint32_t *attr);
int ioctl(int fd, FAT_IOCTL_SET_ATTRIBUTES, uint32_t *attr);</code></pre><h2>DESCRIPTION</h2>
<p>Files and directories in the FAT filesystem possess an attribute bit mask that can be read with <b>FAT_IOCTL_GET_ATTRIBUTES</b> and written with <b>FAT_IOCTL_SET_ATTRIBUTES</b>.</p>
<p>The <i>fd</i> argument contains a file descriptor for a file or directory. It is sufficient to create the file descriptor by calling <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with the <b>O_RDONLY</b> flag.</p>
<p>The <i>attr</i> argument contains a pointer to a bit mask. The bits of the bit mask are:</p>
<dl> 
<dt><b>ATTR_RO</b></dt> 
<dd>This bit specifies that the file or directory is read-only.</dd> 
<dt><b>ATTR_HIDDEN</b></dt> 
<dd>This bit specifies that the file or directory is hidden.</dd> 
<dt><b>ATTR_SYS</b></dt> 
<dd>This bit specifies that the file is a system file.</dd> 
<dt><b>ATTR_VOLUME</b></dt> 
<dd>This bit specifies that the file is a volume label. This attribute is read-only.</dd> 
<dt><b>ATTR_DIR</b></dt> 
<dd>This bit specifies that this is a directory. This attribute is read-only.</dd> 
<dt><b>ATTR_ARCH</b></dt> 
<dd>This bit indicates that this file or directory should be archived. It is set when a file is created or modified. It is reset by an archiving system.</dd>
</dl>
<p>The zero value <b>ATTR_NONE</b> can be used to indicate that no attribute bit is set.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.12.</p> <h2>EXAMPLES</h2>
<p>The following program demonstrates the usage of <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) to manipulate file attributes. The program reads and displays the archive attribute of a file. After inverting the value of the attribute, the program reads and displays the attribute again.</p>
<p>The following was recorded when applying the program for the file <i>/mnt/user/foo</i>:</p>

<pre># ./toggle_fat_archive_flag /mnt/user/foo
Archive flag is set
Toggling archive flag
Archive flag is not set
</pre><h3>Program source (toggle_fat_archive_flag.c)</h3>

<pre>#include &lt;fcntl.h&gt;
#include &lt;linux/msdos_fs.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;unistd.h&gt;
/*
 * Read file attributes of a file on a FAT filesystem.
 * Output the state of the archive flag.
 */
static uint32_t
readattr(int fd)
{
    int       ret;
    uint32_t  attr;
    ret = ioctl(fd, FAT_IOCTL_GET_ATTRIBUTES, &amp;attr);
    if (ret == -1) {
        perror(&quot;ioctl&quot;);
        exit(EXIT_FAILURE);
    }
    if (attr &amp; ATTR_ARCH)
        printf(&quot;Archive flag is set\n&quot;);
    else
        printf(&quot;Archive flag is not set\n&quot;);
    return attr;
}
int
main(int argc, char *argv[])
{
    int       fd;
    int       ret;
    uint32_t  attr;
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
     * Read and display the FAT file attributes.
     */
    attr = readattr(fd);
    /*
     * Invert archive attribute.
     */
    printf(&quot;Toggling archive flag\n&quot;);
    attr ^= ATTR_ARCH;
    /*
     * Write the changed FAT file attributes.
     */
    ret = ioctl(fd, FAT_IOCTL_SET_ATTRIBUTES, &amp;attr);
    if (ret == -1) {
        perror(&quot;ioctl&quot;);
        exit(EXIT_FAILURE);
    }
    /*
     * Read and display the FAT file attributes.
     */
    readattr(fd);
    close(fd);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_fat/">ioctl_fat</a></b>(2)</p>
