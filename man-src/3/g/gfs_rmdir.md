---
title: "gfs_rmdir(3)"
name: "gfs_rmdir"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_rmdir/"
description: "gfs_rmdir – delete a directory"
---

<p>gfs_rmdir – delete a directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_rmdir(const char * gfarm_url);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs_rmdir()</b> deletes a directory whose name is the string specified by <i>gfarm_url</i>. The directory must be empty.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p><b>GFARM_ERR_PERMISSION_DENIED</b></p>
<p><i>gfarm_url</i> points outside your accessible address space.</p>
<p><b>GFARM_ERR_DIRECTORY_NOT_EMPTY</b></p>
<p>Directory is not empty.</p>
<p><b>GFARM_ERR_NO_SUCH_OBJECT</b></p>
<p>Directory does not exist.</p>
<p><b>GFARM_ERR_NOT_A_DIRECTORY</b></p>
<p>A component of the path prefix is not a directory.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p>
