---
title: "gfs_pio_write(3)"
name: "gfs_pio_write"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_pio_write/"
description: "gfs_pio_write – write to a file"
---

<p>gfs_pio_write – write to a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_pio_write(GFS_File gf, const void * buffer, int size, int * np);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs_pio_write()</b> writes up to <i>size</i> bytes to the file <i>gf</i> from the buffer starting at <i>buffer</i>. It returns the number of bytes written to the address pointed by <i>np</i>.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_OPERATION_NOT_PERMITTED</b></p>
<p><i>gf</i> does not specify a regular file.</p>
<p><b>GFARM_ERR_BAD_FILE_DESCRIPTOR</b></p>
<p>The file descripter specified by <i>gfp</i> is not a valid or is not open for writing.</p>
<p><b>GFARM_ERR_NO_SPACE</b></p>
<p>The file system node has no room to store data</p>
<p><b>GFARM_ERR_NO_FILE_SYSTEM_NODE</b></p>
<p>There is no available file system node.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_pio_create</b>(3), <b>gfs_pio_flush</b>(3), <b>gfs_pio_open</b>(3)</p>
