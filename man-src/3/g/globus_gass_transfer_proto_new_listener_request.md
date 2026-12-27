---

title: "globus_gass_transfer_proto_new_listener_request(3)"
name: "globus_gass_transfer_proto_new_listener_request"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gass_transfer_proto_new_listener_request/"
description: "globus_gass_transfer_protocol – Protocol Modules"
---

<p>globus_gass_transfer_protocol – Protocol Modules</p>
<p> <br/> - Protocol Implementation API.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_gass_transfer_request_proto_s Protocol module request handling structure. struct globus_gass_transfer_listener_proto_s Protocol module listener handling structure. struct globus_gass_transfer_proto_descriptor_t Protocol module descriptor structure.</p><h3>Typedefs</h3><pre><code>typedef struct globus_gass_transfer_request_proto_s globus_gass_transfer_request_proto_t
typedef struct globus_gass_transfer_listener_proto_s globus_gass_transfer_listener_proto_t
typedef void(* globus_gass_transfer_proto_send_t) (globus_gass_transfer_request_proto_t *proto, globus_gass_transfer_request_t request, globus_byte_t *bytes, globus_size_t bytes_length, globus_bool_t last_data)
typedef void(* globus_gass_transfer_proto_receive_t) (globus_gass_transfer_request_proto_t *proto, globus_gass_transfer_request_t request, globus_byte_t *bytes, globus_size_t bytes_length, globus_size_t wait_for_length)
typedef void(* globus_gass_transfer_proto_func_t) (globus_gass_transfer_request_proto_t *proto, globus_gass_transfer_request_t request)
typedef void(* globus_gass_transfer_proto_new_request_t) (globus_gass_transfer_request_t request, globus_gass_transfer_requestattr_t *attr)
typedef int(* globus_gass_transfer_proto_create_listener_t) (globus_gass_transfer_listener_t listener, globus_gass_transfer_listenerattr_t *attr, char *scheme, char **base_url, globus_gass_transfer_listener_proto_t **proto)
typedef void(* globus_gass_transfer_proto_listener_t) (globus_gass_transfer_listener_proto_t *proto, globus_gass_transfer_listener_t listener)
typedef globus_object_t *(* globus_gass_transfer_proto_new_attr_t) (char *url_scheme)
typedef void(* globus_gass_transfer_proto_accept_t) (globus_gass_transfer_listener_proto_t *proto, globus_gass_transfer_listener_t listener, globus_gass_transfer_request_t request, globus_gass_transfer_requestattr_t *attr)</code></pre><h3>Functions</h3><pre><code>void globus_gass_transfer_proto_send_complete (globus_gass_transfer_request_t request, globus_byte_t *bytes, globus_size_t nbytes, globus_bool_t failed, globus_bool_t last_data)
void globus_gass_transfer_proto_receive_complete (globus_gass_transfer_request_t request, globus_byte_t *bytes, globus_size_t nbytes, globus_bool_t failed, globus_bool_t last_data)
void globus_gass_transfer_proto_listener_ready (globus_gass_transfer_listener_t listener)
int globus_gass_transfer_proto_register_protocol (globus_gass_transfer_proto_descriptor_t *proto_desc)
int globus_gass_transfer_proto_unregister_protocol (globus_gass_transfer_proto_descriptor_t *proto_desc)
void globus_gass_transfer_proto_request_ready (globus_gass_transfer_request_t request, globus_gass_transfer_request_proto_t *proto)
void globus_gass_transfer_proto_new_listener_request (globus_gass_transfer_listener_t listener, globus_gass_transfer_request_t request, globus_gass_transfer_request_proto_t *proto)
void globus_gass_transfer_proto_request_denied (globus_gass_transfer_request_t request, int reason, char *message)
void globus_gass_transfer_proto_request_referred (globus_gass_transfer_request_t request, char **url, globus_size_t num_urls)</code></pre><h2>Detailed Description</h2>
<p>Protocol Implementation API.</p>
<p>Protocol Modules</p>

