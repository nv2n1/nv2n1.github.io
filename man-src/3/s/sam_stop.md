---
title: "sam_stop(3)"
name: "sam_stop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_stop/"
description: "sam_stop – Stop health checking"
---

<p>sam_stop – Stop health checking</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_stop (void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_stop</b> function is used to stop health checking of an active process. After calling this function, the application no longer should send helathchecks. In the case of event driven healthchecking, the healthchecking thread will be stopped.</p>

<p>A process can always start health checking again by calling <b><a href="/docs/linux/man/3-sam_start/">sam_start</a>(3)</b> function.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>health checking was not started by calling <b><a href="/docs/linux/man/3-sam_start/">sam_start</a>(3)</b> function.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_start/">sam_start</a></b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
