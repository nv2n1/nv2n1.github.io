---

title: "globus_gram_protocol_accept_delegation(3)"
name: "globus_gram_protocol_accept_delegation"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gram_protocol_accept_delegation/"
description: "globus_gram_protocol_io – Message I/O"
---

<p>globus_gram_protocol_io – Message I/O</p>
<p> <br/> - Message I/O.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef unsigned long globus_gram_protocol_handle_t
Unique GRAM protocol identifier. typedef struct globus_gram_protocol_hash_entry_s globus_gram_protocol_extension_t
GRAM protocol extension attribute-value pair.</code></pre><h3>Functions</h3><p>int globus_gram_protocol_setup_attr (globus_io_attr_t *attr) Create default I/O attribute for GRAM. globus_bool_t globus_gram_protocol_authorize_self (gss_ctx_id_t context) Determine if a GSSAPI context has the same source and target identities. int globus_gram_protocol_allow_attach (char **url, globus_gram_protocol_callback_t callback, void *callback_arg) Create a GRAM protocol service listener. int globus_gram_protocol_callback_disallow (char *url) Stop a GASS protocol listener from handling new requests. int globus_gram_protocol_post (const char *url, globus_gram_protocol_handle_t *handle, globus_io_attr_t *attr, globus_byte_t *message, globus_size_t message_size, globus_gram_protocol_callback_t callback, void *callback_arg) Post a GRAM protocol request to a GRAM server. int globus_gram_protocol_post_delegation (const char *url, globus_gram_protocol_handle_t *handle, globus_io_attr_t *attr, globus_byte_t *message, globus_size_t message_size, gss_cred_id_t cred_handle, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 req_flags, OM_uint32 time_req, globus_gram_protocol_callback_t callback, void *callback_arg) Post a GRAM protocol delegation request to a GRAM server. int globus_gram_protocol_reply (globus_gram_protocol_handle_t handle, int code, globus_byte_t *message, globus_size_t message_size) Reply to a GRAM protocol message. int globus_gram_protocol_accept_delegation (globus_gram_protocol_handle_t handle, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 req_flags, OM_uint32 time_req, globus_gram_protocol_delegation_callback_t callback, void *arg) Perform the server-side of the GSSAPI delegation handshake to receive a new delegated credential. int globus_gram_protocol_get_sec_context (globus_gram_protocol_handle_t handle, gss_ctx_id_t *context) Get a reference to the GSSAPI security context associated with a GRAM protocol handle.</p><h2>Detailed Description</h2>
<p>Message I/O.</p>
<p>The functions in this section are related to sending and receiving GRAM protocol messages.</p> <h2>Typedef Documentation</h2> <h3>typedef struct globus_gram_protocol_hash_entry_s <b>globus_gram_protocol_extension_t</b></h3>
<p>GRAM protocol extension attribute-value pair. The <i></i><b>globus_gram_protocol_extension_t</b><i></i><b> data type contains an attribute value pair that represents an extension to the GRAM2 protocol.</b></p> <h3>typedef unsigned long <b>globus_gram_protocol_handle_t</b></h3>
<p>Unique GRAM protocol identifier. The <i></i><b>globus_gram_protocol_handle_t</b><i></i><b> data type is used by functions in the GRAM protocol API as a unique discriminant between instances of a callback invocation.</b></p>

<p>There are no public functions that operate on these handles. They are used as identifiers for callback functions.</p> <h2>Function Documentation</h2> <h3>int globus_gram_protocol_accept_delegation (<b>globus_gram_protocol_handle_t</b> handle, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 req_flags, OM_uint32 time_req, globus_gram_protocol_delegation_callback_t callback, void * arg)</h3>
<p>Perform the server-side of the GSSAPI delegation handshake to receive a new delegated credential. The <b>globus_gram_protocol_accept_delegation()</b> function performs the service side accepting of a GRAM protocol delegation exchange with a GRAM protocol client. This is performed after the delegation HTTP message has been unpacked by the application.</p>

