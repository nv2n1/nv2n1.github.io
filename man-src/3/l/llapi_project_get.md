---
title: "llapi_project_get(3)"
name: "llapi_project_get"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_project_get/"
description: "llapi_project_get – read project information to a buffer"
---

<p>llapi_project_get – read project information to a buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_project_get(struct ll_project_handle *hdl, ll_project *lprj);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_project_get()</b> function reads the contents of the file specified by <b>hdl-&gt;lph_file</b>, until an entry matches the information provided in <b>lprj</b> and fills is the remaining space with the information provided in the file. The buffer should be preallocated.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success</dd> 
<dt>-ve</dt> 
<dd>error code on failure and sets errno appropriately.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>if both <i>lprj-&gt;lprj_projname</i> and <i>lprj-&gt;lprj_projid</i> are NULL, which is checked through <i>lprj-&gt;lprj_valid</i>.</dd> 
<dt><b>-ENOENT</b></dt> 
<dd>if no entry was found in <i>hdl-&gt;lph_file</i> matching the information specified in <i>lprj</i>.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_project_get()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.17.0</p> <h2>SEE ALSO</h2>
<p><b>lfs_project</b>(1), <b>llapi_project_close</b>(3), <b>llapi_project_fgetnam</b>(3), <b>llapi_project_fgetprjid</b>(3), <b>llapi_project_getnam</b>(3), <b>llapi_project_getprjid</b>(3), <b>llapi_project_open</b>(3), <b>llapi_project_put</b>(3), <b><a href="/docs/linux/man/5-projid/">projid</a></b>(5), <b>lustreapi</b>(7)</p>
