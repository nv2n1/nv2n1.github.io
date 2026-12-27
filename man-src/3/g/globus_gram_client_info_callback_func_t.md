---

title: "globus_gram_client_info_callback_func_t(3)"
name: "globus_gram_client_info_callback_func_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gram_client_info_callback_func_t/"
description: "globus_gram_client_callback – Job state callbacks"
---

<p>globus_gram_client_callback – Job state callbacks</p>
<p> <br/> - Job state callbacks.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_gram_client_job_info_s Extensible job information structure.</p><h3>Typedefs</h3><pre><code>typedef void(* globus_gram_client_callback_func_t) (void *user_callback_arg, char *job_contact, int state, int errorcode)
Signature for GRAM state notification callback functions. typedef struct globus_gram_client_job_info_s globus_gram_client_job_info_t
Extensible job information structure. typedef void(* globus_gram_client_info_callback_func_t) (void *user_callback_arg, const char *job_contact, globus_gram_client_job_info_t *job_info)
Signature for GRAM state notification callback functions with extension support. typedef void(* globus_gram_client_nonblocking_func_t) (void *user_callback_arg, globus_gram_protocol_error_t operation_failure_code, const char *job_contact, globus_gram_protocol_job_state_t job_state, globus_gram_protocol_error_t job_failure_code)
Signature for callbacks signalling completion of non-blocking GRAM requests.</code></pre><h3>Functions</h3><p>int globus_gram_client_callback_allow (globus_gram_client_callback_func_t callback_func, void *user_callback_arg, char **callback_contact) Begin listening for job state change callbacks. int globus_gram_client_info_callback_allow (globus_gram_client_info_callback_func_t callback_func, void *user_callback_arg, char **callback_contact) Begin listening for job state change callbacks. int globus_gram_client_callback_disallow (char *callback_contact) Stop listening for job state change callbacks.</p><h2>Detailed Description</h2>
<p>Job state callbacks.</p>

 <h2>Typedef Documentation</h2> <h3>typedef void(* globus_gram_client_callback_func_t) (void *user_callback_arg, char *job_contact, int state, int errorcode)</h3>
<p>Signature for GRAM state notification callback functions. The <b>globus_gram_client_callback_func_t</b> type describes the function signature for job state callbacks. A pointer to a function of this type is passed to the <b>globus_gram_client_callback_allow()</b> function to create a callback contact. The contact string can be passed to <b>globus_gram_client_job_request()</b> or <b>globus_gram_client_job_callback_register()</b> to let the job management service know to where to send information on GRAM job state changes.</p>

