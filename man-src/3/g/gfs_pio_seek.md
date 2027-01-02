---
title: "gfs_pio_seek(3)"
name: "gfs_pio_seek"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_pio_seek/"
description: "gfs_pio_seek – reposition a stream"
---

<p>gfs_pio_seek – reposition a stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_pio_seek(GFS_File gf, gfarm_off_t offset, int whence, gfarm_off_t * result);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gfs_pio_seek()</b> function sets the file position indicator for the file <i>gf</i>. The new position, measured in bytes, is obtained by adding <i>offset</i> bytes to the position specified by <i>whence</i>. If <i>whence</i> is set to GFARM_SEEK_SET, GFARM_SEEK_CUR, or GFARM_SEEK_END, the offset is relative to the start of the file, the current position indicator, or end-of-file, respectively. When <i>result</i> is not NULL, the new position returns to the address pointed by <i>result</i>.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p><b>GFARM_ERR_INVALID_ARGUMENT</b></p>
<p>Specified whence or offset is invalid.</p>
<p>Other</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_pio_create</b>(3), <b>gfs_pio_open</b>(3)</p>
