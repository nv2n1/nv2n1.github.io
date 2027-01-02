---
title: "xdf_prepare_transfer(3)"
name: "xdf_prepare_transfer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_prepare_transfer/"
description: "xdf_prepare_transfer – Setup the internals of the xDF file to be ready to receive or send data."
---

<p>xdf_prepare_transfer – Setup the internals of the xDF file to be ready to receive or send data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_prepare_transfer(struct xdf* xdf);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_prepare_transfer</b>() set up the internal structures of the xDF file referenced by <i>xdf</i> to be ready to receive or send data. After a successful call to it, you can call <b>xdf_write</b>(3) or <b>xdf_read</b>(3) depending of the mode of the xDF file.</p>
<p>Since this function prepares the transfer, no call to any function which configures it will be allowed anymore after <b>xdf_define_arrays</b>(3) succeed. In particular, <b>xdf_set_conf</b>(3), <b>xdf_setchconf</b>(3) and <b>xdf_define_arrays</b>(3) will fail afterwards.</p>
<p>In case of failure due to I/O (file to big, connection to file system lost...), the best procedure is to close the file since the underlying file will be in a undertermined stated.</p> <h2>RETURN VALUE</h2>
<p><b>xdf_define_arrays</b>() returns 0 in case of success. Otherwise -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i> is NULL.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The system is unable to allocate memory resources.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>An attempt was made to write a file that exceeds the implementation-defined maximum file size or the process's file size limit, or to write at a position past the maximum allowed offset.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal before any data was written; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EIO</b></dt> 
<dd>A low-level I/O error occurred while modifying the inode.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The device containing the xDF file has no room for the data.</dd> 
<dt><b>ESTALE</b></dt> 
<dd>Stale file handle. This error can occur for NFS and for other file systems</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_define_arrays</b>(3), <b>xdf_set_conf</b>(3), <b>xdf_set_chconf</b>(3), <b>xdf_read</b>(3), <b>xdf_write</b>(3)</p>
