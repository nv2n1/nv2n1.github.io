---
title: "gfs_pio_close(3)"
name: "gfs_pio_close"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_pio_close/"
description: "gfs_pio_close – close a file in the Gfarm file system"
---

<p>gfs_pio_close – close a file in the Gfarm file system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_pio_close(GFS_File gf);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs_pio_close()</b> closes a file <i>gf</i>, so that it no longer refers to any file and may be reused.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_BAD_FILE_DESCRIPTOR</b></p>
<p>The file descripter specified by <i>gfp</i> is not a valid open file descriptor.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_pio_create</b>(3), <b>gfs_pio_open</b>(3)</p>