<p>The GASS Protocol Module API is designed to make it possible to extend the GASS client and server APIs to support additional protocols without making any changes to the core of the GASS implementation. GASS protocol modules are intended to to handle protocol-specific connection and data handling. The GASS Transfer library includes protocol modules which implement the HTTP, HTTPS, FTP, and GSI-FTP protocols.</p>

<p>Every protocol module implementation must include the following header file:</p>

<pre>#include &quot;globus_gass_transfer_proto.h&quot;
</pre>
<p>To implement a protocol module, one must create a <b>globus_gass_transfer_proto_descriptor_t</b> structure which indicates what the protocol module is able to do. This structure contains the URL scheme which the protocol module supports, and function pointers which indicate what type of operations (client or server) that the module implements. To implement a client-side protocol module, the new_requestattr and new_request fields must be set to the protocol module's implementations of those functions. To implement a server-side protocol module, the new_listenerattr and new_listener functions must be set to the protocol module's implementations of those functions.</p>

<p>A protocol module implementor registers a protocol module with the GASS Transfer library by calling the function <b>globus_gass_transfer_proto_register_protocol()</b>, and unregisters the module by calling <b>globus_gass_transfer_proto_unregister_protocol()</b>. This functions must be called after the <b>GLOBUS_GASS_TRANSFER_MODULE</b> has already been activated. Once registered, applications may use URLs of the scheme type provided by the protocol module for the standard <b>client</b> or <b>server</b> operations.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>globus_gass_transfer_listener_proto_s</b> <b>globus_gass_transfer_listener_proto_t</b></h3>
<p>Protocol module listener handling structure.</p>

<p><b>See also</b></p>
<p><b>globus_gass_transfer_listener_proto_s</b></p> <h3>typedef void(* globus_gass_transfer_proto_accept_t) (<b>globus_gass_transfer_listener_proto_t</b> *proto, globus_gass_transfer_listener_t listener, <b>globus_gass_transfer_request_t</b> request, globus_gass_transfer_requestattr_t *attr)</h3>
<p>Protocol module implementation function type for server request parsing.</p>

<p>Function pointers of this type are associated with the <b>globus_gass_transfer_listener_proto_t</b> associated with a particular listener handle. They are called when a server implementation wants to accept a new connection from the listener. A new request is generated based on the protocol-specific request done on the new connection.</p>

<p>The new request will be created with the attributes specified in the <i>attr</i> parameter. Once the protocol module has parsed the request, it must call <b>globus_gass_transfer_proto_new_listener_request()</b> to let the server implementation decide how to process this request.</p>

<p>The protocol module should update the <i>request</i> to indicate the type of operation being requested, the size of the file (if applicable), and the identity of the client (if applicable).</p>

<p><b>Parameters</b></p>
<p><i>proto</i> The protocol specific listener data structure associated with the listener handle.
<br/>
<i>listener</i> The listener handle which the user requested the listen on.
<br/>
<i>request</i> The new request handle.
<br/>
<i>attr</i> The request attribute set to be used when processing this request.</p> <h3>typedef int(* globus_gass_transfer_proto_create_listener_t) (globus_gass_transfer_listener_t listener, globus_gass_transfer_listenerattr_t *attr, char *scheme, char **base_url, <b>globus_gass_transfer_listener_proto_t</b> **proto)</h3>
<p>Protocol module implementation function type for new server listeners.</p>

<p>A function pointer of this type is associated with the <b>globus_gass_transfer_proto_descriptor_t</b> for a particular protocol module's implementation. It is called when the server has called <b>globus_gass_transfer_create_listener()</b>.</p>

