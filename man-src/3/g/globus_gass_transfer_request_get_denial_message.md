---

title: "globus_gass_transfer_request_get_denial_message(3)"
name: "globus_gass_transfer_request_get_denial_message"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gass_transfer_request_get_denial_message/"
description: "globus_gass_transfer_request – Request Handles"
---

<p>globus_gass_transfer_request – Request Handles</p>
<p> <br/> - Request Handles.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_gass_transfer_request_t Request handle.</p><h3>Enumerations</h3><p>enum globus_gass_transfer_request_type_t { GLOBUS_GASS_TRANSFER_REQUEST_TYPE_INVALID, GLOBUS_GASS_TRANSFER_REQUEST_TYPE_GET, GLOBUS_GASS_TRANSFER_REQUEST_TYPE_PUT, GLOBUS_GASS_TRANSFER_REQUEST_TYPE_APPEND } enum globus_gass_transfer_request_status_t { GLOBUS_GASS_TRANSFER_REQUEST_INVALID, GLOBUS_GASS_TRANSFER_REQUEST_STARTING, GLOBUS_GASS_TRANSFER_REQUEST_PENDING, GLOBUS_GASS_TRANSFER_REQUEST_FAILED, GLOBUS_GASS_TRANSFER_REQUEST_REFERRED, GLOBUS_GASS_TRANSFER_REQUEST_DENIED, GLOBUS_GASS_TRANSFER_REQUEST_DONE }</p><h3>Functions</h3><pre><code>globus_gass_transfer_request_type_t globus_gass_transfer_request_get_type (globus_gass_transfer_request_t request)
void * globus_gass_transfer_request_get_user_pointer (globus_gass_transfer_request_t request)
int globus_gass_transfer_request_set_user_pointer (globus_gass_transfer_request_t request, void *user_pointer)
globus_gass_transfer_request_status_t globus_gass_transfer_request_get_status (globus_gass_transfer_request_t request)
int globus_gass_transfer_request_get_referral (globus_gass_transfer_request_t request, globus_gass_transfer_referral_t *referral)
char * globus_gass_transfer_request_get_url (globus_gass_transfer_request_t request)
globus_size_t globus_gass_transfer_request_get_length (globus_gass_transfer_request_t request)
int globus_gass_transfer_request_set_type (globus_gass_transfer_request_t request, globus_gass_transfer_request_type_t type)
int globus_gass_transfer_request_set_url (globus_gass_transfer_request_t request, char *url)
void globus_gass_transfer_request_set_length (globus_gass_transfer_request_t request, globus_size_t length)
int globus_gass_transfer_request_get_denial_reason (globus_gass_transfer_request_t request)
char * globus_gass_transfer_request_get_denial_message (globus_gass_transfer_request_t request)
char * globus_gass_transfer_request_get_subject (globus_gass_transfer_request_t request)
int globus_gass_transfer_request_destroy (globus_gass_transfer_request_t request)</code></pre><h2>Detailed Description</h2>
<p>Request Handles.</p>
<p>Request Handles</p>

<p>Request handles are used by the GASS Transfer API to associate operations with a single file transfer request. Specifically, they are used to register multiple byte range buffers with a file transfer request, and to query the state of a transfer in-progress.</p>

<p>To implement a server, the request handle is populated by the protocol module implementation. The server may use the functions in this section to determine information about what the client is requesting.</p>

<p>To implement a client, the request handle should be queried after the blocking call or initial callback has been invoked to determine if the request has been authorized or referred, and after EOF, to determine whether the request has completed successfully.</p>

<p>A request handle contains a pointer which may be used by the handler of the request to store a pointer to arbitrary application-specific data.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_gass_transfer_request_status_t</b></h3>
<p>Request Status</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_INVALID </i></b></dt> 
<dd>Handle is no longer valid</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_STARTING </i></b></dt> 
<dd>Initial connection and authorization is not yet completed</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_PENDING </i></b></dt> 
<dd>Request is authorized.</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_FAILED </i></b></dt> 
<dd>Request failed due to protocol error or client or server aborting the request</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_REFERRED </i></b></dt> 
<dd>Request can not be processed by this server, referred to another URL or URLs</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_DENIED </i></b></dt> 
<dd>The server denied this request</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_DONE </i></b></dt> 
<dd>All callbacks have completed</dd>
</dl> <h3>enum <b>globus_gass_transfer_request_type_t</b></h3>
<p>Type of operation associated with a request handle.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_TYPE_INVALID </i></b></dt> 
<dd>Handle no longer valid</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_TYPE_GET </i></b></dt> 
<dd>A get request</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_TYPE_PUT </i></b></dt> 
<dd>A put request</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_REQUEST_TYPE_APPEND </i></b></dt> 
<dd>An append request</dd>
</dl> <h2>Function Documentation</h2> <h3>int globus_gass_transfer_request_destroy (<b>globus_gass_transfer_request_t</b> request)</h3>
<p>Destroy a request handle.</p>