<p><b>Parameters</b></p>
<p><i>user_callback_arg</i> A pointer to application-specific data.
<br/>
<i>job_contact</i> A string containing the job contact. This string indicates which job this callback is referring to. It should in most cases match the return value <i>job_contact</i> from a call to <b>globus_gram_client_job_request()</b> or in the <i>job_contact</i> parameter to the <b>globus_gram_client_nonblocking_func_t</b> used with <b>globus_gram_client_register_job_request()</b>. However, in some cases, the port number in the job contact URL may change if the job manager is restarted.
<br/>
<i>state</i> The new state (one of the #globus_gram_protocol_job_state_t values) of the job.
<br/>
<i>errorcode</i> The error code if the <i>state</i> parameter is equal to GLOBUS_GRAM_PROTOCOL_JOB_STATE_FAILED.</p> <h3>typedef void(* globus_gram_client_info_callback_func_t) (void *user_callback_arg, const char *job_contact, <b>globus_gram_client_job_info_t</b> *job_info)</h3>
<p>Signature for GRAM state notification callback functions with extension support. The <b>globus_gram_client_info_callback_func_t</b> type describes the function signature for job state callbacks that carry any GRAM protocol extensions beyond the set used in GRAM2. A pointer to a function of this type is passed to the <b>globus_gram_client_info_callback_allow()</b> function to create a callback contact that can handle extensions. The contact string can be passed to <b>globus_gram_client_job_request()</b> or <b>globus_gram_client_job_callback_register()</b> to let the job management service know to where to send information on GRAM job state changes.</p>

<p><b>Parameters</b></p>
<p><i>user_callback_arg</i> Application-specific callback information.
<br/>
<i>job_contact</i> Job this information is related to
<br/>
<i>job_info</i> Job state and extensions</p>
<p><b>See also</b></p>
<p><b>globus_gram_client_info_callback_allow()</b></p> <h3>typedef struct <b>globus_gram_client_job_info_s</b> <b>globus_gram_client_job_info_t</b></h3>
<p>Extensible job information structure. The <b>globus_gram_client_job_info_t</b> data type is used to pass protocol extensions along with the standard job status information included in the GRAM2 protocol. This structure contains the information returned in job state callbacks plus a hash table of extension entries that contain #globus_gram_protocol_extension_t name-value pairs.</p> <h3>typedef void(* globus_gram_client_nonblocking_func_t) (void *user_callback_arg, globus_gram_protocol_error_t operation_failure_code, const char *job_contact, globus_gram_protocol_job_state_t job_state, globus_gram_protocol_error_t job_failure_code)</h3>
<p>Signature for callbacks signalling completion of non-blocking GRAM requests. The <b>globus_gram_client_info_callback_func_t</b> type describes the function signature for callbacks which indicate that a GRAM operation has completed. A pointer to a function of this type is passed to the following functions:</p>
<ul> <li><b>globus_gram_client_register_job_request()</b></li> <li><b>globus_gram_client_register_job_cancel()</b></li> <li><b>globus_gram_client_register_job_status()</b></li> <li><b>globus_gram_client_register_job_refresh_credentials()</b></li> <li><b>globus_gram_client_register_job_signal()</b></li> <li><b>globus_gram_client_register_job_callback_registration()</b></li> <li><b>globus_gram_client_register_job_callback_unregistration()</b></li> <li><b>globus_gram_client_register_ping()</b></li>
</ul>
<p><b>Parameters</b></p>
<p><i>user_callback_arg</i> Application-specific callback information.
<br/>
<i>operation_failure_code</i> The result of the nonblocking operation , indicating whether the operation was processed by the job manager successfully or not.
<br/>
<i>job_contact</i> A string containing the job contact associated with this non-blocking operation.
<br/>
<i>job_state</i> The state (one of the #globus_gram_protocol_job_state_t values) of the job related to this non-blocking operation.
<br/>
<i>job_failure_code</i> The error code of the job request if the job_state parameter is GLOBUS_GRAM_PROTOCOL_JOB_STATE_FAILED. Otherwise, its value is undefined.</p> <h2>Function Documentation</h2> <h3>int globus_gram_client_callback_allow (<b>globus_gram_client_callback_func_t</b> callback_func, void * user_callback_arg, char ** callback_contact)</h3>
<p>Begin listening for job state change callbacks. The <b>globus_gram_client_callback_allow()</b> function initializes a GRAM protocol service in the current process which will process job state updates from GRAM Job Managers. The URL to contact this service is returned and may be used with the <b>globus_gram_client_job_request()</b> or globus_gram_client_callback_register() family of functions.</p>

<p><b>Parameters</b></p>
<p><i>callback_func</i> A pointer to a function to call when a new job state update is received.
<br/>
<i>user_callback_arg</i> A pointer to application-specific data which is passed to the function pointed to by <i>callback_func</i> as its <i>user_callback_arg</i> parameter.
<br/>
<i>callback_contact</i> An output parameter that points to a string that will be allocated and set to the URL that the GRAM callback listener is waiting on.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_client_callback_allow()</b> returns <i>GLOBUS_SUCCESS</i> opens a TCP port to accept job state updates and modifies the value pointed to by the <i>callback_contact</i> parameter as described above. If an error occurs, <b>globus_gram_client_callback_allow()</b> returns an integer error code.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NULL_PARAMETER</i> Null parameter
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_REQUEST</i> Invalid request
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_MALLOC_FAILED</i> Out of memory
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NO_RESOURCES</i> No resources</p> <h3>int globus_gram_client_callback_disallow (char * callback_contact)</h3>
<p>Stop listening for job state change callbacks. The <b>globus_gram_client_callback_disallow()</b> function stops the GRAM protocol handler associated with a callback contact from receiving further messages. After this function returns, no further callbacks for this contact will be called. Furthermore, the network port associated with the protocol handler will be released.</p>

<p>This function can only be used to disable a callback contact created in the current process.</p>

<p><b>Parameters</b></p>
<p><i>callback_contact</i> A callback contact string that refers to a protocol handler in the current process.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_client_callback_disallow()</b> returns <i>GLOBUS_SUCCESS</i>, closes the network port associated with the <i>callback_contact</i> parameter and stops further callbacks from occurring. If an error occurs, <b>globus_gram_client_callback_disallow()</b> returns an integer error code.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_CALLBACK_NOT_FOUND</i> Callback not found</p> <h3>int globus_gram_client_info_callback_allow (<b>globus_gram_client_info_callback_func_t</b> callback_func, void * user_callback_arg, char ** callback_contact)</h3>
<p>Begin listening for job state change callbacks. The <b>globus_gram_client_info_callback_allow()</b> function initializes a GRAM protocol service in the current process which will process job state updates from GRAM Job Managers. The URL to contact this service is returned and may be used with the <b>globus_gram_client_job_request_with_info()</b> or <b>globus_gram_client_register_job_status_with_info()</b> family of functions.</p>

<p><b>Parameters</b></p>
<p><i>callback_func</i> A pointer to a function to call when a new job state update is received. The function signature of this parameter supports GRAM protocol extensions.
<br/>
<i>user_callback_arg</i> A pointer to application-specific data which is passed to the function pointed to by <i>callback_func</i> as its <i>user_callback_arg</i> parameter.
<br/>
<i>callback_contact</i> An output parameter that points to a string that will be allocated and set to the URL that the GRAM callback listener is waiting on.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_client_callback_allow()</b> returns <i>GLOBUS_SUCCESS</i> opens a TCP port to accept job state updates and modifies the value pointed to by the <i>callback_contact</i> parameter as described above. If an error occurs, <b>globus_gram_client_callback_allow()</b> returns an integer error code.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NULL_PARAMETER</i> Null parameter
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_REQUEST</i> Invalid request
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_MALLOC_FAILED</i> Out of memory
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NO_RESOURCES</i> No resources</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gram_client from the source code.</p>
