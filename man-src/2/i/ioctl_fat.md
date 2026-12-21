---

title: "ioctl_fat(2)"
name: "ioctl_fat"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_fat/"
description: "ioctl_fat – manipulating the FAT filesystem"
---

<p>ioctl_fat – manipulating the FAT filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, unsigned long op, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) system call can be used to read and write metadata of FAT filesystems that are not accessible using other system calls. The following <i>op</i> values are available.</p> <h3>Reading and setting file attributes</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-fat_ioctl_get_attributes/">FAT_IOCTL_GET_ATTRIBUTES</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-fat_ioctl_set_attributes/">FAT_IOCTL_SET_ATTRIBUTES</a></b>(2const)</dt> 

</dl> <h3>Reading the volume ID</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-fat_ioctl_get_volume_id/">FAT_IOCTL_GET_VOLUME_ID</a></b>(2const)</dt> 

</dl> <h3>Reading short filenames of a directory</h3>
<dl> 
<dt><b>VFAT_IOCTL_READDIR_BOTH</b>(2const)</dt> 
 
<dt><b>VFAT_IOCTL_READDIR_SHORT</b>(2const)</dt> 

</dl> <h2>RETURN VALUE</h2>
<p>On success, a nonnegative value is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOTTY</b></dt> 
<dd>The file descriptor <i>fd</i> does not refer to an object in a FAT filesystem.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
