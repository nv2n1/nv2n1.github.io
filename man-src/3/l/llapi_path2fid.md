---
title: "llapi_path2fid(3)"
name: "llapi_path2fid"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_path2fid/"
description: "llapi_path2fid – translate a path name to a File Identifier"
---

<p>llapi_path2fid – translate a path name to a File Identifier</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_path2fid(const char *path, struct lu_fid *fid);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_path2fid()</b> stores the Lustre file identifier (FID) for the file or directory named by <i>path</i> into <i>fid</i>. The <i>fid</i> may be then be passed to other <b>llapi_</b> functions that expect the <b>struct lu_fid</b> data type.</p> <h2>RETURN VALUES</h2>
<p>returns 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>-ENOTTY</b></dt> 
<dd><i>path</i> does not reside on a Lustre filesystem.</dd> 
<dt><b>-ENOENT</b></dt> 
<dd><i>path</i> does not exist.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_path2fid()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_fd2fid</b>(3), <b>llapi_fid2path</b>(3), <b>llapi_layout_get_by_fid</b>(3), <b>llapi_path2parent</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
