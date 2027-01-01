---
title: "llapi_project_put(3)"
name: "llapi_project_put"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_project_put/"
description: "llapi_project_put – write a project information to a file"
---

<p>llapi_project_put – write a project information to a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_project_put(struct ll_project_handle *hdl, ll_project *lprj,
                      int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_project_put()</b> function writes the information provided in <i>lprj</i> to the file specified by <b>hdl-&gt;lph_file.</b> This functions behaves differently depending on the value of <i>flags</i>. If <b>LLAPI_PROJECT_OVERWRITE</b> is specified then the existing value will be overwritten, otherwise, the project will be appended to the end of the file.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success</dd> 
<dt>-ve</dt> 
<dd>error code on failure and sets errno appropriately.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>if either <i>lprj-&gt;lprj_projname</i> or <i>lprj-&gt;lprj_projid</i> are NULL, which is checked through <i>lprj-&gt;lprj_valid</i>.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_project_put()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.17.0</p> <h2>SEE ALSO</h2>
<p><b>lfs_project</b>(1), <b>llapi_project_close</b>(3), <b>llapi_project_fgetnam</b>(3), <b>llapi_project_fgetprjid</b>(3), <b>llapi_project_get</b>(3), <b>llapi_project_getnam</b>(3), <b>llapi_project_getprjid</b>(3), <b>llapi_project_open</b>(3), <b><a href="/docs/linux/man/5-projid/">projid</a></b>(5), <b>lustreapi</b>(7)</p>
