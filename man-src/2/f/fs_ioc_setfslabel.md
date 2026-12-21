---
title: "FS_IOC_SETFSLABEL(2)"
name: "fs_ioc_setfslabel"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fs_ioc_setfslabel/"
description: "FS_IOC_GETFSLABEL, FS_IOC_SETFSLABEL – get or set a filesystem label"
---

<p>FS_IOC_GETFSLABEL, FS_IOC_SETFSLABEL – get or set a filesystem label</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/fs.h&gt;  /* Definition of *FSLABEL* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, FS_IOC_GETFSLABEL, char label[FSLABEL_MAX]);
int ioctl(int fd, FS_IOC_SETFSLABEL, char label[FSLABEL_MAX]);</code></pre><h2>DESCRIPTION</h2>
<p>If a filesystem supports online label manipulation, these <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations can be used to get or set the filesystem label for the filesystem on which <i>fd</i> resides. The <b>FS_IOC_SETFSLABEL</b> operation requires privilege (<b>CAP_SYS_ADMIN</b>).</p> <h2>RETURN VALUE</h2>
<p>On success zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Possible errors include (but are not limited to) the following:</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>label</i> references an inaccessible memory area.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The specified label exceeds the maximum label length for the filesystem.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd>This can appear if the filesystem does not support online label manipulation.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process does not have sufficient permissions to set the label.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.18.</p>
<p>They were previously known as <b>BTRFS_IOC_GET_FSLABEL</b> and <b>BTRFS_IOC_SET_FSLABEL</b> and were private to Btrfs.</p> <h2>NOTES</h2>
<p>The maximum string length for this interface is <b>FSLABEL_MAX</b>, including the terminating null byte ('\0'). Filesystems have differing maximum label lengths, which may or may not include the terminating null. The string provided to <b>FS_IOC_SETFSLABEL</b> must always be null-terminated, and the string returned by <b>FS_IOC_GETFSLABEL</b> will always be null-terminated.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8)</p>
