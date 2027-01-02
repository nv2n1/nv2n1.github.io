---
title: "gfs_pio_recvfile(3)"
name: "gfs_pio_recvfile"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_pio_recvfile/"
description: "gfs_pio_recvfile – receive a Gfarm file to local machine"
---

<p>gfs_pio_recvfile – receive a Gfarm file to local machine</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_pio_recvfile(GFS_File r_gf, gfarm_off_t r_off, int w_fd, gfarm_off_t w_off, gfarm_off_t len, gfarm_off_t * recvp);</code></pre><h2>DESCRIPTION</h2>
<p>Receives <i>len</i> bytes of data from the position specified by the offset <i>r_off</i> in a Gfarm file <i>r_gf</i>, to the position specified by the offset <i>w_off</i> of a local file which is pointed by a file descriptor <i>w_fd</i>. If len is -1, this function transfers until the end of the file. The transfered bytes will be stored to the memory pointed by <i>recvp</i> when <i>recvp</i> is not <b>NULL</b>. If <i>len</i> is a positive value, and the value pointed by <i>recvp</i> is less than <i>len</i>, that means the transfer reached EOF.</p> <h2>RETURN VALUES</h2>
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
<p><b>gfs_pio_create</b>(3), <b>gfs_pio_open</b>(3), <b>gfs_pio_read</b>(3), <b>gfs_pio_sendfile</b>(3)</p>
