---
title: "sam_hc_send(3)"
name: "sam_hc_send"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_hc_send/"
description: "sam_hc_send – Send health check confirmation"
---

<p>sam_hc_send – Send health check confirmation</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_hc_send (void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_hc_send</b> function is used to send healthcheck confirmation from the application. This function should be called regularly when configured for application driven healthchecking, otherwise recovery action will be taken.</p>
<p>When using event driven healthchecking, this function should not be used.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>health checking is not in running state (<b><a href="/docs/linux/man/3-sam_start/">sam_start</a>(3)</b> has not been executed) or function is called after stop/finalization of SAM.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_start/">sam_start</a></b>(3), <b><a href="/docs/linux/man/3-sam_stop/">sam_stop</a></b>(3), <b><a href="/docs/linux/man/3-sam_hc_callback_register/">sam_hc_callback_register</a></b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
