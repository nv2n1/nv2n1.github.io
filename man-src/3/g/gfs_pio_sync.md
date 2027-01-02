---
title: "gfs_pio_sync(3)"
name: "gfs_pio_sync"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_pio_sync/"
description: "gfs_pio_sync – output a file's data on memroy to disk"
---

<p>gfs_pio_sync – output a file's data on memroy to disk</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_pio_sync(GFS_File gf);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>gfs_pio_sync</b> flushes data on memory of the <i>gf</i>, and waits for the I/O to complete before returning. It also updates metadtata stat information, while another function <b>gfs_pio_datasync</b> does not update the metadata.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_pio_datasync</b>(3), <b>gfs_pio_create</b>(3), <b>gfs_pio_open</b>(3), <b>gfs_pio_write</b>(3), <b>gfs_pio_flush</b>(3)</p>
