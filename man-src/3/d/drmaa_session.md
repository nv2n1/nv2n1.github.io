---

title: "drmaa_session(3)"
name: "drmaa_session"
section: "3"
letter: "d"
url: "/docs/linux/man/3-drmaa_session/"
description: "drmaa_init, drmaa_exit – Start/finish Grid Engine DRMAA session"
---

<p>drmaa_init, drmaa_exit – Start/finish Grid Engine DRMAA session</p> <h2>SYNOPSIS</h2>
<pre><code>#include "drmaa.h"
int drmaa_init(
const char *contact,
char *error_diagnosis,
size_t error_diag_len

);
int drmaa_exit(
char *error_diagnosis,
size_t error_diag_len

);</code></pre><h2>DESCRIPTION</h2> <h3>drmaa_init()</h3>
<p>The drmaa_init() function initializes the Grid Engine DRMAA API library for all threads of the process and creates a new DRMAA session. This routine must be called once before any other DRMAA call, except for <i>drmaa_version</i>(3), <i>drmaa_get_DRM_system</i>(3), and <i>drmaa_get_DRMAA_implementation</i>(3). Except for the above listed functions, no DRMAA functions may be called before the drmaa_init() function <i>completes</i>. Any DRMAA function which is called before the drmaa_init() function completes will return a DRMAA_ERRNO_NO_ACTIVE_SESSION error. <i>Contact</i> is an implementation dependent string which may be used to specify which Grid Engine cell to use. If <i>contact</i> is NULL, the default Grid Engine cell will be used. In the 1.0 implementation <i>contact</i> may have the following value: <b>session=</b><i>session_id</i><b>. To</b> <b>determine the session_id, the</b> <b></b><i>drmaa_get_contact</i>(3) function should be called after the session has already been initialized. By passing the <b>session=</b><i>session_id</i><b> string to the drmaa_init() function,</b> <b>instead of creating a new session, DRMAA will attempt to reconnect to the</b> <b>session indicated by the </b><i>session_id</i><b>. The result of reconnecting to a</b> <b>previous session is that all jobs previously submitted in that session </b><b>that</b> <b>are still running</b><b> will be available in the DRMAA session. Note, however,</b> <b>that jobs which ended before the call to drmaa_init() may not be available or</b> <b>may have no associated exit information or resource usage data.</b></p> <h3>drmaa_exit()</h3>
<p>The drmaa_exit() function closes the DRMAA session for all threads and must be called before process termination. The drmaa_exit() function may be called only once by a single thread in the process and may only be called after the drmaa_init() function has completed. Any DRMAA function, other than <i>drmaa_init</i>(3), which is called after the drmaa_exit() function completes will return a DRMAA_ERRNO_NO_ACTIVE_SESSION error.</p>
<p>The drmaa_exit() function does necessary clean up of the DRMAA session state, including unregistering from the <i>qmaster</i>(8). If the drmaa_exit() function is not called, the qmaster will store events for the DRMAA client until the connection times out, causing extra work for the qmaster and consuming system resources.</p>
<p>Submitted jobs are not affected by the drmaa_exit() function.</p> <h2>ENVIRONMENTAL VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell to be used. To address a Grid Engine cell Grid Engine uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which the sge_qmaster is expected to listen for communication requests. Most installations will use a services map entry instead to define that port.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, drmaa_init() and drmaa_exit() return DRMAA_ERRNO_SUCCESS. Other values indicate an error. Up to <i>error_diag_len</i> characters of error related diagnosis information is then provided in the buffer <i>error_diagnosis</i>.</p> <h2>ERRORS</h2>
<p>The drmaa_init() and drmaa_exit() functions can fail with:</p>
<dl> 
<dt><b>DRMAA_ERRNO_INTERNAL_ERROR</b></dt> 
<dd>Unexpected or internal DRMAA error, like system call failure, etc.</dd> 
<dt><b>DRMAA_ERRNO_DRM_COMMUNICATION_FAILURE</b></dt> 
<dd>Could not contact DRM system for this request.</dd> 
<dt><b>DRMAA_ERRNO_AUTH_FAILURE</b></dt> 
<dd>The specified request is not processed successfully due to authorization failure.</dd> 
<dt><b>DRMAA_ERRNO_INVALID_ARGUMENT</b></dt> 
<dd>The input value for an argument is invalid.</dd>
</dl>
<p>The drmaa_init() function can fail with:</p>
<dl> 
<dt><b>DRMAA_ERRNO_INVALID_CONTACT_STRING</b></dt> 
<dd>Initialization failed due to invalid contact string.</dd> 
<dt><b>DRMAA_ERRNO_DEFAULT_CONTACT_STRING_ERROR</b></dt> 
<dd>Could not use the default contact string to connect to DRM system.</dd> 
<dt><b>DRMAA_ERRNO_DRMS_INIT_FAILED</b></dt> 
<dd>Initialization failed due to failure to init DRM system.</dd> 
<dt><b>DRMAA_ERRNO_ALREADY_ACTIVE_SESSION</b></dt> 
<dd>Initialization failed due to existing DRMAA session.</dd> 
<dt><b>DRMAA_ERRNO_NO_MEMORY</b></dt> 
<dd>Failed allocating memory.</dd>
</dl>
<p>The drmaa_exit() function can fail with:</p>
<dl> 
<dt><b>DRMAA_ERRNO_NO_ACTIVE_SESSION</b></dt> 
<dd>Failed because there is no active session.</dd> 
<dt><b>DRMAA_ERRNO_DRMS_EXIT_ERROR</b></dt> 
<dd>DRM system disengagement failed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-drmaa_submit/">drmaa_submit</a></i>(3).</p>
