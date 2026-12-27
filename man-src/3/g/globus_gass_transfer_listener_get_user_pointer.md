---

title: "globus_gass_transfer_listener_get_user_pointer(3)"
name: "globus_gass_transfer_listener_get_user_pointer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gass_transfer_listener_get_user_pointer/"
description: "globus_gass_transfer_server – Implementing Servers"
---

<p>globus_gass_transfer_server – Implementing Servers</p>
<p> <br/> - GASS Server Implementation.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef void(* globus_gass_transfer_close_callback_t) (void *callback_arg, globus_gass_transfer_listener_t listener)
typedef void(* globus_gass_transfer_listen_callback_t) (void *callback_arg, globus_gass_transfer_listener_t listener)</code></pre><h3>Functions</h3><pre><code>int globus_gass_transfer_create_listener (globus_gass_transfer_listener_t *listener, globus_gass_transfer_listenerattr_t *attr, char *scheme)
int globus_gass_transfer_close_listener (globus_gass_transfer_listener_t listener, globus_gass_transfer_close_callback_t callback, void *user_arg)
int globus_gass_transfer_register_listen (globus_gass_transfer_listener_t listener, globus_gass_transfer_listen_callback_t callback, void *user_arg)
int globus_gass_transfer_register_accept (globus_gass_transfer_request_t *request, globus_gass_transfer_requestattr_t *attr, globus_gass_transfer_listener_t listener, globus_gass_transfer_callback_t callback, void *user_arg)
void * globus_gass_transfer_listener_get_user_pointer (globus_gass_transfer_listener_t listener)
int globus_gass_transfer_listener_set_user_pointer (globus_gass_transfer_listener_t listener, void *user_pointer)
char * globus_gass_transfer_listener_get_base_url (globus_gass_transfer_listener_t listener)
int globus_gass_transfer_refer (globus_gass_transfer_request_t request, char **urls, globus_size_t num_urls)
int globus_gass_transfer_authorize (globus_gass_transfer_request_t request, globus_size_t total_length)
int globus_gass_transfer_deny (globus_gass_transfer_request_t request, int reason, char *message)</code></pre><h2>Detailed Description</h2>
<p>GASS Server Implementation.</p>
<p>Implementing Servers</p>

<p>Another mode of using the GASS Transfer API is to implement data servers. The primary difference between the client and server parts of the GASS Transfer API are how requests are generated.</p>

<p>To implement a server, the user would call <b>globus_gass_transfer_create_listener()</b> to create a new server port on which a specific protocol will be used to request file transfer operations. The user may obtain the URL that the listener is bound to by calling <b>globus_gass_transfer_listener_get_base_url()</b>.</p>

<p>Once the listener is created, the user can call <b>globus_gass_transfer_register_listen()</b> to wait for clients to connect to it. Once the server has detected an attempt to connect by a client, the use can call <b>globus_gass_transfer_register_accept()</b> to accept the connection from the client and parse the request.</p>

<p>In the callback associated with <b>globus_gass_transfer_register_accept()</b>, the server can decide how to process the request. The user may choose to authorize the request by calling <b>globus_gass_transfer_authorize()</b>, refer it to another URL or URLs by calling <b>globus_gass_transfer_refer()</b> or deny the client access to the URL by calling <b>globus_gass_transfer_deny()</b>.</p> <h2>Typedef Documentation</h2> <h3>typedef void(* globus_gass_transfer_close_callback_t) (void *callback_arg, globus_gass_transfer_listener_t listener)</h3>
<p>Listener close callback</p>

<p><b>Parameters</b></p>
<p><i>callback_arg</i>
<br/>
<i>listener</i></p> <h3>typedef void(* globus_gass_transfer_listen_callback_t) (void *callback_arg, globus_gass_transfer_listener_t listener)</h3>
<p>Listen callback.</p>

<p><b>Parameters</b></p>
<p><i>callback_arg</i>
<br/>
<i>listener</i></p> <h2>Function Documentation</h2> <h3>int globus_gass_transfer_authorize (<b>globus_gass_transfer_request_t</b> request, globus_size_t total_length)</h3>
<p>Authorize a request.</p>

<p>This function causes the request to be authorized for processing. It should be called in response to a request accept callback when the server wants to agree to process this request. After calling this function, the server implementation should call <b>globus_gass_transfer_send_bytes()</b> or <b>globus_gass_transfer_receive_bytes()</b> to send or receive the data associated with the URL.</p>

