---
title: "xdf_open(3)"
name: "xdf_open"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_open/"
description: "xdf_open – Open a xDF file for reading or writing"
---

<p>xdf_open – Open a xDF file for reading or writing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
struct xdf* xdf_open(const char* filename, int mode,
enum xdffiletype type);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_open</b>() opens a xDF the file refered by the path <i>filename</i> for reading or writing.</p>
<p>If <i>mode</i> is <b>XDF_READ</b>, the file is opened for reading. Thus it must exist and <i>type</i> should be either <b>XDF_ANY</b> or set to the type of the file refered by <i>type</i>. Otherwise, the function will fail.</p>
<p>If <i>mode</i> is <b>XDF_WRITE</b>, the file is opened for writing. Thus the path <i>filename</i> must not refered to an existing file: the function will fail if the file exist. This behavior prevents to overwrite any previous recording. <i>type</i> should be also be set to the desired type of data format (<b>XDF_ANY</b> will result in a error).</p>
<p>The possible file type values are defined in the header file <i>&lt;xdfio.h&gt;</i></p> <h2>RETURN VALUE</h2>
<p>The function returns an handle to xDF file opened in case of success. Otherwise, NULL is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<p>In addition to the errors related to calls to <b><a href="/docs/linux/man/3-open/">open</a></b>(3) or <b><a href="/docs/linux/man/3-read/">read</a></b>(3), the following errors can occur:</p>
<dl> 
<dt><b>EILSEQ</b></dt> 
<dd>The file that is being opened does not correspond to a supported file format or is not of the type specified.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The system is unable to allocate resources.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is neither <b>XDF_READ</b> nor <b>XDF_WRITE</b>, or <i>filename</i> is NULL.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_close</b>(3)</p>
