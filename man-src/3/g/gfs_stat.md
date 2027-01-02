---
title: "gfs_stat(3)"
name: "gfs_stat"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_stat/"
description: "gfs_stat – get file status"
---

<p>gfs_stat – get file status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_stat(const char * gfarm_url, struct gfs_stat * status);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs_stat()</b> return information about the specified file pointed to by <i>gfarm_url</i>, and fills in the buffer pointed to by <i>status</i>. Since <i>status</i> includes a pointer to dynamically allocated memory space, it is necessary to free the memory space by gfs_stat_free(3).</p> <h2>RETURN VALUES</h2>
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
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_stat_free</b>(3)</p>
