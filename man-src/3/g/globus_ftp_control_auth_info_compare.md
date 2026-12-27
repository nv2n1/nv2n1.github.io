---

title: "globus_ftp_control_auth_info_compare(3)"
name: "globus_ftp_control_auth_info_compare"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_control_auth_info_compare/"
description: "globus_ftp_control_client – GridFTP Control Client"
---

<p>globus_ftp_control_client – GridFTP Control Client</p>
<p> <br/> - Control Client.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>globus_result_t globus_ftp_control_handle_init (globus_ftp_control_handle_t *handle) Initialize a globus ftp handle. globus_result_t globus_ftp_control_handle_destroy (globus_ftp_control_handle_t *handle) Destroy a globus ftp handle. globus_result_t globus_ftp_control_connect (globus_ftp_control_handle_t *handle, char *host, unsigned short port, globus_ftp_control_response_callback_t callback, void *callback_arg) Create a new control connection to an FTP server. globus_result_t globus_ftp_control_response_destroy (globus_ftp_control_response_t *response) Free the memory associated with a response. globus_result_t globus_ftp_control_response_copy (globus_ftp_control_response_t *src, globus_ftp_control_response_t *dest) Copy a response structure. globus_result_t globus_ftp_control_authenticate (globus_ftp_control_handle_t *handle, globus_ftp_control_auth_info_t *auth_info, globus_bool_t use_auth, globus_ftp_control_response_callback_t callback, void *callback_arg) Authenticate the user to the FTP server. globus_result_t globus_ftp_control_authenticate_ex (globus_ftp_control_handle_t *handle, globus_ftp_control_auth_info_t *auth_info, globus_bool_t use_auth, globus_ftp_control_response_callback_t callback, void *callback_arg) Authenticate the user to the FTP server. globus_result_t globus_ftp_control_send_command (globus_ftp_control_handle_t *handle, const char *cmdspec, globus_ftp_control_response_callback_t callback, void *callback_arg,...) Send an FTP protocol command. globus_result_t globus_ftp_control_abort (globus_ftp_control_handle_t *handle, globus_ftp_control_response_callback_t callback, void *callback_arg) Send a GridFTP ABORT. globus_result_t globus_ftp_control_quit (globus_ftp_control_handle_t *handle, globus_ftp_control_response_callback_t callback, void *callback_arg) Send a GridFTP QUIT. globus_result_t globus_ftp_control_force_close (globus_ftp_control_handle_t *handle, globus_ftp_control_response_callback_t callback, void *callback_arg) Force a control connection to close. globus_result_t globus_ftp_control_auth_info_init (globus_ftp_control_auth_info_t *auth_info, gss_cred_id_t credential_handle, globus_bool_t encrypt, char *user, char *password, char *account, char *subject) Initialize authentication information. int globus_ftp_control_auth_info_compare (globus_ftp_control_auth_info_t *auth_info_1, globus_ftp_control_auth_info_t *auth_info_2) Compare authentication information. globus_result_t globus_ftp_control_client_get_connection_info_ex (globus_ftp_control_handle_t *handle, globus_ftp_control_host_port_t *local_info, globus_ftp_control_host_port_t *remote_info) Not documented yet. globus_result_t globus_ftp_control_ipv6_allow (globus_ftp_control_handle_t *handle, globus_bool_t allow) Not documented yet.</p><h2>Detailed Description</h2>
<p>Control Client.</p>

 <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_control_abort (globus_ftp_control_handle_t * handle, <b>globus_ftp_control_response_callback_t</b> callback, void * callback_arg)</h3>
<p>Send a GridFTP ABORT. This function is used to send the ABORT message to the FTP server. The ABORT message is sent out-of-band, and terminates any current data transfer in progress.</p>

<p>As a result of the ABORT, the data channels used by this control channel will be closed. The data command callback will be issued with either a completion reply, or a transfer aborted reply. The ABORT callback will also be invoked, with the server's response to the abort command.</p>

