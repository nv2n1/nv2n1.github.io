---
title: "xdf_seek(3)"
name: "xdf_seek"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_seek/"
description: "xdf_seek – move the sample pointer of a xDF file"
---

<p>xdf_seek – move the sample pointer of a xDF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
off_t xdf_seek(struct xdf* xdf, off_t offset, int whence);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_seek</b>() repositions the current sample pointer according to the couple (<i>offset</i>,<i>whence</i>) where <i>whence</i> can be:</p>
<dl> 
<dt><b>SEEK_SET</b></dt> 
<dd>The offset is set to <i>offset</i> bytes.</dd> 
<dt><b>SEEK_CUR</b></dt> 
<dd>The offset is set to its current location plus <i>offset</i> bytes.</dd> 
<dt><b>SEEK_END</b></dt> 
<dd>The offset is set to the size of the file plus <i>offset</i> bytes.</dd>
</dl>
<p>The file referenced by <i>xdf</i> should have been opened with mode <b>XDF_READ</b> and <b>xdf_prepare_arrays</b>(3) should have been successfully called on it.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>xdf_seek</b>() returns the resulting offset location as measured in number of samples from the beginning of the recording. Otherwise, a value of -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i> is NULL or <i>whence</i> is none of the allowed values.</dd> 
<dt><b>EPERM</b></dt> 
<dd>No successfull call to <b>xdf_prepare_transfer</b>(3) have been done on <i>xdf</i> or it has been opened using the mode <b>XDF_WRITE</b>.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The requested offset is out of the range of the recording.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal before any data was read; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EIO</b></dt> 
<dd>A low-level I/O error occurred while reading from the inode.</dd> 
<dt><b>ESTALE</b></dt> 
<dd>Stale file handle. This error can occur for NFS and for other file systems</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_define_arrays</b>(3), <b>xdf_prepare_transfer</b>(3)</p>
