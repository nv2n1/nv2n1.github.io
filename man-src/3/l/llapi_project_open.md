---
title: "llapi_project_open(3)"
name: "llapi_project_open"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_project_open/"
description: "llapi_project_open – open project mapping file"
---

<p>llapi_project_open – open project mapping file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_project_open(const char *name, struct ll_project_handle *hdl,
                       char *mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_project_open()</b> function opens the file specified by <b>name</b>. if <i>name</i> is NULL then it will use the path in <b>LIBLUSTREAPI_PROJECT</b>, if available, and will default back to <b>/etc/projid</b> otherwise.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success</dd> 
<dt>-ve</dt> 
<dd>error code on failure and sets errno appropriately.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>if <i>name</i> is not NULL, but begins with ' '.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>if it fails to allocate enough space for the new <b>ll_project_handle</b>.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_project_open()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.17.0</p> <h2>SEE ALSO</h2>
<p><b>lfs_project</b>(1), <b>llapi_project_close</b>(3), <b>llapi_project_fgetnam</b>(3), <b>llapi_project_fgetprjid</b>(3), <b>llapi_project_get</b>(3), <b>llapi_project_getnam</b>(3), <b>llapi_project_getprjid</b>(3), <b>llapi_project_put</b>(3), <b><a href="/docs/linux/man/5-projid/">projid</a></b>(5), <b>lustreapi</b>(7)</p>
