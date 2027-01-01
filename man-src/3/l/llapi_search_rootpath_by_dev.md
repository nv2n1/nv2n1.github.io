---
title: "llapi_search_rootpath_by_dev(3)"
name: "llapi_search_rootpath_by_dev"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_search_rootpath_by_dev/"
description: "llapi_search_rootpath, llapi_search_rootpath_by_dev – retrieve the path of a lustre mount point"
---

<p>llapi_search_rootpath, llapi_search_rootpath_by_dev – retrieve the path of a lustre mount point</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_search_rootpath( char *pathname ,const char *fsname)
int llapi_search_rootpath_by_dev( char *pathname, dev_t dev)</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_search_rootpath()</b> and <b>llapi_search_rootpath_by_dev()</b> find the first Lustre mount point by matching the filesystem name <i>fsname</i> or the filesystem device <i>dev</i>.</p>
<p>The path of the mount point found is stored into <i>pathname</i>. This buffer should be sufficient to store the path.</p>
<p><b>e.g:</b> char pathname[PATH_MAX];</p>
<p>The filesystem device can be retrieved from a file with <b>stat()</b> (field <i>st_dev</i>) or <b>statx()</b> (fields <i>stx_dev_major</i> and <i>stx_dev_minor</i>).</p> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success, or</dd> 
<dt>-ve</dt> 
<dd>error code on failure and sets errno appropriately.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>pathname</i> pointer is NULL.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>The Lustre mount point was not found.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_search_rootpath()</b> and <b>llapi_search_rootpath_by_dev()</b> is part of the <b>lustre</b>(7) user application interface library. <b>llapi_search_rootpath</b> was added in release 2.4.0. <b>llapi_search_rootpath_by_dev</b> was added in release 2.16.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2), <b>lustreapi</b>(7)</p>
