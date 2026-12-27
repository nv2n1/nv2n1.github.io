---

title: "globus_net_manager_context_post_connect(3)"
name: "globus_net_manager_context_post_connect"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_net_manager_context_post_connect/"
description: "globus_net_manager_context – Context"
---

<p>globus_net_manager_context – Context</p>
<p> <br/> - Net Manager Context Management Functions.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct globus_i_net_manager_context_s * globus_net_manager_context_t
Net Manager Context.</code></pre><h3>Functions</h3><p>void globus_net_manager_context_destroy (globus_net_manager_context_t context) Destroy Context. globus_result_t globus_net_manager_context_end_listen (globus_net_manager_context_t context, const char *task_id, const char *transport, const char *local_contact, const globus_net_manager_attr_t *attr_array) Call Context End Listen. globus_result_t globus_net_manager_context_init (globus_net_manager_context_t *context, const globus_net_manager_attr_t *attrs) Initialize Context. globus_result_t globus_net_manager_context_post_accept (globus_net_manager_context_t context, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const globus_net_manager_attr_t *attr_array, globus_net_manager_attr_t **attr_array_out) Call Context Post Accept. globus_result_t globus_net_manager_context_post_close (globus_net_manager_context_t context, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const globus_net_manager_attr_t *attr_array) Call Context Post Close. globus_result_t globus_net_manager_context_post_connect (globus_net_manager_context_t context, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const globus_net_manager_attr_t *attr_array, globus_net_manager_attr_t **attr_array_out) Call Context Post Connect. globus_result_t globus_net_manager_context_post_listen (globus_net_manager_context_t context, const char *task_id, const char *transport, const char *local_contact, const globus_net_manager_attr_t *attr_array, char **local_contact_out, globus_net_manager_attr_t **attr_array_out) Call Context Post Listen. globus_result_t globus_net_manager_context_pre_accept (globus_net_manager_context_t context, const char *task_id, const char *transport, const char *local_contact, const globus_net_manager_attr_t *attr_array, globus_net_manager_attr_t **attr_array_out) Call Context Pre Accept. globus_result_t globus_net_manager_context_pre_close (globus_net_manager_context_t context, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const globus_net_manager_attr_t *attr_array) Call Context Pre Close. globus_result_t globus_net_manager_context_pre_connect (globus_net_manager_context_t context, const char *task_id, const char *transport, const char *remote_contact, const globus_net_manager_attr_t *attr_array, char **remote_contact_out, globus_net_manager_attr_t **attr_array_out) Call Context Pre Connect. globus_result_t globus_net_manager_context_pre_listen (globus_net_manager_context_t context, const char *task_id, const char *transport, const globus_net_manager_attr_t *attr_array, globus_net_manager_attr_t **attr_array_out) Call Context Pre Listen.</p><h2>Detailed Description</h2>
<p>Net Manager Context Management Functions.</p>
<p>The Net Manager Context manages a collection of network manager plug-ins which will be called when network events occur.</p>

<p>Initialize the context by calling <b>globus_net_manager_context_init()</b>. This processes an array of attributes. The &quot;scope&quot; member of of attributes indicate the name of a network manager to associate with the context. The (name, value) tuples of the attributes are added to the attributes passed to all of that particular network manager's implementation functions.</p>

<p>Once the network manager context is created, pass it to the per-operation invocation functions to trigger all of the manager callouts associated with the context.</p>

<p>When the network manager context is no longer needed, destroy it by calling <b>globus_net_manager_context_destroy()</b>.</p> <h2>Typedef Documentation</h2> <h3>typedef struct globus_i_net_manager_context_s* <b>globus_net_manager_context_t</b></h3>
<p>Net Manager Context. A structure of this type is used to thread attributes through the set of configured net manager modules and invoke their functions in configuration order.</p> <h2>Function Documentation</h2> <h3>void globus_net_manager_context_destroy (<b>globus_net_manager_context_t</b> context)</h3>
<p>Destroy Context. This functions destroys <i>context</i>.</p>

<p><b>Parameters</b></p>
<p><i>context</i> Pointer to the context to destroy.</p> <h3>globus_result_t globus_net_manager_context_end_listen (<b>globus_net_manager_context_t</b> context, const char * task_id, const char * transport, const char * local_contact, const <b>globus_net_manager_attr_t</b> * attr_array)</h3>
<p>Call Context End Listen. Call the chain of end_listen() functions in a context with the given task_id, transport, and attributes. If any manager in the context returns an error, the subsequent managers will not be called.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The context to call functions in.
<br/>
<i>task_id</i> The task_id associated with this network operation.
<br/>
<i>transport</i> The transport driver associated with this network operation.
<br/>
<i>local_contact</i> The string representation of the local address of the socket.
<br/>
<i>attr_array</i> The set of attributes to pass to the managers.</p>
<p><b>Returns</b></p>
<p>On success, this function returns GLOBUS_SUCCESS. If any manager returns an error, the end_listen calls stop and the error is returned to the caller.</p> <h3>globus_result_t globus_net_manager_context_init (<b>globus_net_manager_context_t</b> * context, const <b>globus_net_manager_attr_t</b> * attrs)</h3>
<p>Initialize Context. This functions initializes <i>context</i> with the attribute list <i>attrs</i>.</p>