<p>Any attempts to register buffers for read or write after an ABORT has been sent will fail with a &quot;no transfer in progress&quot; error.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> A pointer to a GridFTP control handle. The ABORT command is issued to the server over the control channel associated with this handle.
<br/>
<i>callback</i> The function to be called once the authentication process is complete or when an error occurs.
<br/>
<i>callback_arg</i> User supplied argument to the callback function</p>
<p><b>Returns</b></p> <ul> <li>Success</li> <li>Null handle</li> <li>No transfer in progress</li>
</ul> <p><b>Callback errors:</b></p> 
<ul> <li>success</li> <li>protocol error</li> <li>eof</li>
</ul> <p><b>Expected callback response values:</b></p> 
<ul> <li>226 Abort successful.</li> <li>500 Syntax error, command unrecognized.</li>
</ul> <p><b>Note</b></p>
<p>The server may send other responses.</p> <h3>int globus_ftp_control_auth_info_compare (<b>globus_ftp_control_auth_info_t</b> * auth_info_1, <b>globus_ftp_control_auth_info_t</b> * auth_info_2)</h3>
<p>Compare authentication information. This is helper function compares two authentication information structures and return zero if the two structures are deemed equal and a non-zero value otherwise.</p>

<p><b>Parameters</b></p>
<p><i>auth_info_1</i> The first authentication structure
<br/>
<i>auth_info_2</i> The second authentication structure</p>
<p><b>Returns</b></p> <ul> <li>0 if the structures are equal</li> <li>!0 if the structures differ or an error occurred</li>
</ul> <h3>globus_result_t globus_ftp_control_auth_info_init (<b>globus_ftp_control_auth_info_t</b> * auth_info, gss_cred_id_t credential_handle, globus_bool_t encrypt, char * user, char * password, char * account, char * subject)</h3>
<p>Initialize authentication information. This is helper function initializes a authentication information structure with the values contained in the second to fifth arguments, which may be GLOBUS_NULL. No memory is allocated in this function.</p>

<p><b>Parameters</b></p>
<p><i>auth_info</i> The authentication structure to initialize.
<br/>
<i>credential_handle</i> The credential to use for authentication. This may be GSS_C_NO_CREDENTIAL to use the user's default credential.
<br/>
<i>encrypt</i> Boolean whether or not to encrypt the control channel for this handle.
<br/>
<i>user</i> The user name
<br/>
<i>password</i> The password for the user name
<br/>
<i>account</i> The account for the user name/password
<br/>
<i>subject</i> The GSSAPI subject name</p>
<p><b>Returns</b></p> <ul> <li>Error object</li> <li>GLOBUS_SUCCESS</li>
</ul> <h3>globus_result_t globus_ftp_control_authenticate (globus_ftp_control_handle_t * handle, <b>globus_ftp_control_auth_info_t</b> * auth_info, globus_bool_t use_auth, <b>globus_ftp_control_response_callback_t</b> callback, void * callback_arg)</h3>
<p>Authenticate the user to the FTP server. This will perform the authentication handshake with the FTP server. Depending on which parameters are non-NULL, the authentication may involve GSSAPI credentials, a username, a password, and an account name.</p>

