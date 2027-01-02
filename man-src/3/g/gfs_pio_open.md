---
title: "gfs_pio_open(3)"
name: "gfs_pio_open"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_pio_open/"
description: "gfs_pio_open – open a file in the Gfarm file system"
---

<p>gfs_pio_open – open a file in the Gfarm file system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_pio_open(const char * gfarm_url, int flags, GFS_File * gfp);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs_pio_open()</b> opens a file in the Gfarm file system specified by <i>gfarm_url</i>, and returns a <i>GFS_File</i> structure to the address pointed by <i>gfp</i>. <i>gfarm_url</i> is a path name in the Gfarm file system, or a Gfarm URL in the form of gfarm://metaserver:port/path/name.</p>
<p>Values of <i>flags</i> are constructed by a bitwise-inclusive-OR of the following list. Exactly one of the first three values should be specified:</p>
<p><b>GFARM_FILE_RDONLY</b></p>
<p>Open for reading only.</p>
<p><b>GFARM_FILE_WRONLY</b></p>
<p>Open for writing only.</p>
<p><b>GFARM_FILE_RDWR</b></p>
<p>Open for reading and writing.</p>
<p><b>GFARM_FILE_TRUNC</b></p>
<p>If the file already exist and is a regular file, it will be truncated to length 0 if the open mode allows writing.</p>
<p><b>GFARM_FILE_APPEND</b></p>
<p>The file is opened in append mode.</p>
<p><b>GFARM_FILE_UNBUFFERED</b></p>
<p>The file is accessed without buffering.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_IS_A_DIRECTORY</b></p>
<p><i>gfarm_url</i> refers to a directory.</p>
<p><b>GFARM_ERR_IS_A_SYMBOLIC_LINK</b></p>
<p><i>gfarm_url</i> refers to a symbolic link.</p>
<p><b>GFARM_ERR_OPERATION_NOT_PERMITTED</b></p>
<p><i>gfarm_url</i> refers to not a regular file.</p>
<p><b>GFARM_ERR_NO_SUCH_OBJECT</b></p>
<p>A component used as a directory in <i>gfarm_url</i> does not exist.</p>
<p><b>GFARM_ERR_NOT_A_DIRECTORY</b></p>
<p>A component used as a directory in <i>gfarm_url</i> is not, in fact, a directory.</p>
<p><b>GFARM_ERR_PERMISSION_DENIED</b></p>
<p>The requested access to the file is not allowed, or one of the directories in <i>gfarm_url</i> did not allow search (execute) permission. Or, the authentication to the metadata server fails.</p>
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
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_pio_close</b>(3), <b>gfs_pio_create</b>(3), <b>gfs_pio_eof</b>(3), <b>gfs_pio_error</b>(3), <b>gfs_pio_flush</b>(3), <b>gfs_pio_getc</b>(3), <b>gfs_pio_getline</b>(3), <b>gfs_pio_open</b>(3), <b>gfs_pio_putc</b>(3), <b>gfs_pio_putline</b>(3), <b>gfs_pio_puts</b>(3), <b>gfs_pio_read</b>(3), <b>gfs_pio_seek</b>(3), <b>gfs_pio_ungetc</b>(3), <b>gfs_pio_write</b>(3)</p>
