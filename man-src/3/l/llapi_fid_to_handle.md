---
title: "llapi_fid_to_handle(3)"
name: "llapi_fid_to_handle"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_fid_to_handle/"
description: "llapi_fid_to_handle – allocate an NFS handle for File Identifier"
---

<p>llapi_fid_to_handle – allocate an NFS handle for File Identifier</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_fid_to_handle(struct file_handle **handle, struct lu_fid *fid);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_fid_to_handle()</b> allocates an NFS file <i>handle</i> for the File Identifier given by <i>fid</i> for later use by <b><a href="/docs/linux/man/2-open_by_handle_at/">open_by_handle_at</a></b>(2). This is similar to the <b><a href="/docs/linux/man/2-name_to_handle_at/">name_to_handle_at</a></b>(2) function, and is useful for Lustre-specific tools and interfaces. While the <b>llapi_fid_to_handle</b>(3) function does not require root access itself, the <b><a href="/docs/linux/man/2-open_by_handle_at/">open_by_handle_at</a></b>(2) function <b>does</b> require root access since this bypasses all pathname-derived file access permissions. The memory allocated for <i>handle</i> and returned to the caller must be freed with <i>free</i>(2).</p> <h2>RETURN VALUES</h2>
<p>returns 0 on success or a negative errno on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>No memory was available for allocating <i>handle</i>.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_fid_to_handle()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.16.0</p> <h2>SEE ALSO</h2>
<p><b>name_to_handle</b>(2), <b><a href="/docs/linux/man/2-open_by_handle_at/">open_by_handle_at</a></b>(2), <b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b>llapi_fid_parse</b>(3), <b>llapi_fid2path</b>(3), <b>llapi_path2fid</b>(3), <b>lustreapi</b>(7),</p>