<p>The <b>globus_gram_protocol_accept_delegation()</b> function returns after processing the GSSAPI handshake, passing the delegated credential or error information to the function pointed to by the <i>callback</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> A GRAM protocol handle on which the server received a protocol refresh message.
<br/>
<i>restriction_oids</i> A set of OID values indicating the data in the <i>restriction_buffers</i> parameter. This parameter may have the value GSS_C_NO_OID_SET if there are no restriction buffers.
<br/>
<i>restriction_buffers</i> A set of binary data buffers which will be included in the delegated credential. The type of data in these buffers is determined by the OID values in <i>restriction_oids</i>. This parameter may have the value GSS_C_EMPTY_BUFFER_SET if there are no extra restrictions to be added to the credential.
<br/>
<i>req_flags</i> A bitwise-or of GSSAPI flag values to use when delegating the credential using gss_init_delegation().
<br/>
<i>time_req</i> An integer value indicating the length of time (in seconds) that the delegated credential should be valid for. This is an advisory parameter: no error will be returned if a credential with the requested lifetime can not be created.
<br/>
<i>callback</i> A pointer to a function to call when the delegation handshake has completed or failed. This function will be passed the value of <i>arg</i> as well as the handle and delegated credential or error that occurred processing the delegation messages.
<br/>
<i>arg</i> A pointer to application-specific data which will be passed to the function pointed to by <i>callback</i> as its first parameter. This may be NULL if the application has a NULL <i>callback</i> or does not require the pointer to establish its context in the callback.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_accept_delegation()</b> returns GLOBUS_SUCCESS and registers the function pointed to by <i>callback</i> to be called after the delegation completes or fails. If an error occurs, <b>globus_gram_protocol_accept_delegation()</b> returns an integer error code and the <i>callback</i> function is not registered.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_MALLOC_FAILED</i> Malloc failed
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_REQUEST</i> Invalid request
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NO_RESOURCES</i> No resources</p> <h3>int globus_gram_protocol_allow_attach (char ** url, globus_gram_protocol_callback_t callback, void * callback_arg)</h3>
<p>Create a GRAM protocol service listener. The <b>globus_gram_protocol_allow_attach()</b> function creates a GRAM protocol listener to which other processes can send GRAM protocol messages. The listener will automatically accept new connections on it's TCP/IP port and parse GRAM requests. The requests will be passed to the function pointed to by the <i>callback</i> parameter for the application to unpack, handle, and send a reply by calling <b>globus_gram_protocol_reply()</b>.</p>

<p><b>Parameters</b></p>
<p><i>url</i> An output parameter that will be initialized to point to a string that will hold the URL of the new listener. This URL may be published or otherwise passed to applications which need to contact this GRAM protocol server. The URL will be of the form <i>https://host:port/</i>.
<br/>
<i>callback</i> A pointer to a function to be called when a new request has been received by this listener. This function will be passed the request, which may be unpacked using one of the functions described in the <b>message packing </b> section of the documentation.
<br/>
<i>callback_arg</i> A pointer to arbitrary user data which will be passed to the callback function as its first parameter.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_allow_attach()</b> returns <i>GLOBUS_SUCCESS</i> and modifies the <i>url</i> parameter to point to a newly allocated string. The caller is then responsible for freeing this string. If an error occurs, an integer error code will be returned and the <i>url</i> parameter value will be uninitialized.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_REQUEST</i> Invalid request
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_MALLOC_FAILED</i> Out of memory
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NO_RESOURCES</i> No resources</p>
<p><b>See also</b></p>
<p><b>globus_gram_protocol_callback_disallow()</b></p> <h3>globus_bool_t globus_gram_protocol_authorize_self (gss_ctx_id_t context)</h3>
<p>Determine if a GSSAPI context has the same source and target identities. The <b>globus_gram_protocol_authorize_self()</b> function implements a predicate which returns true if the source and destination identities used to establish the GSSAPI security context are the same.</p>

<p><b>Parameters</b></p>
<p><i>context</i> A GSSAPI security context which has been previously established. The source and target names of this context will be inspected by this function.</p>
<p><b>Returns</b></p>
<p>If the source and target identiies are the same, then <i></i><b>globus_gram_protocol_authorize_self()</b><i></i><b> returns </b><i>GLOBUS_TRUE</i><b>, otherwise, this function returns </b><i>GLOBUS_FALSE</i><b>.</b></p>
<p><b>Return values</b></p>
<p><i>GLOBUS_TRUE</i> The source and target identities are the same.
<br/>
<i>GLOBUS_FALSE</i> The source and target identities are not the same or this function is unabled to inspect the security context.</p> <h3>int globus_gram_protocol_callback_disallow (char * url)</h3>
<p>Stop a GASS protocol listener from handling new requests. The <b>globus_gram_protocol_callback_disallow()</b> function stops the listener named by the value of the <i>url</i> parameter from receiving any new requests. It also frees memory used internally by the GRAM protocol implementation to handle requests for this listener.</p>

