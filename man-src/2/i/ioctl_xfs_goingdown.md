---
title: "ioctl_xfs_goingdown(2)"
name: "ioctl_xfs_goingdown"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_goingdown/"
description: "ioctl_xfs_goingdown – shut down an XFS filesystem"
---

<p>ioctl_xfs_goingdown – shut down an XFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_GOINGDOWN, uint32_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>Shuts down a live XFS filesystem. This is a software initiated hard shutdown and should be avoided whenever possible. After this call completes, the filesystem ill be totally unusable until the filesystem has been unmounted and remounted.</p>

<p><i>flags</i> can be one of the following:</p> <dl> 
<dt><b>XFS_FSOP_GOING_FLAGS_DEFAULT</b></dt> 
<dd>Flush all dirty data and metadata to disk, flush pending transactions to the log, and shut down.</dd> 
<dt><b>XFS_FSOP_GOING_FLAGS_LOGFLUSH</b></dt> 
<dd>Flush all pending metadata transactions to the log and shut down, leaving all dirty data unwritten.</dd> 
<dt><b>XFS_FSOP_GOING_FLAGS_NOLOGFLUSH</b></dt> 
<dd>Shut down immediately, without writing pending transactions or dirty data to disk.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EFSBADCRC</b></dt> 
<dd>Metadata checksum validation failed while performing the query.</dd> 
<dt><b>EFSCORRUPTED</b></dt> 
<dd>Metadata corruption was encountered while performing the query.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error was encountered while performing the query.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Caller did not have permission to shut down the filesystem.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