<p><b>Parameters</b></p>
<p><i>listener</i> The listener handle to associate with the new <i>proto</i> created by the protocol module.
<br/>
<i>attr</i> A protocol-specific attribute set, created by calling the protocol module's <b>new_listenerattr function pointer</b>.
<br/>
<i>scheme</i> The URL scheme that the server has requested for the new listener. This will be one the scheme associated with a particular protocol module.
<br/>
<i>base_url</i> A pointer to be set the value of the base url of this listener. For most protocols, this will contain the scheme, hostname, and port number of the listener. This string must be allocated using one of the memory allocators defined in the globus_common library. It will be freed by the GASS Transfer library when the listener is closed.
<br/>
<i>proto</i> A pointer to be set to a new <b>globus_gass_transfer_listener_proto_t</b> which will be associated with this listener. This must be allocated by the protocol module using one of the memory allocators defined in the globus_common library. It will be freed by the GASS Transfer library when the listener is closed.</p>
<p><b>Returns</b></p>
<p>A GASS error value, or GLOBUS_SUCCESS.</p> <h3>typedef void(* globus_gass_transfer_proto_func_t) (<b>globus_gass_transfer_request_proto_t</b> *proto, <b>globus_gass_transfer_request_t</b> request)</h3>
<p>Protocol module implementation function type.</p>

<p>Function pointers of this type are associated with the <b>globus_gass_transfer_request_proto_t</b> associated with a particular request handle. They are called when certain functions which modify the status of a request have been called by a client or server.</p>

<p>A function of this type is used for the fail, deny, refer, authorize, and destroy fields of the <b>globus_gass_transfer_request_proto_t</b>. A protocol module can query the request handle to determine the status and, if applicable, denial reasons if necessary.</p>

<p><b>Parameters</b></p>
<p><i>proto</i> The protocol module's request handler.
<br/>
<i>request</i> The request handle.</p> <h3>typedef void(* globus_gass_transfer_proto_listener_t) (<b>globus_gass_transfer_listener_proto_t</b> *proto, globus_gass_transfer_listener_t listener)</h3>
<p>Protocol module implementation function type for server operations.</p>

<p>Function pointers of this type are associated with the <b>globus_gass_transfer_listener_proto_t</b> associated with a particular listener handle. They are called when a server implementation wants to close the listener, listen for new connections, or destroy the listener.</p>

<p><b>Parameters</b></p>
<p><i>proto</i> The protocol-specific implementation of the <b>globus_gass_transfer_listener_proto_t</b> for a particular listener.
<br/>
<i>listener</i> The listener handle associated with the <i>proto</i>.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_proto_create_listener_t</b></p> <h3>typedef globus_object_t *(* globus_gass_transfer_proto_new_attr_t) (char *url_scheme)</h3>
<p>Protocol module implementation function type for attribute creation.</p>

<p>A function pointer of this type is associated with the <b>globus_gass_transfer_proto_descriptor_t</b> defining a protocol module. It is called when a client requests a new request attribute set be created for a URL scheme handled by a protocol module. The function implementation must create a new request attribute usable by the protocol.</p>

<p>The returned attribute must be a globus object which inherits from one of the base attributes defined in the GASS Transfer API. A client or server operation will use a request attribute generated by this function when creating a new <b>globus_gass_transfer_request_proto_t</b> to handle a request.</p>

<p><b>Parameters</b></p>
<p><i>url_scheme</i> The URL scheme that the request attribute should be compatible with.</p>
<p><b>Returns</b></p>
<p>A globus_object_t-based request attribute.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_proto_new_request_t</b>, <b>globus_gass_transfer_proto_accept_t</b></p> <h3>typedef void(* globus_gass_transfer_proto_new_request_t) (<b>globus_gass_transfer_request_t</b> request, globus_gass_transfer_requestattr_t *attr)</h3>
<p>Protocol module implementation function type for new client requests.</p>

<p>A function pointer of this type is associated with the <b>globus_gass_transfer_proto_descriptor_t</b> for a particular protocol module's implementation. It is called when the client has begun a file transfer request by calling one of the functions in the &quot;@ref globus_gass_transfer_client&quot; section of this manual.</p>