<p>The <b>globus_gram_protocol_callback_disallow()</b> function will wait until all requests being processed by this listener have completed processing. Once <b>globus_gram_protocol_callback_disallow()</b> returns, no further request callbacks will occur for the listener.</p>

<p><b>Parameters</b></p>
<p><i>url</i> A pointer to the URL string which names the listener to disable.</p>
<p><b>Returns</b></p>
<p>Upon success, the <b>globus_gram_protocol_callback_disallow()</b> function returns <i>GLOBUS_SUCCESS</i> and frees internal state associated with the listener named by the <i>url</i> parameter. If an error occurs, its integer error code value will be returned and no listener will be affected.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_JOB_CONTACT</i> Invalid job contact
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_CALLBACK_NOT_FOUND</i> Callback not found</p>
<p><b>See also</b></p>
<p><b>globus_gram_protocol_allow_attach()</b></p> <h3>int globus_gram_protocol_get_sec_context (<b>globus_gram_protocol_handle_t</b> handle, gss_ctx_id_t * context)</h3>
<p>Get a reference to the GSSAPI security context associated with a GRAM protocol handle. The <i></i><b>globus_gram_protocol_get_sec_context()</b><i></i><b> function retrieves a reference to the GSSAPI security context associated with a particular GRAM protocol handle. This context may be inspected by the caller but must not be destroyed by the caller. The </b><i></i><b>globus_gram_protocol_get_sec_context()</b><i></i><b> function must only be called after the GRAM protocol library has called the </b><i>callback</i><b> function associated with a GRAM protocol message exchange.</b></p>

<p><b>Parameters</b></p>
<p><i>handle</i> The GRAM protocol handle associated with a GRAM protocol message exchange.
<br/>
<i>context</i> The GSSAPI security context associated with the protocol handle.</p>
<p><b>Returns</b></p>
<p>Upon success, <i></i><b>globus_gram_protocol_get_sec_context()</b><i></i><b> returns GLOBUS_SUCCESS and modifies the </b><i>context</i><b> parameter to point to the security context associated with the </b><i>handle</i><b> parameter. If an error occurs, an integer error code is returned and the value of the </b><i>context</i><b> parameter is undefined.</b></p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_REQUEST</i> Invalid request</p> <h3>int globus_gram_protocol_post (const char * url, <b>globus_gram_protocol_handle_t</b> * handle, globus_io_attr_t * attr, globus_byte_t * message, globus_size_t message_size, globus_gram_protocol_callback_t callback, void * callback_arg)</h3>
<p>Post a GRAM protocol request to a GRAM server. The <b>globus_gram_protocol_post()</b> function initiates a GRAM protocol message exchange with a GRAM protocol listener. It returns after framing the message and initiating the connection. When the message exchange is complete, the function pointed to by <i>callback</i> is invoked either in another thread or when a non-threaded application calls the globus_poll() or globus_cond_wait() functions.</p>

