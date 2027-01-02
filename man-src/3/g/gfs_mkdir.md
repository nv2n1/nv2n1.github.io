---
title: "gfs_mkdir(3)"
name: "gfs_mkdir"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_mkdir/"
description: "gfs_mkdir – create a directory"
---

<p>gfs_mkdir – create a directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_mkdir(const char * gfarm_url, gfarm_mode_t mode);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs_mkdir()</b> attempts to create a directory named <i>gfarm_url</i>.</p>
<p><i>mode</i> speficies the permissions to use. It is modified by the process's <i>umask</i> in the usual way: the permissions of the created file are <i>(</i><i>mode</i><i> &amp; ~umask)</i>.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p><b>GFARM_ERR_ALREADY_EXISTS</b></p>
<p><i>gfarm_url</i> already exists (not necessarily as a directory). This includes the case where <i>gfarm_url</i> is a symbolic link, dangling or not.</p>
<p><b>GFARM_ERR_NO_SUCH_OBJECT</b></p>
<p>The parent directory of <i>gfarm_url</i> does not exist.</p>
<p><b>GFARM_ERR_NOT_A_DIRECTORY</b></p>
<p>A component of the path prefix is not a directory.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p>
