---
title: "llapi_project_fgetprjid(3)"
name: "llapi_project_fgetprjid"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_project_fgetprjid/"
description: "llapi_project_fgetprjid – read project matching projid from a specfified file to a buffer"
---

<p>llapi_project_fgetprjid – read project matching projid from a specfified file to a buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_project_fgetprjid(struct ll_project_handle *hdl,
                            ll_project *lprj, const unsigned int prjid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_project_fgetnam()</b> function reads the contents of the file specified by <b>hdl-&gt;lph_file</b>, until an entry matches the provided <b>prjid</b> and fills is the remaining space with the information provided in the file. The buffer should be preallocated.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success</dd> 
<dt>-ve</dt> 
<dd>error code on failure and sets errno appropriately.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>if either <i>lprj</i> is NULL, or <i>lprj-&gt;lprj_size</i> is invalid.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_project_fgetprjid()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.17.0</p> <h2>SEE ALSO</h2>
<p><b>lfs_project</b>(1), <b>llapi_project_close</b>(3), <b>llapi_project_fgetnam</b>(3), <b>llapi_project_get</b>(3), <b>llapi_project_getnam</b>(3), <b>llapi_project_getprjid</b>(3), <b>llapi_project_open</b>(3), <b>llapi_project_put</b>(3), <b><a href="/docs/linux/man/5-projid/">projid</a></b>(5), <b>lustreapi</b>(7)</p>