<p>When this function is called for a protocol module, the module should query the request handle to determine the URL which is being requested by the client, and the operation being done on that URL. The protocol module should initiate the request, and once it has determined that it has been authorized, denied, or referred, one of <b>globus_gass_transfer_proto_request_ready()</b>, <b>globus_gass_transfer_proto_request_denied()</b>, or <b>globus_gass_transfer_proto_request_referred()</b> must be called.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request handle containing the information about the request.
<br/>
<i>attr</i> A protocol-specific attribute set, created by calling the protocol module's <b>new_requestattr function pointer</b>.</p> <h3>typedef void(* globus_gass_transfer_proto_receive_t) (<b>globus_gass_transfer_request_proto_t</b> *proto, <b>globus_gass_transfer_request_t</b> request, globus_byte_t *bytes, globus_size_t bytes_length, globus_size_t wait_for_length)</h3>
<p>Protocol module function type to handle receiving data.</p>

<p>A function pointer of this type is associated with the <b>globus_gass_transfer_request_proto_t</b> associated with a request handle. It is called when client or server has registered a bytes array for receiving from the client or server which is handling the request. The GASS Transfer Library will only pass one <i>bytes</i> array to the protocol module for processing per request at any given time.</p>

<p>Once the protocol module has processed the array, it must call <b>globus_gass_transfer_proto_receive_complete()</b> to let the GASS Transfer library continue to process the request.</p>

<p><b>Parameters</b></p>
<p><i>proto</i> The protocol module's request handler.
<br/>
<i>request</i> The request handle with which this block of bytes is associated.
<br/>
<i>bytes</i> The user-supplied byte array containing the data associated with the request.
<br/>
<i>bytes_length</i> The length of the <i>bytes</i> array.
<br/>
<i>wait_for_length</i> The minimum amount of data to receive before calling <b>globus_gass_transfer_proto_receive_complete()</b> for the request. The GASS Transfer protocol module may call that function with a smaller value for the amount received if EOF has been reached.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_receive_bytes()</b></p> <h3>typedef void(* globus_gass_transfer_proto_send_t) (<b>globus_gass_transfer_request_proto_t</b> *proto, <b>globus_gass_transfer_request_t</b> request, globus_byte_t *bytes, globus_size_t bytes_length, globus_bool_t last_data)</h3>
<p>Protocol module function type to handle sending data.</p>

<p>A function pointer of this type is associated with the <b>globus_gass_transfer_request_proto_t</b> associated with a request handle. It is called when client or server has registered a bytes array for sending to the client or server which is handling the request. The GASS Transfer Library will only pass one <i>bytes</i> array to the protocol module for processing per request at any given time.</p>

<p>Once the protocol module has processed the array, it must call <b>globus_gass_transfer_proto_send_complete()</b> to let the GASS Transfer library continue to process the request.</p>

<p><b>Parameters</b></p>
<p><i>proto</i> The protocol module's request handler.
<br/>
<i>request</i> The request handle with which this block of bytes is associated.
<br/>
<i>bytes</i> The user-supplied byte array containing the data associated with the request.
<br/>
<i>bytes_length</i> The length of the <i>bytes</i> array.
<br/>
<i>last_data</i> A flag to indicate whether this is the final block of data for the request. If this is true, then the <i>callback</i> function will be delayed until the server acknowledges that the file has been completely received.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_send_bytes()</b></p> <h3>typedef struct <b>globus_gass_transfer_request_proto_s</b> <b>globus_gass_transfer_request_proto_t</b></h3>
<p>Protocol module request handling structure.</p>

<p><b>See also</b></p>
<p><b>globus_gass_transfer_request_proto_s</b></p> <h2>Function Documentation</h2> <h3>void globus_gass_transfer_proto_listener_ready (globus_gass_transfer_listener_t listener)</h3>
<p>Server listener ready.</p>

<p>This function notifies the GASS Transfer Library that the protocol module has decided that a new request can be accepted on this particular listener. It must only be called after the GASS Transfer Library has called the <b>listen function</b> in a <b>globus_gass_transfer_listener_proto_t</b> protocol module-specific listener structure.</p>