<p>This function destroys the caller's reference to a request handle. It must be called for all request handles which are created by calling functions in the &quot;@ref globus_gass_transfer_client&quot; or &quot;@ref globus_gass_transfer_server&quot; sections of this manual. After calling the function, the caller must not attempt to use the request handle for any purpose.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request to destroy.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The request handle reference was successfully destroyed.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> Either an invalid request handle or one which is actively being used was passed to this function as the <i>request</i> parameter.</p> <h3>char * globus_gass_transfer_request_get_denial_message (<b>globus_gass_transfer_request_t</b> request)</h3>
<p>Get an string describing why a request was denied.</p>

<p>This function queries a request which was denied by a server to determine why it was denied. The denial reason will be expressed as a response string. The string must be freed by the caller.</p>

<p><b>Parameters</b></p>
<p><i>request</i> A handle to the request to query.</p>
<p><b>Returns</b></p>
<p>A string indicating why the request was denied. If the request handle is invalid or the request was not denied, then this function returns GLOBUS_NULL.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_request_get_denial_reason()</b></p> <h3>int globus_gass_transfer_request_get_denial_reason (<b>globus_gass_transfer_request_t</b> request)</h3>
<p>Get an integer code describing why the request was denied.</p>

<p>This function queries a request which was denied by a server to determine why it was denied. The denial reason will be expressed in a protocol-specific response code. Knowledge of the protocol is needed to understand this response.</p>

<p><b>Parameters</b></p>
<p><i>request</i> A handle to the request to query.</p>
<p><b>Returns</b></p>
<p>A protocol-specific integer indicating why the request was denied. If the request handle is invalid or the request was not denied, then this function returns 0.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_request_get_denial_message()</b></p> <h3>globus_size_t globus_gass_transfer_request_get_length (<b>globus_gass_transfer_request_t</b> request)</h3>
<p>Get the length of a file to be transferred using GASS.</p>

<p>This function queries the request handle to determine the amount of data that will be transferred to copy the URL. The length may be <i>GLOBUS_GASS_TRANSFER_LENGTH_UNKNOWN</i> if the sender can not determine the length before making or authorizing the request.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request to query.</p>
<p><b>Returns</b></p>
<p>The length of the file located at the request's URL, or <i>GLOBUS_GASS_TRANSFER_LENGTH_UNKNOWN</i> if that cannot be determined.</p> <h3>int globus_gass_transfer_request_get_referral (<b>globus_gass_transfer_request_t</b> request, globus_gass_transfer_referral_t * referral)</h3>
<p>Extract referral information from a request handle.</p>

<p>This function queries the request handle to determine any referral information that it contains. This function should only be called on request handles in the GLOBUS_GASS_TRANSFER_REQUEST_REFERRED state. If no referral information is stored in the request handle, then the referral will be initialized to an empty referral. The referral must be destroyed by calling <b>globus_gass_transfer_referral_destroy()</b> by the caller.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request handle to query.
<br/>
<i>referral</i> A pointer to an uninitialized referral structure. It will be populated by calling this function.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The referral was successfully extracted from the request handle.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The referral pointer was GLOBUS_NULL;</p> <h3><b>globus_gass_transfer_request_status_t</b> globus_gass_transfer_request_get_status (<b>globus_gass_transfer_request_t</b> request)</h3>
<p>Check the status of a request.</p>

<p>This function queries a request to determine the status of the request. This function should be called after EOF has been reached, or after the initial get, put, or append has returned or had it's callback function called to determine if it is possible to proceed, or whether the file transfer was successfully processed.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request handle to query.</p>
<p><b>Returns</b></p>
<p>A <b>globus_gass_transfer_request_status_t</b> indicating the current status of the request.</p> <h3>char * globus_gass_transfer_request_get_subject (<b>globus_gass_transfer_request_t</b> request)</h3>
<p>Get the subject string associated with a request.</p>