<p><b>Parameters</b></p>
<p><i>url</i> A pointer to a string containing the URL of the server to post the request to. This URL must be an HTTPS URL naming a GRAM service resource.
<br/>
<i>handle</i> A pointer to a <i></i><b>globus_gram_protocol_handle_t</b><i></i><b> which will be initialized with a unique handle identifier. This identifier will be passed to the </b><i>callback</i><b> function to allow the caller to differentiate replies to multiple GRAM Protocol requests. This pointer may be NULL if the caller will not have multiple simultaneous requests.</b>
<br/>
<i>attr</i> A pointer to a Globus I/O attribute set, which will be used as parameters when connecting to the GRAM server. The value of <i>attr</i> may be NULL, in which case, the default GRAM Protocol attributes will be used (authentication to self, SSL-compatible transport, with message integrity).
<br/>
<i>message</i> A pointer to a message string to be sent to the GRAM server. This is normally created by calling one of the GRAM Protocol <b>pack </b> functions. This message need not be NULL terminated as the length is passed in the <i>message_size</i> parameter.
<br/>
<i>message_size</i> The length of the <i>message</i> string. Typically generated as one of the output parameters to one of the GRAM Protocol <b>pack </b> functions.
<br/>
<i>callback</i> A pointer to a function to call when the response to this message is received or the message exchange fails. This may be NULL, in which case no callback will be received, and the caller will be unable to verify whether the message was successfully received.
<br/>
<i>callback_arg</i> A pointer to application-specific data which will be passed to the function pointed to by <i>callback</i> as its first parameter. This may be NULL if the application has a NULL <i>callback</i> or does not require the pointer to establish its context in the callback.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_post()</b> returns GLOBUS_SUCCESS, initiates the message exchange, registers the function pointed to by <i>callback</i> to be called when the exchange completes or fails, and modifies the <i>handle</i> parameter if it is non-NULL. If an error occurs, its error code will be returned, the <i>handle</i> parameter will be uninitialized and the function pointed to be <i>callback</i> will not be called.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_JOB_CONTACT</i> Invalid job contact
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_MALLOC_FAILED</i> Out of memory
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_REQUEST</i> Invalid request
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NO_RESOURCES</i> No resources</p>
<p><b>Note</b></p>
<p>There is no way to time out or cancel a service request that is begun with <b>globus_gram_protocol_post()</b>.</p>
<p><b>See also</b></p>
<p><b>globus_gram_protocol_reply()</b></p> <h3>int globus_gram_protocol_post_delegation (const char * url, <b>globus_gram_protocol_handle_t</b> * handle, globus_io_attr_t * attr, globus_byte_t * message, globus_size_t message_size, gss_cred_id_t cred_handle, gss_OID_set restriction_oids, gss_buffer_set_t restriction_buffers, OM_uint32 req_flags, OM_uint32 time_req, globus_gram_protocol_callback_t callback, void * callback_arg)</h3>
<p>Post a GRAM protocol delegation request to a GRAM server. The <b>globus_gram_protocol_post_delegation()</b> function initiates a GRAM protocol delegation exchange with a GRAM protocol listener. The delegation protocol is a custom mix of HTTP and SSL records.</p>

<p>The <b>globus_gram_protocol_post_delegation()</b> function returns after framing the message and initiating the connection to be used for delegation. When the message exchange is complete, the function pointed to by <i>callback</i> is invoked either in another thread or when a non-threaded application calls the globus_poll() or globus_cond_wait() functions.</p>

<p><b>Parameters</b></p>
<p><i>url</i> A pointer to a string containing the URL of the server to post the request to. This URL must be an HTTPS URL naming a GRAM service resource.
<br/>
<i>handle</i> A pointer to a <i></i><b>globus_gram_protocol_handle_t</b><i></i><b> which will be initialized with a unique handle identifier. This identifier will be passed to the </b><i>callback</i><b> function to allow the caller to differentiate replies to multiple GRAM Protocol requests. This pointer may be NULL if the caller will not have multiple simultaneous requests.</b>
<br/>
<i>attr</i> A pointer to a Globus I/O attribute set, which will be used as parameters when connecting to the GRAM server. The value of <i>attr</i> may be NULL, in which case, the default GRAM Protocol attributes will be used (authentication to self, SSL-compatible transport, with message integrity).
<br/>
<i>message</i> A pointer to a message string to be sent to the GRAM server. This is normally created by calling one of the GRAM Protocol <b>pack </b> functions. This message need not be NULL terminated as the length is passed in the <i>message_size</i> parameter.
<br/>
<i>message_size</i> The length of the <i>message</i> string. Typically generated as one of the output parameters to one of the GRAM Protocol <b>pack </b> functions.
<br/>
<i>cred_handle</i> Handle to an existing GSSAPI security credential. If this parameter is set to <i>GSS_C_NO_CREDENTIAL</i>, then the current account's default credential will be used. A proxy credential sharing the identity of this credential will be delegated to the GRAM protocol server.
<br/>
<i>restriction_oids</i> A set of OID values indicating the data in the <i>restriction_buffers</i> parameter. This parameter may have the value GSS_C_NO_OID_SET if there are no restriction buffers.
<br/>
<i>restriction_buffers</i> A set of binary data buffers which will be included in the delegated credential. The type of data in these buffers is determined by the OID values in <i>restriction_oids</i>. This parameter may have the value GSS_C_EMPTY_BUFFER_SET if there are no extra restrictions to be added to the credential.
<br/>
<i>req_flags</i> A bitwise-or of GSSAPI flag values to use when delegating the credential using gss_init_delegation().
<br/>
<i>time_req</i> An integer value indicating the length of time (in seconds) that the delegated credential should be valid for. This is an advisory parameter: no error will be returned if a credential with the requested lifetime can not be created.
<br/>
<i>callback</i> A pointer to a function to call when the response to this message is received or the message exchange fails. This may be NULL, in which case no callback will be received, and the caller will be unable to verify whether the message was successfully received.
<br/>
<i>callback_arg</i> A pointer to application-specific data which will be passed to the function pointed to by <i>callback</i> as its first parameter. This may be NULL if the application has a NULL <i>callback</i> or does not require the pointer to establish its context in the callback.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_post_delegation()</b> returns GLOBUS_SUCCESS, initiates the message exchange, registers the function pointed to by <i>callback</i> to be called when the exchange completes or fails, and modifies the <i>handle</i> parameter if it is non-NULL. If an error occurs, its error code will be returned, the <i>handle</i> parameter will be uninitialized and the function pointed to be <i>callback</i> will not be called. In the case of a protocol or delegation failure, the callback function will be called with the <i>errorcode</i> parameter set to the error.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_JOB_CONTACT</i> Invalid job contact
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_MALLOC_FAILED</i> Out of memory
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_REQUEST</i> Invalid request
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NO_RESOURCES</i> No resources</p>
<p><b>Note</b></p>
<p>There is no way to time out or cancel a service request that is begun with <b>globus_gram_protocol_post_delegation()</b>.</p>
<p><b>See also</b></p>
<p><b>globus_gram_protocol_reply()</b></p> <h3>int globus_gram_protocol_reply (<b>globus_gram_protocol_handle_t</b> handle, int code, globus_byte_t * message, globus_size_t message_size)</h3>
<p>Reply to a GRAM protocol message. The <i></i><b>globus_gram_protocol_reply()</b><i></i><b> function sends a response message to a client which initiated a GRAM message exchange. The </b><i></i><b>globus_gram_protocol_reply()</b><i></i><b> function composes the message with an HTTP message frame and then sends it to the client which initiated the exchange.</b></p>

