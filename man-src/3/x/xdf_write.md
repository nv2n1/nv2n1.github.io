---
title: "xdf_write(3)"
name: "xdf_write"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_write/"
description: "xdf_write – Write samples to a xDF file"
---

<p>xdf_write – Write samples to a xDF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
ssize_t xdf_write(struct xdf* xdf, size_t ns, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_write</b>() writes <i>ns</i> samples to the xDF file referenced by <i>xdf</i>. This file should have been opened with mode <b>XDF_WRITE</b> and <b>xdf_prepare_arrays</b>(3) should have been successfully called on it. <b>xdf_write</b>() will fail otherwise).</p>
<p>The data to be added should be contained in arrays specified by pointers provided in the variable list of arguments of the function. The function expects the same number of arrays as specified by previous call to <b>xdf_define_arrays</b>(3). The internal organisation of the data in the arrays should have been specified previously with calls to <b>xdf_set_chconf</b>(3).</p>
<p>In addition, it is important to note that none of the arrays should overlap.</p> <h2>RETURN VALUE</h2>
<p>The function returns the number of the samples successfully added to the xDF file in case of success. Otherwise -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i> is NULL</dd> 
<dt><b>EPERM</b></dt> 
<dd>No successfull call to <b>xdf_prepare_transfer</b>(3) have been done on <i>xdf</i> or it has been opened using the mode <b>XDF_READ</b>.</dd> 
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
</dl> <h2>PERFORMANCE CONSIDERATION</h2>
<p>By design of the library, a call to <b>xdf_write</b>() is &quot;almost&quot; ensured to be executed in a linear time, i.e. given a fixed configuration of an xDF file, for the same number of samples to be passed, a call <b>xdf_write</b> will almost take always the same time to complete. This time increases linearly with the number of samples. This insurance is particularly useful for realtime processing of data, since storing the data will impact the main loop in a predictible way.</p>
<p>This is achieved by double buffering the data for writing. A front and a back buffer are available: the front buffer is filled with the incoming data, and swapped with the back buffer when full. This swap signals a background thread to convert, reorganise, scale and save to the disk the data contained in the full buffer making it afterwards available for the next swap.</p>
<p>This approach ensures a linear calltime of <b>xdf_write</b>() <i>providing</i> that I/O subsystem is not saturated neither all processing units (cores or processors), i.e. the application is neither I/O bound nor CPU bound.</p> <h2>DATA SAFETY</h2>
<p>The library makes sure that data written to xDF files are safely stored on stable storage on a regular basis but because of double buffering, there is a risk to loose data in case of problem. However, the design of the <b>xdf_write</b>() <i>ensures</i> that if a problem occurs (no more disk space, power supply cut), <i>at most</i> two records of data plus the size of the chunks of data supplied to the function will be lost.</p>
<p>As an example, assuming you record a xDF file at 256Hz using records of 256 samples and you feed <b>xdf_write</b>() with chunks of 8 samples, you are ensured to receive notification of failure after at most 520 samples corresponding to a lose of at most a little more than 2s of data in case of problems.</p> <h2>EXAMPLE</h2> <pre><b></b>
<b>/* Assume xdf references a xDF file opened for writing whose</b>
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
<b>	/* Update the values contained in array1 and array2*/</b>
<b>	...</b>
<b>	/* Write the values to the file */</b>
<b>        if (xdf_write(xdf, NS, array1, array2))</b>
<b>		return 1;</b>
<b>}</b>
<b>xdf_close(xdf);</b>
<b></b></pre>  <h2>SEE ALSO</h2>
<p><b>xdf_set_chconf</b>(3), <b>xdf_define_arrays</b>(3), <b>xdf_prepare_transfer</b>(3)</p>
