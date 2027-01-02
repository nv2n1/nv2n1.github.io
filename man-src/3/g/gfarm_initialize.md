---
title: "gfarm_initialize(3)"
name: "gfarm_initialize"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfarm_initialize/"
description: "gfarm_initialize – initialize the Gfarm execution environment for client"
---

<p>gfarm_initialize – initialize the Gfarm execution environment for client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfarm_initialize(int *argcp, char *** argvp);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfarm_initialize()</b> initializes the Gfarm execution environment for client application. This function should be called before any Gfarm library API. <i>argcp</i> is a pointer to the number of arguments and <i>argvp</i> is a pointer to the argument vector.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p><b>GFARM_ERR_UNKNOWN_HOST</b></p>
<p>The metadata server cannot be resolved.</p>
<p><b>GFARM_ERR_NETWORK_IS_UNREACHABLE</b></p>
<p>Network is unrechable.</p>
<p><b>GFARM_ERR_OPERATION_TIMED_OUT</b></p>
<p>Connetion timeout occurs.</p>
<p><b>GFARM_ERR_PROTOCOL</b></p>
<p>Protocol error occurs.</p>
<p><b>GFARM_ERR_BROKEN_PIPE</b></p>
<p>Connection to the metadata server is broken.</p>
<p><b>GFARM_ERR_PERMISSION_DENIED</b></p>
<p>The requested access to the file is not allowed, or one of the directories in <i>gfarm_url</i> did not allow search (execute) permission. Or, the authentication to the metadata server fails.</p>
<p><b>GFARM_ERR_PROTOCOL_NOT_SUPPORTED</b></p>
<p>Specified authentication protocol is not supported.</p>
<p><b>GFARM_ERR_AUTHENTICATION</b></p>
<p>User authentication failed when connecting to the metadata server.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by its <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfarm_terminate</b>(3)</p>
