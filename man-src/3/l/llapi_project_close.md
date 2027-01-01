---
title: "llapi_project_close(3)"
name: "llapi_project_close"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_project_close/"
description: "llapi_project_close – close project mapping file"
---

<p>llapi_project_close – close project mapping file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_project_close(struct ll_project_handle *hdl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_project_close()</b> function closes the file specified by <b>hdl-&gt;lph_file</b>, and releases the state in <b>hdl</b>.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success</dd> 
<dt>-ve</dt> 
<dd>error code on failure and sets errno appropriately.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>if either <i>hdl</i> is NULL, or <i>hdl-&gt;lph_magic</i> is invalid.</dd> 
<dt><b>-errno</b></dt> 
<dd>if <i>hdl-&gt;lph_file</i> fails to close.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_project_close()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.17.0</p> <h2>SEE ALSO</h2>
<p><b>lfs_project</b>(1), <b>llapi_project_fgetnam</b>(3), <b>llapi_project_fgetprjid</b>(3), <b>llapi_project_get</b>(3), <b>llapi_project_getnam</b>(3), <b>llapi_project_getprjid</b>(3), <b>llapi_project_open</b>(3), <b>llapi_project_put</b>(3), <b><a href="/docs/linux/man/5-projid/">projid</a></b>(5), <b>lustreapi</b>(7)</p>