<p><b>Parameters</b></p>
<p><i>request</i> A new request handle, passed to the server in an accept callback.
<br/>
<i>total_length</i> For a &quot;get&quot; request, the total_length of the file to be retrieved if known. This value may be GLOBUS_GASS_LENGTH_UNKNOWN if the protocol supports transferring arbitrarily-sized files.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> The request handle was not valid, not created by calling <b>globus_gass_transfer_register_accept()</b>, or has already been denied or authorized.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NOT_IMPLEMENTED</i> The protocol module does not support authorizing requests.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_refer()</b>, <b>globus_gass_transfer_deny()</b></p> <h3>int globus_gass_transfer_close_listener (globus_gass_transfer_listener_t listener, <b>globus_gass_transfer_close_callback_t</b> callback, void * user_arg)</h3>
<p>Close a GASS listener.</p>

<p>This function calls the protocol specific function needed to close a GASS server listener port. Callbacks for any outstanding accepts will be called before the close callback is invoked.</p>

<p><b>Parameters</b></p>
<p><i>listener</i> Listener handle created by calling <b>globus_gass_transfer_create_listener()</b>.
<br/>
<i>callback</i> Function to call once the listener handle has been closed.
<br/>
<i>user_arg</i> Argument to be passed to the <i>callback</i> function.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The close operation was successfully registered on the listener.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> The listener handle was invalid.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NOT_INITIALIZED</i> The listener handle was not properly initialized.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_DONE</i> A close has already been registered on the listener.</p> <h3>int globus_gass_transfer_create_listener (globus_gass_transfer_listener_t * listener, globus_gass_transfer_listenerattr_t * attr, char * scheme)</h3>
<p>Create a new protocol-specific listener socket for a GASS server.</p>

<p>This function creates a new socket to listen for client connections as a GASS server. The listener handle pointer is initialized to contain the a new handle which can be used in subsequent server operations.</p>

<p>After calling this function, a user may call the <b>globus_gass_transfer_register_listen()</b> or <b>globus_gass_transfer_close_listener()</b> functions with this listener handle.</p>

<p><b>Parameters</b></p>
<p><i>listener</i> A new listener handle to initialize.
<br/>
<i>attr</i> Protocol-specific attributes for the new listener.
<br/>
<i>scheme</i> The protocol scheme to implement for the listener.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The listener was successfully created.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>listener</i> or <i>scheme</i> parameter was NULL
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NOT_IMPLEMENTED</i> The <i>scheme</i> is not supported by any protocol module.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_MALLOC_FAILED</i> Data structures associated with the transfer could not be allocated.</p> <h3>int globus_gass_transfer_deny (<b>globus_gass_transfer_request_t</b> request, int reason, char * message)</h3>
<p>Deny a request.</p>

<p>This function causes the request to be denied for further processing. It should be called in response to a request ccept callback when the server wants to refuse processing this request for the client. After calling this function, the server implementation need do nothing further with the request handle.</p>

<p><b>Parameters</b></p>
<p><i>request</i> A new request handle, passed to the server in an accept callback.
<br/>
<i>reason</i> A protocol-specific reason code.
<br/>
<i>message</i> An informational message to be sent to the client.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> The request handle was not valid, not created by calling <b>globus_gass_transfer_register_accept()</b>, or has already been denied or authorized.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NOT_IMPLEMENTED</i> The protocol module does not support denying requests.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_refer()</b>, <b>globus_gass_transfer_authorize()</b></p> <h3>char * globus_gass_transfer_listener_get_base_url (globus_gass_transfer_listener_t listener)</h3>
<p>Get the base URL of a listener.</p>

<p>This function queries a listener handle for the base URL which the server is listening on. For most protocols, this contains the protocol scheme, host, and port that the listener has registered itself on.</p>

<p><b>Parameters</b></p>
<p><i>listener</i> The listener handle to query.</p>
<p><b>Returns</b></p>
<p>This function returns a pointer to a string containing the base URL. This string must not be freed or modified by the caller. It may not be referred to after the function globus_gass_transfer_listener_close() has been called.</p> <h3>void * globus_gass_transfer_listener_get_user_pointer (globus_gass_transfer_listener_t listener)</h3>
<p>Get the user pointer associated with a listener.</p>

<p>This function will query the listener's user_pointer field and return it's value.</p>

