---

title: "sam_initialize(3)"
name: "sam_initialize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_initialize/"
description: "sam_initialize – Initialize health checking"
---

<p>sam_initialize – Initialize health checking</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_initialize (int time_interval, sam_recovery_policy_t recovery_policy);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_initialize</b> function is used to initialize health checking of a process.</p>

<p>Application can have only one instance of SAM. This function must be called before any other of SAM functions. It is recommended to initialize before the process begins any process initialization.</p>

<p>The <i>time_interval</i> parameter is a timeout in milliseconds before taking recovery action after having not received a healthcheck.</p>
<p>If <i>time_interval</i> parameter is zero, there is no time limit and no healthcheck must be sent by the process. In this operational mode, a process failure will continue to execute the recovery policy.</p>

<p>The <i>recovery_policy</i> is defined as type:</p>

<pre>  typedef enum {
  	SAM_RECOVERY_POLICY_QUIT = 1,
  	SAM_RECOVERY_POLICY_RESTART = 2,
        SAM_RECOVERY_POLICY_QUORUM = 0x08,
        SAM_RECOVERY_POLICY_QUORUM_QUIT = SAM_RECOVERY_POLICY_QUORUM | SAM_RECOVERY_POLICY_QUIT,
        SAM_RECOVERY_POLICY_QUORUM_RESTART = SAM_RECOVERY_POLICY_QUORUM | SAM_RECOVERY_POLICY_RESTART,
        SAM_RECOVERY_POLICY_CMAP = 0x10,
        SAM_RECOVERY_POLICY_CONFDB = 0x10,
  } sam_recovery_policy_t;</pre>

<p>where</p>

<dl> 
<dt>SAM_RECOVERY_POLICY_QUIT</dt> 
<dd>on failure, the process will terminate.</dd> 
<dt>SAM_RECOVERY_POLICY_RESTART</dt> 
<dd>on failure, the process will restart.</dd> 
<dt>SAM_RECOVERY_POLICY_QUORUM</dt> 
<dd>is not policy. Used only as flag meaning quorum integration</dd> 
<dt>SAM_RECOVERY_POLICY_QUORUM_QUIT</dt> 
<dd>same as <i>SAM_RECOVERY_POLICY_QUIT</i> but <b>sam_start (3)</b> will block until corosync becomes quorate and process will be terminated if quorum is lost.</dd> 
<dt>SAM_RECOVERY_POLICY_QUORUM_RESTART</dt> 
<dd>same as <i>SAM_RECOVERY_POLICY_RESTART</i> but <b>sam_start (3)</b> will block until corosync becomes quorate and process will be restarted if quorum is lost.</dd> 
<dt>SAM_RECOVERY_POLICY_CMAP</dt> 
<dd>is not policy. Used only as flag meaning cmap integration. It can be used with all previous policies. For backward compatibility, SAM_RECOVERY_POLICY_CONFDB with same meaning as <i>SAM_RECOVERY_POLICY_CMAP</i> is also provided.  </dd>
</dl>
<p>To perform event driven healthchecking, <b><a href="/docs/linux/man/3-sam_register/">sam_register</a>(3)</b> and <b><a href="/docs/linux/man/3-sam_start/">sam_start</a>(3)</b> functions must called. Event driven healthchecking causes the duplicate standby process running the SAM serve rto periodically request healthchecks from the active process.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>can happened in case of double initialization.</dd> 
<dt>CS_ERR_INVALID_PARAM</dt> 
<dd><i>recovery_policy</i> has invalid value.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_register/">sam_register</a></b>(3), <b><a href="/docs/linux/man/3-sam_start/">sam_start</a></b>(3), <b><a href="/docs/linux/man/3-sam_hc_callback_register/">sam_hc_callback_register</a></b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
