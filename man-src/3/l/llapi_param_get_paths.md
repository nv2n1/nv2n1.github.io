---
title: "llapi_param_get_paths(3)"
name: "llapi_param_get_paths"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_param_get_paths/"
description: "llapi_param_get_paths – get a list of Lustre parameter file paths that match the given pattern"
---

<p>llapi_param_get_paths – get a list of Lustre parameter file paths that match the given pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_param_get_paths(const char *pattern, glob_t *paths);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_param_get_paths()</b> function searches the locations in the filesystem that expose Lustre parameters. All file names that match <i>pattern</i> and are in the correct locations in the file system are returned.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success with the parameter paths stored in <i>paths</i>.</dd> 
<dt>-ve</dt> 
<dd>error code on failure and sets errno appropriately.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_param_get_paths()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.14.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_param_get_value</b>(3), <b>lustreapi</b>(7), <b>lctl-get_param</b>(8)</p>
