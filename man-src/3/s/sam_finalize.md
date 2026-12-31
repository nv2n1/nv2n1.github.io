---
title: "sam_finalize(3)"
name: "sam_finalize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_finalize/"
description: "sam_finalize – Terminate SAM service"
---

<p>sam_finalize – Terminate SAM service</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_finalize (void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_finalize</b> function is used to terminate SAM API. Once the connection is finalized, the SAM may not be used again by application. Whole functionality (health checking) will be stopped and after application fail, recovery action will not be taken.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>library was not initialized by <b>sam_init(3)</b> function or was finished already.  </dd>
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