<p>This function queries a request handle to determine the subject identity of the client who initiated the request. The string must not be freed by the caller.</p>

<p><b>Parameters</b></p>
<p><i>request</i> A handle to the request to query.</p>
<p><b>Returns</b></p>
<p>A string containing the request initiator's subject identity. If the request handle is invalid or a credential was not used to initiate the request, this value will be GLOBUS_NULL.</p> <h3><b>globus_gass_transfer_request_type_t</b> globus_gass_transfer_request_get_type (<b>globus_gass_transfer_request_t</b> request)</h3>
<p>Determine the type of a request.</p>

<p>This function is used by GASS server implementations to discover what type of operation the client is requesting for an URL.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request to query.</p>
<p><b>Returns</b></p>
<p>The <b>type</b> of the request.</p> <h3>char * globus_gass_transfer_request_get_url (<b>globus_gass_transfer_request_t</b> request)</h3>
<p>Get the URL from a request handle.</p>

<p>This function queries the request handle to determine the URL associated with the request. This function is intended to be useful to GASS server implementors.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request handle to query.</p>
<p><b>Returns</b></p>
<p>A pointer to the URL, or GLOBUS_NULL if the request handle is invalid. The string which is returned must not be freed by the caller. It may not be accessed after the request has been destroyed.</p> <h3>void * globus_gass_transfer_request_get_user_pointer (<b>globus_gass_transfer_request_t</b> request)</h3>
<p>Get the user pointer associated with a request</p>

<p>This function extracts the user pointer from a request handle. The user-pointer may be used by the application which is generating or servicing the request to store a pointer to any application-specific piece of data.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request to query.</p>
<p><b>Returns</b></p>
<p>The user pointer's value.</p> <h3>void globus_gass_transfer_request_set_length (<b>globus_gass_transfer_request_t</b> request, globus_size_t length)</h3>
<p>Set the length of a transfer associated request handle.</p>

<p>This function modifies the given request handle so that it's length field is set to give length parameter.</p>

<p>This function must only be called by protocol modules when constructing a request handle when receiving the response to a get request. This function can only be called once per request handle.</p>

<p><b>Parameters</b></p>
<p><i>request</i> A handle to the request to modify.
<br/>
<i>length</i> The length of the file request.</p> <h3>int globus_gass_transfer_request_set_type (<b>globus_gass_transfer_request_t</b> request, <b>globus_gass_transfer_request_type_t</b> type)</h3>
<p>Set the type of a request.</p>

<p>This function modifies a request handle by setting the type of operation that it is being used for. This function may only be called once per handle, and only from a GASS protocol module implementation.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request handle to modify.
<br/>
<i>type</i> The type of operation that this request handle will be used for.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The request handle's type has been set.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> The request handle was invalid or it's type was already set. The request handle was not modified.</p>
<p><b>Note</b></p>
<p>Only GASS Protocol modules may call this function.</p> <h3>int globus_gass_transfer_request_set_url (<b>globus_gass_transfer_request_t</b> request, char * url)</h3>
<p>Set the URL to which a request handle refers.</p>

<p>This function modifies the given request handle so that it's URL field is set to string pointed to by <i>url</i>.</p>

<p>No copy is made of the string, so the caller must not free it. It must be allocated by calling one of the memory allocators in globus_libc, as it will be freed when the request handle is destroyed.</p>

<p>This function must only be called by protocol modules when constructing a request handle when accepting a new request. This function can only be called once per request handle.</p>

<p><b>Parameters</b></p>
<p><i>request</i> A handle to the request to modify.
<br/>
<i>url</i> A string containing the URL that this request will be associated with.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The URL was set for the request handle.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> The request handle was invalid, or the URL had already been set.</p> <h3>int globus_gass_transfer_request_set_user_pointer (<b>globus_gass_transfer_request_t</b> request, void * user_pointer)</h3>
<p>Set the user pointer associated with a request handle.</p>

<p>This function sets the user pointer from a request handle. The user-pointer may be used by the application which is generating or servicing the request to store a pointer to any application-specific piece of data.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request to modify.
<br/>
<i>user_pointer</i> The new value of the user pointer for the request.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCES</i> The user pointer's value was set.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> An invalid request handle was passed to this function</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gass_transfer from the source code.</p>
