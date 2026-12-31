---
title: "sam_start(3)"
name: "sam_start"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_start/"
description: "sam_start – Start health checking"
---

<p>sam_start – Start health checking</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_start (void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_start</b> function is used to start health checking of application. After calling this function, the active process needs to send healthchecks within the registered time interval by calling <b><a href="/docs/linux/man/3-sam_hc_send/">sam_hc_send</a>(3)</b>. If event driven healthchecking is configured by calling <b><a href="/docs/linux/man/3-sam_register/">sam_register</a>(3)</b>, an internal thread will be created and send health check confirmations four times per <i>time_interval</i>.</p>

<p>Application must be registered by calling <b><a href="/docs/linux/man/3-sam_register/">sam_register</a>(3)</b> before this function can be called.</p>

<p>An application can always stop health checking by calling the <b><a href="/docs/linux/man/3-sam_stop/">sam_stop</a>(3)</b> function.</p>

<p>If SAM is initialized with quorum policy <i>SAM_RECOVERY_POLICY_QUIT</i> or <i>SAM_RECOVERY_POLICY_RESTART</i> <b>sam_start</b> will block until corosync becomes quorate.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned. If SAM is initialized with quorum policy, returned error can also be quorum error.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>component was not registered by calling <b><a href="/docs/linux/man/3-sam_register/">sam_register</a>(3)</b> function.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_hc_send/">sam_hc_send</a></b>(3), <b><a href="/docs/linux/man/3-sam_stop/">sam_stop</a></b>(3), <b><a href="/docs/linux/man/3-sam_register/">sam_register</a></b>(3), <b><a href="/docs/linux/man/3-sam_hc_callback_register/">sam_hc_callback_register</a></b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
