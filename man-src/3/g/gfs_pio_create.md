---
title: "gfs_pio_create(3)"
name: "gfs_pio_create"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_pio_create/"
description: "gfs_pio_create – create a file in the Gfarm file system"
---

<p>gfs_pio_create – create a file in the Gfarm file system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_pio_create(const char * gfarm_url, int flags, gfarm_mode_t mode, GFS_File * gfp);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs_pio_create()</b> creates a new file in the Gfarm file system whose name is the string pointed to by <i>gfarm_url</i> with the access mode <i>mode</i>, and returns a <i>GFS_File</i> structure to the address pointed to by <i>gfp</i>. <i>Mode</i> specifies the file permissions to be created, and is modified by the process's <i>umask</i>.</p>
<p>The <i>flags</i> argument has the same meaning as the second argument of <b>gfs_pio_open()</b>, including the point such that exactly one of <i>GFARM_FILE_RDONLY</i>, <i>GFARM_FILE_WRONLY</i>, and <i>GFARM_FILE_RDWR</i> should be specified. In addition, it is possible to specify <i>GFARM_FILE_EXCLUSIVE</i>. With this flag, <b>gfs_pio_create()</b> will fail when the file already exists.</p>
<p>Note that <i>GFARM_FILE_TRUNC</i> must be explicitly specified by the <i>flags</i> argument if needed.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_IS_A_DIRECTORY</b></p>
<p><i>gfarm_url</i> refers to a directory.</p>
<p><b>GFARM_ERR_IS_A_SYMBOLIC_LINK</b></p>
<p><i>gfarm_url</i> refers to a symbolic link.</p>
<p><b>GFARM_ERR_OPERATION_NOT_PERMITTED</b></p>
<p><i>gfarm_url</i> refers to not a regular file.</p>
<p><b>GFARM_ERR_NOT_A_DIRECTORY</b></p>
<p>A component used as a directory in <i>gfarm_url</i> is not, in fact, a directory.</p>
<p><b>GFARM_ERR_PERMISSION_DENIED</b></p>
<p>The requested access to the file is not allowed, or one of the directories in <i>gfarm_url</i> did not allow search (execute) permission, or the file did not exist yet and write access to the parent directory is not allowed. Or, the authentication to the metadata server fails.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p><b>GFARM_ERR_INVALID_ARGUMENT</b></p>
<p><i>flags</i> is not valid.</p>
<p><b>GFARM_ERR_GFARM_URL_HOST_IS_MISSING</b></p>
<p><i>gfarm_url</i> does not include a metadata server.</p>
<p><b>GFARM_ERR_GFARM_URL_PORT_IS_MISSING</b></p>
<p><i>gfarm_url</i> does not include a port number of the metadata server.</p>
<p><b>GFARM_ERR_UNKNOWN_HOST</b></p>
<p>The metadata server cannot be resolved.</p>
<p><b>GFARM_ERR_TOO_MANY_OPEN_FILES</b></p>
<p>The process opens too many files.</p>
<p><b>GFARM_ERR_TOO_MANY_OPEN_FILES_IN_SYSTEM</b></p>
<p>The system limit on the total number of open files has been reached.</p>
<p><b>GFARM_ERR_NETWORK_IS_UNREACHABLE</b></p>
<p>Network is unrechable.</p>
<p><b>GFARM_ERR_OPERATION_TIMED_OUT</b></p>
<p>Connetion timeout occurs.</p>
<p><b>GFARM_ERR_PROTOCOL</b></p>
<p>Protocol error occurs.</p>
<p><b>GFARM_ERR_BROKEN_PIPE</b></p>
<p>Connection to the metadata server is broken.</p>
<p><b>GFARM_ERR_PROTOCOL_NOT_SUPPORTED</b></p>
<p>Specified authentication protocol is not supported.</p>
<p><b>GFARM_ERR_AUTHENTICATION</b></p>
<p>User authentication failed when connecting to the metadata server.</p>
<p><b>GFARM_ERR_ALREADY_EXISTS</b></p>
<p><i>gfarm_url</i> already exists and GFARM_FILE_EXCLUSIVE was used.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_pio_close</b>(3), <b>gfs_pio_create</b>(3), <b>gfs_pio_eof</b>(3), <b>gfs_pio_error</b>(3), <b>gfs_pio_flush</b>(3), <b>gfs_pio_getc</b>(3), <b>gfs_pio_getline</b>(3), <b>gfs_pio_open</b>(3), <b>gfs_pio_putc</b>(3), <b>gfs_pio_putline</b>(3), <b>gfs_pio_puts</b>(3), <b>gfs_pio_read</b>(3), <b>gfs_pio_seek</b>(3), <b>gfs_pio_ungetc</b>(3), <b>gfs_pio_write</b>(3)</p>
