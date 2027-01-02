---
title: "xdf_close(3)"
name: "xdf_close"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_close/"
description: "xdf_close – Close a xDF file"
---

<p>xdf_close – Close a xDF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_close(struct xdf* xdf);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_close</b>() closes the xDF file referenced by the handle <i>xdf</i>. When the file is closed, if a record is not full, it will be completed by zeros. After a call to <b>xdf_close</b>(), <i>xdf</i> should not be used anymore even if the call fails since all resources associated will be freed anyways.</p> <h2>RETURN VALUE</h2>
<p>The function returns 0 in case of succes. Otherwise, -1 is returned and <i>errno</i> is set accordingly.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i> is NULL</dd> 
<dt><b>EFBIG</b></dt> 
<dd>An attempt was made to write a file that exceeds the implementation-defined maximum file size or the process's file size limit, or to write at a position past the maximum allowed offset.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal before any data was written; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EIO</b></dt> 
<dd>A low-level I/O error occurred while modifying the inode.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The device containing the xDF file has no room for the data.</dd> 
<dt><b>ESTALE</b></dt> 
<dd>Stale file handle. This error can occur for NFS and for other file systems  </dd>
</dl>
