---
title: "gfs_unlink(3)"
name: "gfs_unlink"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_unlink/"
description: "gfs_unlink – delete a file"
---

<p>gfs_unlink – delete a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_unlink(const char * gfarm_url);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs_unlink()</b> deletes the file whose name is the string specified by <i>gfarm_url</i>.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p><b>GFARM_ERR_AUTHENTICATION</b></p>
<p>User authentication failed when connecting to gfmd(8).</p>
<p><b>GFARM_ERR_PERMISSION_DENIED</b></p>
<p><i>gfarm_url</i> points outside your accessible address space.</p>
<p><b>GFARM_ERR_NO_SUCH_OBJECT</b></p>
<p><i>gfarm_url</i> does not exist.</p>
<p><b>GFARM_ERR_NOT_A_DIRECTORY</b></p>
<p>A component of the path prefix is not a directory.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p>