<p><b>Note</b></p>
<p>Do we want to add attribute arguments for:</p><ul> <li>specifying type of delegation</li> <li>gsswrap control messages for integrity or confidentiality</li>
</ul> <p><b>Parameters</b></p>
<p><i>handle</i> A pointer to a unauthenticated GridFTP control handle. In the case of GSS authentication the GSS security context is stored in this structure.
<br/>
<i>auth_info</i> This structure is used to pass the following information:</p><ul> <li>user The user's name for login purposes. If this string is &quot;anonymous&quot;, &quot;ftp&quot;, GLOBUS_NULL or &quot;:globus-mapping:&quot; then the password argument is optional. If this string is GLOBUS_NULL or &quot;:globus-mapping:&quot; and gss_auth is true then the users login is looked by the FTP server host.</li> <li>password The password for the above user argument. If the user argument is &quot;anonymous&quot; or &quot;ftp&quot; or if gss_auth is true this string may be GLOBUS_NULL.  </li> <li>account This parameter is optional. If not used it should be set to GLOBUS_NULL. It might be needed by firewalls.</li> <li>auth_gssapi_subject The GSSAPI subject name of the server you are connecting to. If this is GLOBUS_NULL, and the gss_auth parameter is set to GLOBUS_TRUE, then the name will default to the host name.</li>
</ul>
<p><i>use_auth</i> If set to GLOBUS_TRUE the above argument indicates that GSS authentication should be used, otherwise cleartext user/password authentication is used. <br/> <i>callback</i> The function to be called once the authentication process is complete or when an error occurs. <br/> <i>callback_arg</i> User supplied argument to the callback function</p> <p><b>Returns</b></p> <ul> <li>success</li> <li>Null handle</li> <li>Invalid handle</li> <li>Handle already authenticated</li>
</ul> <p><b>Callback errors:</b></p> 
<ul> <li>success</li> <li>authentication failed</li> <li>protocol error</li> <li>eof</li>
</ul> <p><b>Expected callback response values:</b></p> 
<ul> <li>230 User logged in, proceed.</li> <li>232 User logged in, authorized by security data exchange.</li> <li>234 Security data exchange complete.</li> <li>331 User name okay, need password.</li> <li>332 Need account for login.</li> <li>336 Username okay, need password. Challenge is &quot;....&quot;</li> <li>431 Need some unavailable resource to process security.</li> <li>500 Syntax error, command unrecognized.</li> <li>530 Not logged in.</li>
</ul> <p><b>Note</b></p>
<p>The server may send other responses.</p>
<p>The function <b>globus_ftp_control_authenticate_ex()</b> is identical except that the auth_info-&gt;req_flags is used. If delegation flags or any flags other than GSS_C_MUTUAL_FLAG and GSS_C_CONF_FLAG are desired, they must be set explicitly. It is the caller's responsibility to ensure that req_flags only contains valid flags.</p> <h3>globus_result_t globus_ftp_control_authenticate_ex (globus_ftp_control_handle_t * handle, <b>globus_ftp_control_auth_info_t</b> * auth_info, globus_bool_t use_auth, <b>globus_ftp_control_response_callback_t</b> callback, void * callback_arg)</h3>
<p>Authenticate the user to the FTP server. This will perform the authentication handshake with the FTP server. Depending on which parameters are non-NULL, the authentication may involve GSSAPI credentials, a username, a password, and an account name.</p>