<p><b>Parameters</b></p>
<p><i>listener</i> The listener handle.</p>
<p><b>Returns</b></p>
<p>If the listener handle is invalid or the user_pointer's value has not been set, then GLOBUS_NULL will be returned. Otherwise, the value of the user pointer will be returned.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_listener_set_user_pointer()</b></p> <h3>int globus_gass_transfer_listener_set_user_pointer (globus_gass_transfer_listener_t listener, void * user_pointer)</h3>
<p>Set the user pointer associated with a listener.</p>

<p>This function will set the listener's user_pointer field. The pointer may be used to associate any pointer-sized data with a listener handle.</p>

<p><b>Parameters</b></p>
<p><i>listener</i> The listener handle.
<br/>
<i>user_pointer</i> The value of the user pointer.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The user pointer was successfully set.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> The <i>listener</i> handle was invalid.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_listener_get_user_pointer()</b></p> <h3>int globus_gass_transfer_refer (<b>globus_gass_transfer_request_t</b> request, char ** urls, globus_size_t num_urls)</h3>
<p>Refer a request.</p>

<p>This function causes the request to be referred to another URL or list of URLs. It should be called in response to a request accept callback when the server wants to refer the client to another server or servers to process the request.</p>

<p><b>Parameters</b></p>
<p><i>request</i> A new request handle, passed to the server in an accept callback.
<br/>
<i>urls</i> An array of strings, each being a URL pointing to sources of the same data as the original URL.
<br/>
<i>num_urls</i> The length of the <i>urls</i> array.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> The request handle was not valid, not created by calling <b>globus_gass_transfer_register_accept()</b>, or has already been denied or authorized.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NOT_IMPLEMENTED</i> The protocol module does not support referrals.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_deny()</b>, <b>globus_gass_transfer_authorize()</b></p> <h3>int globus_gass_transfer_register_accept (<b>globus_gass_transfer_request_t</b> * request, globus_gass_transfer_requestattr_t * attr, globus_gass_transfer_listener_t listener, globus_gass_transfer_callback_t callback, void * user_arg)</h3>
<p>Accept new client connections.</p>

<p>This function causes the listener handle to accept a new connection on the listener and parse the file request. Once the file request has been parsed, the specified <i>callback</i> function will be called. The server implementation must then either authorize, deny, or refer this request.</p>

<p><b>Parameters</b></p>
<p><i>request</i> A pointer to a new request handle. This request handle will be initialized when the callback function is invoked.
<br/>
<i>attr</i> Request attributes.
<br/>
<i>listener</i> The listener handle to register for the new request.
<br/>
<i>callback</i> Function to call when the protocol module has parsed the file request.
<br/>
<i>user_arg</i> Argument to be passed to the callback function.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The listen callback has been registered with the protocol module.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> An invalid <i>listener</i> handle was passed to this function.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NOT_INITIALIZED</i> An uninitialized <i>listener</i> handle was passed to this function.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_INTERNAL_ERROR</i> The request could not be initialized due to some internal resource depletion.
<br/>
<i>GLOBUS_GASS_NOT_REGISTERED.</i> The <b>globus_gass_transfer_register_listen()</b> function has not yet been called.
<br/>
<i>GLOBUS_GASS_ALREADY_REGISTERED.</i> The listener is already processing a new request.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_DONE</i> The listener has been registered for closing.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_register_listen()</b>;</p> <h3>int globus_gass_transfer_register_listen (globus_gass_transfer_listener_t listener, <b>globus_gass_transfer_listen_callback_t</b> callback, void * user_arg)</h3>
<p>Listen for new client connections.</p>

<p>This function causes the listener handle to listen for new client connections. When one is ready, it calls the specified <i>callback</i> function, letting the server implementer continue to accept the connection and process the request.</p>

<p><b>Parameters</b></p>
<p><i>listener</i> The listener handle to register for new connections.
<br/>
<i>callback</i> Function to call when a new connection may be accepted.
<br/>
<i>user_arg</i> Argument to be passed to the callback function.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The listen callback has been registered with the protocol module.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> An invalid <i>listener</i> handle was passed to this function.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NOT_INITIALIZED</i> An uninitialized <i>listener</i> handle was passed to this function.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_ALREADY_REGISTERED</i> The listener has already been registered for a new connection.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_DONE</i> The listener has been registered for closing.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_register_accept()</b>;</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gass_transfer from the source code.</p>