<p><b>Parameters</b></p>
<p><i>listener</i> The listener handle which is now ready for accepting a new connection.</p> <h3>void globus_gass_transfer_proto_new_listener_request (globus_gass_transfer_listener_t listener, <b>globus_gass_transfer_request_t</b> request, <b>globus_gass_transfer_request_proto_t</b> * proto)</h3>
<p>New listener request.</p>

<p>This function notifies the GASS Transfer Library that new request generated by a server calling the <b>globus_gass_transfer_register_accept()</b> function has begun processing in a protocol module, and that protocol module is now ready to send or receive data to handle this request.</p>

<p><b>Parameters</b></p>
<p><i>listener</i> The listener handle used to accept this request.
<br/>
<i>request</i> The request handle used for this request. This was created by the user calling one of the functions in the &quot;@ref globus_gass_transfer_client&quot; section of this manual.
<br/>
<i>proto</i> The protocol-module specific request structure. This structure contains a set of function pointers to allow GASS to continue to process this request.</p> <h3>void globus_gass_transfer_proto_receive_complete (<b>globus_gass_transfer_request_t</b> request, globus_byte_t * bytes, globus_size_t nbytes, globus_bool_t failed, globus_bool_t last_data)</h3>
<p>Data receive complete.</p>

<p>A protocol module must call this function once a byte range registered for receive via the protocol module's recv_buffer method has been completely processed. This function is called for protocol modules implementing either server or client functionality.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request handle associated with this byte array.
<br/>
<i>bytes</i> The byte array which was received into. This should be the same as the pointer passed in the send_buffer method.
<br/>
<i>nbytes</i> The number of bytes which were sent from this byte array. This may be different than length passed to the send_buffer method if an error occurred or EOF was reached while receiving the data.
<br/>
<i>failed</i> A boolean indicating whether this byte range was successfully received or not. This should be set to <i>GLOBUS_TRUE</i> if either a protocol error or a user-generated abort has occurred while processing the byte range. If this is set to <i>GLOBUS_TRUE</i>, then the <i>last_data</i> parameter must also be set to <i>GLOBUS_TRUE</i>.
<br/>
<i>last_data</i> A boolean indicating whether this byte range was the final one which can be processed for this request. This should be set to <i>GLOBUS_TRUE</i> if an error occurred while processing this byte range, and user-generated abort occurred, or this is the final byte range in the data transfer.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_send_bytes()</b></p> <h3>int globus_gass_transfer_proto_register_protocol (<b>globus_gass_transfer_proto_descriptor_t</b> * proto_desc)</h3>
<p>Register protocol.</p>

<p>This function registers a protocol module handler with the GASS Transfer library. If this succeeds, then users of the library may use the URLs with the protocol scheme implemented by this module descriptor in GASS Transfer operations.</p>

<p><b>Parameters</b></p>
<p><i>proto_desc</i> The protocol module descriptor. See the &quot;@ref globus_gass_transfer_protocol&quot; section of the manual for information on this structure.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The protocol module was successfully registered with GASS.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>proto_desc</i> parameter was <i>GLOBUS_NULL</i>.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_ALREADY_REGISTERED</i> A protocol module has already been registered with GASS to handle this URL scheme.</p> <h3>void globus_gass_transfer_proto_request_denied (<b>globus_gass_transfer_request_t</b> request, int reason, char * message)</h3>
<p>Request denied.</p>

<p>This function notifies the GASS Transfer Library that new request generated by a client calling one of the functions in the &quot;@ref globus_gass_transfer_client&quot; section of the manual has been denied by the server, and so cannot be processed by the protocol module.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request handle used for this request. This was created by the user calling one of the functions in the &quot;@ref globus_gass_transfer_client&quot; section of this manual.
<br/>
<i>reason</i> A protocol-specific reason code.
<br/>
<i>message</i> A string containing a message describing why the request was denied. The GASS Transfer library is responsible for freeing this message. It must be allocated using one of the memory allocators defined in the Globus Common Library.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_proto_request_ready()</b>, <b>globus_gass_transfer_proto_request_referred()</b></p> <h3>void globus_gass_transfer_proto_request_ready (<b>globus_gass_transfer_request_t</b> request, <b>globus_gass_transfer_request_proto_t</b> * proto)</h3>
<p>Request ready.</p>