<p><b>Parameters</b></p>
<p><i>context</i> A pointer to the context to initialize.
<br/>
<i>attrs</i> An array of attributes to initialize the context with.</p>
<p><b>Returns</b></p>
<p>On error, the 'context' is set to NULL and this function returns an error object. Otherwise this function returns 'GLOBUS_SUCCESS'</p> <h3>globus_result_t globus_net_manager_context_post_accept (<b>globus_net_manager_context_t</b> context, const char * task_id, const char * transport, const char * local_contact, const char * remote_contact, const <b>globus_net_manager_attr_t</b> * attr_array, <b>globus_net_manager_attr_t</b> ** attr_array_out)</h3>
<p>Call Context Post Accept. Call the chain of post_accept() functions in a context with the given task_id, transport, contact information, and attributes. If any manager in the context returns an error, the subsequent managers will not be called. The attributes are chained through all the calls, with any changed values returned from a manager passed to subsequent managers in the chain.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The context to call functions in.
<br/>
<i>task_id</i> The task_id associated with this network operation.
<br/>
<i>transport</i> The transport driver associated with this network operation.
<br/>
<i>local_contact</i> The string representation of the local address of the socket.
<br/>
<i>remote_contact</i> The string representation of the remote address of the socket.
<br/>
<i>attr_array</i> The set of attributes to pass to the managers.
<br/>
<i>attr_array_out</i> The resulting set of attributes from the managers. This will be set to NULL if no manager modifies the attributes.</p>
<p><b>Returns</b></p>
<p>On success, this function returns GLOBUS_SUCCESS. If any manager returns an error, the post_accept calls stop and the error is returned to the caller.</p> <h3>globus_result_t globus_net_manager_context_post_close (<b>globus_net_manager_context_t</b> context, const char * task_id, const char * transport, const char * local_contact, const char * remote_contact, const <b>globus_net_manager_attr_t</b> * attr_array)</h3>
<p>Call Context Post Close. Call the chain of post_close() functions in a context with the given task_id, transport, contact information, and attributes. If any manager in the context returns an error, the subsequent managers will not be called.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The context to call functions in.
<br/>
<i>task_id</i> The task_id associated with this network operation.
<br/>
<i>transport</i> The transport driver associated with this network operation.
<br/>
<i>local_contact</i> The string representation of the local address of the socket.
<br/>
<i>remote_contact</i> The string representation of the remote address of the socket
<br/>
<i>attr_array</i> The set of attributes to pass to the managers.</p>
<p><b>Returns</b></p>
<p>On success, this function returns GLOBUS_SUCCESS. If any manager returns an error, the post_close calls stop and the error is returned to the caller.</p> <h3>globus_result_t globus_net_manager_context_post_connect (<b>globus_net_manager_context_t</b> context, const char * task_id, const char * transport, const char * local_contact, const char * remote_contact, const <b>globus_net_manager_attr_t</b> * attr_array, <b>globus_net_manager_attr_t</b> ** attr_array_out)</h3>
<p>Call Context Post Connect. Call the chain of post_connect() functions in a context with the given task_id, transport, contact information, and attributes. If any manager in the context returns an error, the subsequent managers will not be called.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The context to call functions in.
<br/>
<i>task_id</i> The task_id associated with this network operation.
<br/>
<i>transport</i> The transport driver associated with this network operation.
<br/>
<i>local_contact</i> The string representation of the local address of the socket.
<br/>
<i>remote_contact</i> The string representation of the remote address of the socket.
<br/>
<i>attr_array</i> The set of attributes to pass to the managers.
<br/>
<i>attr_array_out</i> The resulting set of attributes from the managers. This will be set to NULL if no manager modifies the attributes.</p>
<p><b>Returns</b></p>
<p>On success, this function returns GLOBUS_SUCCESS. If any manager returns an error, the post_connect calls stop and the error is returned to the caller.</p> <h3>globus_result_t globus_net_manager_context_post_listen (<b>globus_net_manager_context_t</b> context, const char * task_id, const char * transport, const char * local_contact, const <b>globus_net_manager_attr_t</b> * attr_array, char ** local_contact_out, <b>globus_net_manager_attr_t</b> ** attr_array_out)</h3>
<p>Call Context Post Listen. Call the chain of post_listen() functions in a context with the given task_id, transport, contact information, and attributes. If any manager in the context returns an error, the subsequent managers will not be called.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The context to call functions in.
<br/>
<i>task_id</i> The task_id associated with this network operation.
<br/>
<i>transport</i> The transport driver associated with this network operation.
<br/>
<i>local_contact</i> The string representation of the local address of the socket.
<br/>
<i>attr_array</i> The set of attributes to pass to the managers.
<br/>
<i>local_contact_out</i> The resulting local contact from the managers. This will be set to NULL if no manager modifies the local contact.
<br/>
<i>attr_array_out</i> The resulting set of attributes from the managers. This will be set to NULL if no manager modifies the attributes.</p>
<p><b>Returns</b></p>
<p>On success, this function returns GLOBUS_SUCCESS. If any manager returns an error, the post_listen() calls stop and the error is returned to the caller.</p> <h3>globus_result_t globus_net_manager_context_pre_accept (<b>globus_net_manager_context_t</b> context, const char * task_id, const char * transport, const char * local_contact, const <b>globus_net_manager_attr_t</b> * attr_array, <b>globus_net_manager_attr_t</b> ** attr_array_out)</h3>
<p>Call Context Pre Accept. Call the chain of pre_accept() functions in a context with the given task_id, transport, contact information, and attributes. If any manager in the context returns an error, the subsequent managers will not be called.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The context to call functions in.
<br/>
<i>task_id</i> The task_id associated with this network operation.
<br/>
<i>transport</i> The transport driver associated with this network operation.
<br/>
<i>local_contact</i> The string representation of the local address of socket.
<br/>
<i>attr_array</i> The set of attributes to pass to the managers.
<br/>
<i>attr_array_out</i> The resulting set of attributes from the managers. This will be set to NULL if no manager modifies the attributes.</p>
<p><b>Returns</b></p>
<p>On success, this function returns GLOBUS_SUCCESS. If any manager returns an error, the pre_accept() calls stop and the error is returned to the caller.</p> <h3>globus_result_t globus_net_manager_context_pre_close (<b>globus_net_manager_context_t</b> context, const char * task_id, const char * transport, const char * local_contact, const char * remote_contact, const <b>globus_net_manager_attr_t</b> * attr_array)</h3>
<p>Call Context Pre Close. Call the chain of pre_close() functions in a context with the given task_id, transport, contact information, and attributes. If any manager in the context returns an error, the subsequent managers will not be called.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The context to call functions in.
<br/>
<i>task_id</i> The task_id associated with this network operation.
<br/>
<i>transport</i> The transport driver associated with this network operation.
<br/>
<i>local_contact</i> The string representation of the local address of socket.
<br/>
<i>remote_contact</i> The string representation of the remote address of socket.
<br/>
<i>attr_array</i> The set of attributes to pass to the managers.</p>
<p><b>Returns</b></p>
<p>On success, this function returns GLOBUS_SUCCESS. If any manager returns an error, the pre_close() calls stop and the error is returned to the caller.</p> <h3>globus_result_t globus_net_manager_context_pre_connect (<b>globus_net_manager_context_t</b> context, const char * task_id, const char * transport, const char * remote_contact, const <b>globus_net_manager_attr_t</b> * attr_array, char ** remote_contact_out, <b>globus_net_manager_attr_t</b> ** attr_array_out)</h3>
<p>Call Context Pre Connect. Call the chain of pre_connect() functions in a context with the given task_id, transport, contact information, and attributes. If any manager in the context returns an error, the subsequent managers will not be called.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The context to call functions in.
<br/>
<i>task_id</i> The task_id associated with this network operation.
<br/>
<i>transport</i> The transport driver associated with this network operation.
<br/>
<i>remote_contact</i> The string representation of the remote address of socket.
<br/>
<i>attr_array</i> The set of attributes to pass to the managers.
<br/>
<i>remote_contact_out</i> The resulting string representation of the remote address. This will be set to NULL if no manager modifies the address.
<br/>
<i>attr_array_out</i> The resulting set of attributes from the managers. This will be set to NULL if no manager modifies the attributes.</p>
<p><b>Returns</b></p>
<p>On success, this function returns GLOBUS_SUCCESS. If any manager returns an error, the pre_connect() calls stop and the error is returned to the caller.</p> <h3>globus_result_t globus_net_manager_context_pre_listen (<b>globus_net_manager_context_t</b> context, const char * task_id, const char * transport, const <b>globus_net_manager_attr_t</b> * attr_array, <b>globus_net_manager_attr_t</b> ** attr_array_out)</h3>
<p>Call Context Pre Listen. Call the chain of pre_listen() functions in a context with the given task_id, transport, contact information, and attributes. If any manager in the context returns an error, the subsequent managers will not be called.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The context to call functions in.
<br/>
<i>task_id</i> The task_id associated with this network operation.
<br/>
<i>transport</i> The transport driver associated with this network operation.
<br/>
<i>attr_array</i> The set of attributes to pass to the managers.
<br/>
<i>attr_array_out</i> The resulting set of attributes from the managers. This will be set to NULL if no manager modifies the attributes.</p>
<p><b>Returns</b></p>
<p>On success, this function returns GLOBUS_SUCCESS. If any manager returns an error, the pre_listen() calls stop and the error is returned to the caller.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_net_manager from the source code.</p>
