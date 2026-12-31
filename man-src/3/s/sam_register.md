---
title: "sam_register(3)"
name: "sam_register"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_register/"
description: "sam_rehister – Register component for health checking"
---

<p>sam_rehister – Register component for health checking</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_register (unsigned int *instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_register</b> function is used to register a process for healthchecking. If recovery policy is set to <i>SAM_RECOVERY_POLICY_RESTART</i> and recovery action will be taken, the new process instance will begin execution at the next code line after this function is called.</p>

<p>This function can be called only once and SAM must be initialized by <b><a href="/docs/linux/man/3-sam_initialize/">sam_initialize</a>(3)</b> function.</p>

<p>The <i>instance_id</i> argument is a pointer to a value storing the current iteration instance. If this parameter is NULL, no <i>instance_id</i> is returned. and then, no <i>instance_id</i> will be returned. This value starts at 0 for the first iteration instance, and increases by 1 each time a recovery restart is executed. After reaching MAX_INT, the instance_id will reset to 0.</p>

<p>The placement of this function is important because after it is called, the process id will change.</p>

<p>After registration, event driven health checking is not running.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>health checking was not started by calling <b><a href="/docs/linux/man/3-sam_start/">sam_start</a>(3)</b> function.</dd> 
<dt>CS_ERR_LIBRARY</dt> 
<dd>internal library call failed. This can be one of pipe creation or fork. It's possible to get more information from errno.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_start/">sam_start</a></b>(3), <b><a href="/docs/linux/man/3-sam_initialize/">sam_initialize</a></b>(3), <b><a href="/docs/linux/man/3-sam_hc_callback_register/">sam_hc_callback_register</a></b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