<p>This function notifies the GASS Transfer Library that new request generated by a client has begun processing in a protocol module, and that protocol module is now ready to send or receive data to handle this request.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request handle used for this request. This was created by the user calling one of the functions in the &quot;@ref globus_gass_transfer_client&quot; section of this manual.
<br/>
<i>proto</i> The protocol-module specific request structure. This structure contains a set of function pointers to allow GASS to continue to process this request.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_proto_request_referred()</b>, <b>globus_gass_transfer_proto_request_denied()</b></p> <h3>void globus_gass_transfer_proto_request_referred (<b>globus_gass_transfer_request_t</b> request, char ** url, globus_size_t num_urls)</h3>
<p>Request referred.</p>

<p>This function notifies the GASS Transfer Library that new request generated by a client calling one of the functions in the &quot;@ref globus_gass_transfer_client&quot; section of the manual has been referred to another URL by the server, and so processing has stopped.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request handle used for this request. This was created by the user calling one of the functions in the &quot;@ref globus_gass_transfer_client&quot; section of this manual.
<br/>
<i>url</i> An array of url strings containing alternate locations for this file. The GASS transfer library is responsible for freeing this array. It must be allocated using one of the memory allocators defined in the Globus Common Library.
<br/>
<i>num_urls</i> The length of the <i>url</i> array.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_proto_request_ready()</b>, <b>globus_gass_transfer_proto_request_denied()</b>, <b>globus_gass_transfer_proto_request_referred()</b></p> <h3>void globus_gass_transfer_proto_send_complete (<b>globus_gass_transfer_request_t</b> request, globus_byte_t * bytes, globus_size_t nbytes, globus_bool_t failed, globus_bool_t last_data)</h3>
<p>Data send complete.</p>

<p>A protocol module must call this function once a byte range registered for sending via the protocol module's send_buffer method has been completely processed. This function is called for protocol modules implementing either server or client functionality.</p>

<p><b>Parameters</b></p>
<p><i>request</i> The request handle associated with this byte array.
<br/>
<i>bytes</i> The byte array which was sent. This should be the same as the pointer passed in the send_buffer method.
<br/>
<i>nbytes</i> The number of bytes which were sent from this byte array. This may be different than length passed to the send_buffer method if an error occurred.
<br/>
<i>failed</i> A boolean indicating whether this byte range was successfully sent or not. This should be set to <i>GLOBUS_TRUE</i> if either a protocol error or a user-generated abort has occurred while processing the byte range. If this is set to <i>GLOBUS_TRUE</i>, then the <i>last_data</i> parameter must also be set to <i>GLOBUS_TRUE</i>.
<br/>
<i>last_data</i> A boolean indicating whether this byte range was the final one which can be processed for this request. This should be set to <i>GLOBUS_TRUE</i> if an error occurred while processing this byte range, and user-generated abort occurred, or this is the final byte range in the data transfer.</p>
<p><b>See also</b></p>
<p><b>globus_gass_transfer_send_bytes()</b></p> <h3>int globus_gass_transfer_proto_unregister_protocol (<b>globus_gass_transfer_proto_descriptor_t</b> * proto_desc)</h3>
<p>Unregister protocol.</p>

<p>This function unregisters a protocol module handler from the GASS Transfer library. If this succeeds, then users of the library may no longer user URLs with the protocol scheme implemented by this module descriptor in GASS Transfer operations.</p>

<p><b>Parameters</b></p>
<p><i>proto_desc</i> The protocol module descriptor. See the &quot;@ref globus_gass_transfer_protocol&quot; section of the manual for information on this structure.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The protocol module was successfully registered with GASS.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>proto_desc</i> parameter was <i>GLOBUS_NULL</i>.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE</i> A protocol module has not been registered with GASS to handle this URL scheme.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gass_transfer from the source code.</p>