<p><b>Parameters</b></p>
<p><i>handle</i> A GRAM protocol handle which is used by this function to determine the network connection to use for this reply. This must be the same value as was passed as a parameter to the callback function registered with the <i></i><b>globus_gram_protocol_allow_attach()</b><i></i><b> function.</b>
<br/>
<i>code</i> The HTTP response code. The code should be one from the set described in RFC 2616.
<br/>
<i>message</i> A pointer to a message string to be sent to the GRAM client. This is normally created by calling one of the GRAM Protocol <b>pack </b> functions. This message need not be NULL terminated as the length is passed in the <i>message_size</i> parameter.
<br/>
<i>message_size</i> The length of the <i>message</i> string. Typically generated as one of the output parameters to one of the GRAM Protocol <b>pack </b> functions.</p>
<p><b>Returns</b></p>
<p>Upon success, <i></i><b>globus_gram_protocol_reply()</b><i></i><b> returns GLOBUS_SUCCESS, frames the </b><i>message</i><b> with an HTTP header and initiates sending the message to the client. The caller must not try to use the value of the </b><i>handle</i><b> parameter after this function returns. If an error occurs, its integer error code will be returned.</b></p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_INVALID_REQUEST</i> Invalid request
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_NO_RESOURCES</i> No Resources</p>
<p><b>See also</b></p>
<p><b>globus_gram_protocol_allow_attach()</b></p> <h3>int globus_gram_protocol_setup_attr (globus_io_attr_t * attr)</h3>
<p>Create default I/O attribute for GRAM. The <b>globus_gram_protocol_setup_attr()</b> function creates a new globus_io attribute containing the default set of values needed for communication between a GRAM client and a job manager. These attributes include:</p>
<ul> <li>SO_KEEPALIVE</li> <li>GSSAPI Mutual Authentication</li> <li>GSSAPI Self Authorization</li> <li>SSL-compatible message wrapping</li>
</ul>
<p><b>Parameters</b></p>
<p><i>attr</i> A pointer to a <i>globus_io_attr_t</i> structure which will be initialized by this function.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_gram_protocol_setup_attr()</b> modifies the <i>attr</i> parameter to point to a new attribute and returns the value <i>GLOBUS_SUCCESS</i>. When this occurs, the caller must destroy the attribute when no longer needed by calling globus_io_tcpattr_destroy(). If an error occurs, its value will be returned and the attribute pointed to by the <i>attr</i> parameter will be set to an uninitialized state.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GRAM_PROTOCOL_ERROR_CONNECTION_FAILED</i> Error initializing attribute</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gram_protocol from the source code.</p>