<p><b>Note</b></p>
<p>Do we want to add attribute arguments for:</p><ul> <li>specifying type of delegation</li> <li>gsswrap control messages for integrity or confidentiality</li>
</ul> <p><b>Parameters</b></p>
<p><i>handle</i> A pointer to a unauthenticated GridFTP control handle. In the case of GSS authentication the GSS security context is stored in this structure.
<br/>
<i>auth_info</i> This structure is used to pass the following information:</p><ul> <li>user The user's name for login purposes. If this string is &quot;anonymous&quot;, &quot;ftp&quot;, GLOBUS_NULL or &quot;:globus-mapping:&quot; then the password argument is optional. If this string is GLOBUS_NULL or &quot;:globus-mapping:&quot; and gss_auth is true then the users login is looked by the FTP server host.</li> <li>password The password for the above user argument. If the user argument is &quot;anonymous&quot; or &quot;ftp&quot; or if gss_auth is true this string may be GLOBUS_NULL.  </li> <li>account This parameter is optional. If not used it should be set to GLOBUS_NULL. It might be needed by firewalls.</li> <li>auth_gssapi_subject The GSSAPI subject name of the server you are connecting to. If this is GLOBUS_NULL, and the gss_auth parameter is set to GLOBUS_TRUE, then the name will default to the host name.</li>
</ul>
<p><i>use_auth</i> If set to GLOBUS_TRUE the above argument indicates that GSS authentication should be used, otherwise cleartext user/password authentication is used. <br/> <i>callback</i> The function to be called once the authentication process is complete or when an error occurs. <br/> <i>callback_arg</i> User supplied argument to the callback function</p> <p><b>Returns</b></p> <ul> <li>success</li> <li>Null handle</li> <li>Invalid handle</li> <li>Handle already authenticated</li>
</ul> <p><b>Callback errors:</b></p> 
<ul> <li>success</li> <li>authentication failed</li> <li>protocol error</li> <li>eof</li>
</ul> <p><b>Expected callback response values:</b></p> 
<ul> <li>230 User logged in, proceed.</li> <li>232 User logged in, authorized by security data exchange.</li> <li>234 Security data exchange complete.</li> <li>331 User name okay, need password.</li> <li>332 Need account for login.</li> <li>336 Username okay, need password. Challenge is &quot;....&quot;</li> <li>431 Need some unavailable resource to process security.</li> <li>500 Syntax error, command unrecognized.</li> <li>530 Not logged in.</li>
</ul> <p><b>Note</b></p>
<p>The server may send other responses.</p>
<p>The function <b>globus_ftp_control_authenticate_ex()</b> is identical except that the auth_info-&gt;req_flags is used. If delegation flags or any flags other than GSS_C_MUTUAL_FLAG and GSS_C_CONF_FLAG are desired, they must be set explicitly. It is the caller's responsibility to ensure that req_flags only contains valid flags.</p> <h3>globus_result_t globus_ftp_control_connect (globus_ftp_control_handle_t * handle, char * host, unsigned short port, <b>globus_ftp_control_response_callback_t</b> callback, void * callback_arg)</h3>
<p>Create a new control connection to an FTP server. This function is used to initiate an FTP control connection. It creates the socket to the FTP server. When the connection is made to the server, and the server's identification string is received, the callback function will be invoked.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> A pointer to a initialized FTP control handle. This handle will be used for all subsequent FTP control operations.
<br/>
<i>host</i> The hostname of the FTP server.
<br/>
<i>port</i> The TCP port number of the FTP server.
<br/>
<i>callback</i> A function to be called once the connection to the server is established, and a response has been read.
<br/>
<i>callback_arg</i> Parameter to the callback function.</p>
<p><b>Returns</b></p> <ul> <li>success</li> <li>Null handle</li> <li>Null host</li> <li>Illegal port number</li> <li>Null callback</li> <li>Cannot resolve hostname</li> <li>Cannot create socket</li>
</ul> <p><b>Callback errors:</b></p> 
<ul> <li>success</li> <li>connection refused</li> <li>protocol error</li> <li>eof</li>
</ul> <p><b>Expected callback response values:</b></p> 
<ul> <li>120 Service ready in nnn minutes.</li> <li>220 Service ready for new user.</li> <li>421 Service not available, closing control connection.</li> <li>500 Syntax error, command unrecognized.</li>
</ul> <p><b>Note</b></p>
<p>The server may send other responses.</p> <h3>globus_result_t globus_ftp_control_force_close (globus_ftp_control_handle_t * handle, <b>globus_ftp_control_response_callback_t</b> callback, void * callback_arg)</h3>
<p>Force a control connection to close. Force a close of the control connection without waiting for outstanding commands to complete and without sending QUIT.</p>

<p>This function is used to close the control channel to the FTP server. Once the final response callback passed to this function is invoked, the control handle can no longer be used for any GridFTP control operations.</p>

<p><b>Note</b></p>
<p>Since this function waits until all other callbacks are completed before calling it's own callback it may not be called in a blocking fashion from another callback.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> A pointer to a GridFTP control handle. The quit message is issued to the server over the control channel associated with this handle.
<br/>
<i>callback</i> The function to be called once the authentication process is complete or when an error occurs.
<br/>
<i>callback_arg</i> User supplied argument to the callback function</p>
<p><b>Returns</b></p> <ul> <li>Success</li> <li>Null handle</li>
</ul> <p><b>Callback errors:</b></p> 
<ul> <li>success</li> <li>failure</li>
</ul> <p><b>Expected callback response values:</b></p> 
<dl> 
<dt>•</dt> 
<dd>GLOBUS_NULL</dd>
</dl> <h3>globus_result_t globus_ftp_control_handle_destroy (globus_ftp_control_handle_t * handle)</h3>
<p>Destroy a globus ftp handle. This function will free up all dynamically allocated memory associated with a given globus ftp handle. It will also remove the handle from a list used by the module activation/deactivation functions. This function should only be called after a call to either globus_ftp_control_force_close or globus_ftp_control_quit.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to destroy.</p>
<p><b>Returns</b></p> <ul> <li>success</li> <li>invalid handle</li> <li>handle is still in connected state</li>
</ul> <h3>globus_result_t globus_ftp_control_handle_init (globus_ftp_control_handle_t * handle)</h3>
<p>Initialize a globus ftp handle. This function will set up (i.e. initialize all mutexes and variables) a globus ftp handle. It will also enter the handle in a list used by the module activation/deactivation functions.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle to initialize.</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>error object</li>
</ul> <h3>globus_result_t globus_ftp_control_quit (globus_ftp_control_handle_t * handle, <b>globus_ftp_control_response_callback_t</b> callback, void * callback_arg)</h3>
<p>Send a GridFTP QUIT. This function is used to close the control channel to the FTP server. There should be no transfer commands in progress when this is called. Once the final response callback passed to this function is invoked, the control handle can no longer be used for any GridFTP control operations.</p>

