---
title: "sam_mark_failed(3)"
name: "sam_mark_failed"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_mark_failed/"
description: "sam_mark_failed – Mark process failed"
---

<p>sam_mark_failed – Mark process failed</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_mark_failed (void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_mark_failed</b> function is used with SAM_RECOVERY_POLICY_CMAP mostly together with SAM_RECOVERY_POLICY_RESTART to mark process failed. Process marked failed is killed without sending warn signal and control process will exit as with SAM_RECOVERY_POLICY_QUIT policy. Condb key state will be set to failed so corosync watchdog can take required action.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>library was not initialized by calling <b><a href="/docs/linux/man/3-sam_initialize/">sam_initialize</a>(3)</b> or was already finalized  </dd> 
<dt>CS_ERR_INVALID_PARAM</dt> 
<dd>recovery policy doesn't has SAM_RECOVERY_POLICY_CMAP flag set  </dd> 
<dt>CS_ERR_LIBRARY</dt> 
<dd>some internal error appeared (communication with parent process)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_initialize/">sam_initialize</a></b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
