---
title: "xdf_read(3)"
name: "xdf_read"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_read/"
description: "xdf_read – Read samples from a xDF file"
---

<p>xdf_read – Read samples from a xDF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_read(struct xdf* xdf, unsigned int ns, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_read</b>() reads <i>ns</i> samples from the xDF file referenced by <i>xdf</i>. This file should have been opened with mode <b>XDF_READ</b> and <b>xdf_prepare_arrays</b>(3) should have been successfully called on it. <b>xdf_read</b>() will fail otherwise).</p>
<p>The data to be read will be transferred into arrays specified by pointers provided in the variable list of arguments of the function. The function expects the same number of arrays as specified by previous call to <b>xdf_define_arrays</b>(3). The internal organisation of the data in the arrays should have been specified previously with calls to <b>xdf_set_chconf</b>(3).</p>
<p>In addition, it is important to note that none of the arrays should overlap.</p> <h2>RETURN VALUE</h2>
<p>The function returns the number of the samples successfully read from the xDF file in case of success. The number of samples read can be smaller than the number requested in the end of the file is reached. In case of error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i> is NULL</dd> 
<dt><b>EPERM</b></dt> 
<dd>No successfull call to <b>xdf_prepare_transfer</b>(3) have been done on <i>xdf</i> or it has been opened using the mode <b>XDF_WRITE</b>.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal before any data was written; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EIO</b></dt> 
<dd>A low-level I/O error occurred while reading from the inode.</dd> 
<dt><b>ESTALE</b></dt> 
<dd>Stale file handle. This error can occur for NFS and for other file systems</dd>
</dl> <h2>EXAMPLE</h2> <pre><b></b>
<b>/* Assume xdf references a xDF file opened for reading whose</b>
<b>channels source their data in 2 arrays of float whose strides</b>
<b>are the length of respectively 4 and 6 float values,</b>
<b>i.e. 16 and 24 bytes (in most platforms)*/</b>
<b>#define NS    3</b>
<b>float array1[NS][4], array2[NS][6];</b>
<b>unsigned int strides = {4*sizeof(float), 6*sizeof(float)};</b>
<b>unsigned int i;</b>
<b>xdf_define_arrays(xdf, 2, strides);</b>
<b>if (xdf_prepare_transfer(xdf))</b>
<b>	return 1;</b>
<b>for (i=0; i&lt;45; i+=NS) {</b>
<b>	/* Write the values to the file */</b>
<b>        if (xdf_write(xdf, NS, array1, array2))</b>
<b>		return 1;</b>
<b>	/* Use the values contained in array1 and array2*/</b>
<b>	...</b>
<b>}</b>
<b>xdf_close(xdf);</b>
<b></b></pre>  <h2>SEE ALSO</h2>
<p><b>xdf_set_chconf</b>(3), <b>xdf_define_arrays</b>(3), <b>xdf_prepare_transfer</b>(3)</p>
