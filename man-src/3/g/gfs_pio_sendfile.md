---
title: "gfs_pio_sendfile(3)"
name: "gfs_pio_sendfile"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_pio_sendfile/"
description: "gfs_pio_sendfile – receive a Gfarm file to local machine"
---

<p>gfs_pio_sendfile – receive a Gfarm file to local machine</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_pio_sendfile(GFS_File w_gf, gfarm_off_t w_off, int r_fd, gfarm_off_t r_off, gfarm_off_t len, gfarm_off_t * sentp);</code></pre><h2>DESCRIPTION</h2>
<p>Sends <i>len</i> bytes of data from the position specified by the offset <i>r_off</i> in a local file which is pointed by a file descriptor <i>r_fd</i>, to the position specified by the offset <i>w_off</i> of a Gfarm file <i>w_gf</i>. If len is -1, this function transfers until the end of the file. The transfered bytes will be stored to the memory pointed by <i>sentp</i> when <i>sentp</i> is not <b>NULL</b>. If <i>len</i> is a positive value, and the value pointed by <i>sentp</i> is less than <i>len</i>, that means the transfer reached EOF.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_OPERATION_NOT_PERMITTED</b></p>
<p><i>gf</i> does not specify a regular file.</p>
<p><b>GFARM_ERR_BAD_FILE_DESCRIPTOR</b></p>
<p>The file descripter specified by <i>gf</i> is not a valid or is not open for reading.</p>
<p><b>GFARM_ERR_NO_FILE_SYSTEM_NODE</b></p>
<p>There is no available file system node.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_pio_create</b>(3), <b>gfs_pio_open</b>(3), <b>gfs_pio_write</b>(3), <b>gfs_pio_recvfile</b>(3)</p>