<p><b>Note</b></p>
<p>Need to further define behavior for when a QUIT happens during a transfer or command is in progress.</p>
<p>Since this function waits until all other callbacks are completed before calling it's own callback it may not be called in a blocking fashion from another callback.</p> <p><b>Parameters</b></p>
<p><i>handle</i> A pointer to a GridFTP control handle. The quit message is issued to the server over the control channel associated with this handle.
<br/>
<i>callback</i> The function to be called once the authentication process is complete or when an error occurs.
<br/>
<i>callback_arg</i> User supplied argument to the callback function</p>
<p><b>Returns</b></p> <ul> <li>Success</li> <li>Null handle</li> <li>Command in progress</li>
</ul> <p><b>Callback errors:</b></p> 
<ul> <li>success</li> <li>protocol error</li> <li>eof</li>
</ul> <p><b>Expected callback response values:</b></p> 
<ul> <li>221 Service closing control connection.</li> <li>500 Syntax error, command unrecognized.</li>
</ul> <p><b>Note</b></p>
<p>The server may send other responses.</p> <h3>globus_result_t globus_ftp_control_response_copy (globus_ftp_control_response_t * src, globus_ftp_control_response_t * dest)</h3>
<p>Copy a response structure. This is a helper function which copies one response structure to another.</p>

<p><b>Parameters</b></p>
<p><i>src</i> This parameter indicates the response structure to copy
<br/>
<i>dest</i> This parameter specifies the target response structure</p>
<p><b>Returns</b></p> <ul> <li>Error object</li> <li>GLOBUS_SUCCESS</li>
</ul> <h3>globus_result_t globus_ftp_control_response_destroy (globus_ftp_control_response_t * response)</h3>
<p>Free the memory associated with a response. This is a helper function which frees the memory associated with a response structure.</p>

<p><b>Parameters</b></p>
<p><i>response</i> This parameter indicates the response structure to destroy</p>
<p><b>Returns</b></p> <ul> <li>Error object</li> <li>GLOBUS_SUCCESS</li>
</ul> <h3>globus_result_t globus_ftp_control_send_command (globus_ftp_control_handle_t * handle, const char * cmdspec, <b>globus_ftp_control_response_callback_t</b> callback, void * callback_arg, ...)</h3>
<p>Send an FTP protocol command. This function is used to send an FTP command, and register a handler to receive the FTP reply (or replies, if an intermediate one is sent). When the control channel is gss authenticated, the message and the reply will be automatically gss wrapped/unwrapped.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> A pointer to a GridFTP control handle. The command described by the cmdspec is issued to the server over the control channel associated with this handle.
<br/>
<i>cmdspec</i> A printf-style format string containing the text of the command to send to the server. The optional parameters to the format string are passed after the callback_arg in the function invocation.
<br/>
<i>callback</i> The function to be called once the authentication process is complete or when an error occurs.
<br/>
<i>callback_arg</i> User supplied argument to the callback function
<br/>
<i>...</i> Parameters which will be substituted into the % escapes in the cmdspec string.</p>
<p><b>Returns</b></p> <ul> <li>Success</li> <li>Null handle</li> <li>Command already in progress</li>
</ul> <p><b>Callback errors:</b></p> 
<ul> <li>success</li> <li>protocol error</li> <li>eof</li>
</ul> <p><b>Expected callback response values:</b></p>
<p>Any defined in RFC 959, 2228, 2389, draft-ietf-ftpext-mlst-10, or the <b>protocol extensions</b> document.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_control from the source code.</p>
