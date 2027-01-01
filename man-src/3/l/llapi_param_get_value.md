---
title: "llapi_param_get_value(3)"
name: "llapi_param_get_value"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_param_get_value/"
description: "llapi_param_get_value – read parameter files for Lustre to a buffer"
---

<p>llapi_param_get_value – read parameter files for Lustre to a buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_param_get_value(const char *path, char **buf, size_t *buflen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_param_get_value()</b> function reads the contents of files in procfs, sysfs, etc. into a buffer. If the buffer is preallocated, it will have a fixed size. If the buffer is not preallocated, it will be automatically sized to fit the contents of the file. There is also an option to query the size of a file.</p>
<p>The behavior of <b>llapi_param_get_value()</b> depends on the value of <i>buf</i>. If <i>buf</i> is NULL, then the contents of <i>path</i> will not be saved into <i>*buf</i>, but the number of bytes needed to hold the file will be stored in <i>buflen</i>. This size will include the space needed for the NUL terminating byte. However, the size of the file can change because it is dynamically generated. This means that it's possible for the file size to increase which will cause the value stored in <i>buflen</i> to still not be large enough when used in a subsequent call.</p>
<p>If <i>buf</i> is not NULL but <i>*buf</i> is NULL, then <i>*buf</i> will point to an automatically allocated buffer that will hold the contents of <i>path</i>, and buflen will hold the number of bytes written excluding the NUL terminating byte.</p>
<p>If both <i>buf</i> and <i>*buf</i> are not NULL, then <i>buf</i> is assumed to be a pre-allocated buffer of <i>*buflen</i> size. The files contents will be put into <i>*buf</i> and the number of bytes written to <i>*buflen</i>, excluding the NUL terminating byte. In the case that <i>buflen</i> is too small to hold the NUL-terminated contents of the file, <i>buflen</i> will contain a suggested size for <i>*buf</i>. This suggested size includes the NUL terminating byte, just as in the case where <i>buf</i> is NULL.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success</dd> 
<dt>-ve</dt> 
<dd>error code on failure and sets errno appropriately.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>if either <i>path</i> or <i>buflen</i> are NULL.</dd> 
<dt><b>-EOVERFLOW</b></dt> 
<dd>if <i>buf</i> and <i>*buf</i> are not NULL, and the pre-allocated buffer is too small.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>if <i>buf</i> is not NULL, but the buffer allocation failed</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_param_get_value()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.14.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_get_param_paths</b>(3), <b>lustreapi</b>(7), <b>lctl-get_param</b>(8)</p>
