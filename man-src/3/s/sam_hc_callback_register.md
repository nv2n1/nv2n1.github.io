---
title: "sam_hc_callback_register(3)"
name: "sam_hc_callback_register"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_hc_callback_register/"
description: "sam_hc_callback_register – Register health check callback"
---

<p>sam_hc_callback_register – Register health check callback</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_hc_callback_register (sam_hc_callback_t cb);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_hc_callback_register</b> function is used to register a user provided healthcheck callback. After calling of this function, the SAM is switched from application driven healthchecking to event driven healthchecking. In this mode, <b><a href="/docs/linux/man/3-sam_hc_send/">sam_hc_send</a>(3)</b> does not need to be executed.</p>

<p>The parameter <i>cb</i> is callback function of type <i>sam_hc_callback_t</i> defined as:</p>

<pre>  typedef int (*sam_hc_callback_t)(void);</pre>

<p>This function will be regularly called and must return 0 if the process is functioning normally, or -1 if the process is executing abnormally. When -1 is returned, the SAM server execute the registered recovery policy.</p>

<p>A value of NULL can be passed into this function to switch into application driven healthchecking. <i>cb</i> to NULL.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>SAM was not initialized and registered or health checking is in running state</dd> 
<dt>CS_ERR_LIBRARY</dt> 
<dd>internal library call failed. This can occur during fork() or pipe() system calls and the errno variable can be read to retrieve more information.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_start/">sam_start</a></b>(3), <b><a href="/docs/linux/man/3-sam_stop/">sam_stop</a></b>(3), <b><a href="/docs/linux/man/3-sam_hc_send/">sam_hc_send</a></b>(3), <b><a href="/docs/linux/man/3-sam_register/">sam_register</a></b>(3),</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
