---

title: "globus_net_manager_post_connect(3)"
name: "globus_net_manager_post_connect"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_net_manager_post_connect/"
description: "globus_net_manager_signatures – Function Signatures"
---

<p>globus_net_manager_signatures – Function Signatures</p>
<p> <br/> - Net Manager Function Signatures.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef globus_result_t(* globus_net_manager_pre_listen) (struct globus_net_manager_s *manager, const globus_net_manager_attr_t *manager_attr_array, const char *task_id, const char *transport, const globus_net_manager_attr_t *attr_array, globus_net_manager_attr_t **attr_array_out)
Net Manager Pre-Listen Function Signature. typedef globus_result_t(* globus_net_manager_post_listen) (struct globus_net_manager_s *manager, const globus_net_manager_attr_t *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const globus_net_manager_attr_t *attr_array, char **local_contact_out, globus_net_manager_attr_t **attr_array_out)
Net Manager Post-Listen Function Signature. typedef globus_result_t(* globus_net_manager_end_listen) (struct globus_net_manager_s *manager, const globus_net_manager_attr_t *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const globus_net_manager_attr_t *attr_array)
Net Manager End-Listen Function Signature. typedef globus_result_t(* globus_net_manager_pre_accept) (struct globus_net_manager_s *manager, const globus_net_manager_attr_t *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const globus_net_manager_attr_t *attr_array, globus_net_manager_attr_t **attr_array_out)
Net Manager Pre-Accept Function Signature. typedef globus_result_t(* globus_net_manager_post_accept) (struct globus_net_manager_s *manager, const globus_net_manager_attr_t *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const globus_net_manager_attr_t *attr_array, globus_net_manager_attr_t **attr_array_out)
Net Manager Post-Accept Function Signature. typedef globus_result_t(* globus_net_manager_pre_connect) (struct globus_net_manager_s *manager, const globus_net_manager_attr_t *manager_attr_array, const char *task_id, const char *transport, const char *remote_contact, const globus_net_manager_attr_t *attr_array, char **remote_contact_out, globus_net_manager_attr_t **attr_array_out)
Net Manager Pre-Connect Function Signature. typedef globus_result_t(* globus_net_manager_post_connect) (struct globus_net_manager_s *manager, const globus_net_manager_attr_t *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const globus_net_manager_attr_t *attr_array, globus_net_manager_attr_t **attr_array_out)
Net Manager Post-Connect Function Signature. typedef globus_result_t(* globus_net_manager_pre_close) (struct globus_net_manager_s *manager, const globus_net_manager_attr_t *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const globus_net_manager_attr_t *attr_array)
Net Manager Pre-Close Function Signature. typedef globus_result_t(* globus_net_manager_post_close) (struct globus_net_manager_s *manager, const globus_net_manager_attr_t *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const globus_net_manager_attr_t *attr_array)
Net Manager Post-Close Function Signature.</code></pre><h2>Detailed Description</h2>
<p>Net Manager Function Signatures.</p>
<p>Function signatures for the Net Manager interface. <b>globus_net_manager_tutorial</b></p> <h2>Typedef Documentation</h2> <h3>typedef globus_result_t(* globus_net_manager_end_listen) (struct <b>globus_net_manager_s</b> *manager, const <b>globus_net_manager_attr_t</b> *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const <b>globus_net_manager_attr_t</b> *attr_array)</h3>
<p>Net Manager End-Listen Function Signature. A function of this signature, if included in a network manager implementation, is called when the transport-specific listening port will be closed.</p>

<p>The network manager is passed the network transport-specific options and contact string for the listener.</p>

<p>The globus_net_manager library aborts the closing of the listening port if this function returns a value other than GLOBUS_SUCCESS. In this case, the globus_net_manager will not call any other <b>globus_net_manager_end_listen</b> functions configured for this listener.</p>

<p><b>Parameters</b></p>
<p><i>manager</i> Pointer to the network manager struct that is being invoked.
<br/>
<i>manager_attr_array</i> An array of attributes associated with the manager. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>task_id</i> An application-specific task ID associated with this network operation.
<br/>
<i>transport</i> The name of the transport associated with this listener.
<br/>
<i>local_contact</i> The transport-specific contact string for the listener [in].
<br/>
<i>attr_array</i> An array of transport attributes associated with the listener. The end of the array is indicated by an attribute containing a NULL scope.</p> <h3>typedef globus_result_t(* globus_net_manager_post_accept) (struct <b>globus_net_manager_s</b> *manager, const <b>globus_net_manager_attr_t</b> *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const <b>globus_net_manager_attr_t</b> *attr_array, <b>globus_net_manager_attr_t</b> **attr_array_out)</h3>
<p>Net Manager Post-Accept Function Signature. A function of this signature, if included in a network manager implementation, is called after accepting a connection on a transport-specific listening port.</p>

<p>The network manager is passed the network transport-specific options and contact string for both ends of the connection. It may modify the attributes of the local side of the connection.</p>

<p>The globus_net_manager library aborts the accept operation if this function returns a value other than GLOBUS_SUCCESS. In this case, the globus_net_manager will not call any other <b>globus_net_manager_post_accept</b> functions configured for this connection.</p>

<p><b>Parameters</b></p>
<p><i>manager</i> Pointer to the network manager struct that is being invoked.
<br/>
<i>manager_attr_array</i> An array of attributes associated with the manager. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>task_id</i> An application-specific task ID associated with this network operation.
<br/>
<i>transport</i> The name of the transport associated with this listener.
<br/>
<i>local_contact</i> The transport-specific contact string for the local side of the connection.
<br/>
<i>remote_contact</i> The transport-specific contact string for the remote side of the connection.
<br/>
<i>attr_array</i> An array of transport attributes associated with the listener. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>attr_array_out</i> A pointer to an array of transport options to apply to the listener prior to returning it to the service. This may be NULL to indicate no change in the options. If non-NULL, this array must be terminated with an attribute having a NULL scope. The array and the members of the <b>globus_net_manager_attr_t</b> struct will be freed by the globus_net_manager library by calling free().</p> <h3>typedef globus_result_t(* globus_net_manager_post_close) (struct <b>globus_net_manager_s</b> *manager, const <b>globus_net_manager_attr_t</b> *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const <b>globus_net_manager_attr_t</b> *attr_array)</h3>
<p>Net Manager Post-Close Function Signature. A function of this signature, if included in a network manager implementation, is called after closing a connection.</p>

<p>The network manager is passed the network transport-specific options and contact string for both ends of the connection.</p>

<p>The globus_net_manager library aborts the close operation if this function returns a value other than GLOBUS_SUCCESS. In this case, the globus_net_manager will not call any other <b>globus_net_manager_pre_close</b> functions configured for this connection.</p>

<p><b>Parameters</b></p>
<p><i>manager</i> Pointer to the network manager struct that is being invoked.
<br/>
<i>manager_attr_array</i> An array of attributes associated with the manager. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>task_id</i> An application-specific task ID associated with this network operation.
<br/>
<i>transport</i> The name of the transport associated with this listener.
<br/>
<i>local_contact</i> The transport-specific contact string for the local side of the connection.
<br/>
<i>remote_contact</i> The transport-specific contact string for the remote side of the connection.
<br/>
<i>attr_array</i> An array of transport attributes associated with the listener. The end of the array is indicated by an attribute containing a NULL scope.</p> <h3>typedef globus_result_t(* globus_net_manager_post_connect) (struct <b>globus_net_manager_s</b> *manager, const <b>globus_net_manager_attr_t</b> *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const <b>globus_net_manager_attr_t</b> *attr_array, <b>globus_net_manager_attr_t</b> **attr_array_out)</h3>
<p>Net Manager Post-Connect Function Signature. A function of this signature, if included in a network manager implementation, is called after establishing a connection to a transport-specific listener.</p>

<p>The network manager is passed the network transport-specific options and contact string for both ends of the connection. It may modify the attributes of the local side of the connection.</p>

<p>The globus_net_manager library aborts the connect operation if this function returns a value other than GLOBUS_SUCCESS. In this case, the globus_net_manager will not call any other <b>globus_net_manager_post_connect</b> functions configured for this connection.</p>

<p><b>Parameters</b></p>
<p><i>manager</i> Pointer to the network manager struct that is being invoked.
<br/>
<i>manager_attr_array</i> An array of attributes associated with the manager. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>task_id</i> An application-specific task ID associated with this network operation.
<br/>
<i>transport</i> The name of the transport associated with this listener.
<br/>
<i>remote_contact</i> The transport-specific contact string for the remote side of the connection.
<br/>
<i>attr_array</i> An array of transport attributes associated with the listener. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>attr_array_out</i> A pointer to an array of transport options to apply to the listener prior to returning it to the service. This may be NULL to indicate no change in the options. If non-NULL, this array must be terminated with an attribute having a NULL scope. The array and the members of the <b>globus_net_manager_attr_t</b> struct will be freed by the globus_net_manager library by calling free().</p> <h3>typedef globus_result_t(* globus_net_manager_post_listen) (struct <b>globus_net_manager_s</b> *manager, const <b>globus_net_manager_attr_t</b> *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const <b>globus_net_manager_attr_t</b> *attr_array, char **local_contact_out, <b>globus_net_manager_attr_t</b> **attr_array_out)</h3>
<p>Net Manager Post-Listen Function Signature. A function of this signature, if included in a network manager implementation, is called after the transport-specific listening port has been created.</p>

<p>The network manager is passed the network transport-specific options and contact string for the listener. It may modify either of these before the transport listener is made available to the service which requested the listening port.</p>

<p>The globus_net_manager library aborts the listen operation if this function returns a value other than GLOBUS_SUCCESS. In this case, the globus_net_manager will not call any other <b>globus_net_manager_post_listen</b> functions configured for this listener.</p>

<p><b>Parameters</b></p>
<p><i>manager</i> Pointer to the network manager struct that is being invoked.
<br/>
<i>manager_attr_array</i> An array of attributes associated with the manager. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>task_id</i> An application-specific task ID associated with this network operation.
<br/>
<i>transport</i> The name of the transport associated with this listener.
<br/>
<i>local_contact</i> The transport-specific contact string for the listener [in].
<br/>
<i>attr_array</i> An array of transport attributes associated with the listener. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>local_contact_out</i> A pointer to the local contact which the network manager wants to return to the service. This may be NULL to indicate no change in the contact. This value will be freed() by the globus_net_manager library.
<br/>
<i>attr_array_out</i> A pointer to an array of transport options to apply to the listener prior to returning it to the service. This may be NULL to indicate no change in the options. If non-NULL, this array must be terminated with an attribute having a NULL scope. The array and the members of the <b>globus_net_manager_attr_t</b> struct will be freed by the globus_net_manager library by calling free().</p> <h3>typedef globus_result_t(* globus_net_manager_pre_accept) (struct <b>globus_net_manager_s</b> *manager, const <b>globus_net_manager_attr_t</b> *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const <b>globus_net_manager_attr_t</b> *attr_array, <b>globus_net_manager_attr_t</b> **attr_array_out)</h3>
<p>Net Manager Pre-Accept Function Signature. A function of this signature, if included in a network manager implementation, is called before accepting a connection on a transport-specific listening port.</p>

<p>The network manager is passed the network transport-specific options and contact string for the listener. It may modify the options before the accept operation is complete.</p>

<p>The globus_net_manager library aborts the accept operation if this function returns a value other than GLOBUS_SUCCESS. In this case, the globus_net_manager will not call any other <b>globus_net_manager_pre_accept</b> functions configured for this listener.</p>

<p><b>Parameters</b></p>
<p><i>manager</i> Pointer to the network manager struct that is being invoked.
<br/>
<i>manager_attr_array</i> An array of attributes associated with the manager. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>task_id</i> An application-specific task ID associated with this network operation.
<br/>
<i>transport</i> The name of the transport associated with this listener.
<br/>
<i>local_contact</i> The transport-specific contact string for the listener.
<br/>
<i>attr_array</i> A NULL-terminated array of transport attributes associated with the listener.
<br/>
<i>attr_array_out</i> A pointer to an array of transport options to apply to the listener prior to returning it to the service. This may be NULL to indicate no change in the options. If non-NULL, this array must be terminated with an attribute having a NULL scope. The array and the members of the <b>globus_net_manager_attr_t</b> struct will be freed by the globus_net_manager library by calling free().</p> <h3>typedef globus_result_t(* globus_net_manager_pre_close) (struct <b>globus_net_manager_s</b> *manager, const <b>globus_net_manager_attr_t</b> *manager_attr_array, const char *task_id, const char *transport, const char *local_contact, const char *remote_contact, const <b>globus_net_manager_attr_t</b> *attr_array)</h3>
<p>Net Manager Pre-Close Function Signature. A function of this signature, if included in a network manager implementation, is called prior to closing a connection.</p>

<p>The network manager is passed the network transport-specific options and contact string for both ends of the connection.</p>

<p>The globus_net_manager library aborts the close operation if this function returns a value other than GLOBUS_SUCCESS. In this case, the globus_net_manager will not call any other <b>globus_net_manager_pre_close</b> functions configured for this connection.</p>

<p><b>Parameters</b></p>
<p><i>manager</i> Pointer to the network manager struct that is being invoked.
<br/>
<i>manager_attr_array</i> An array of attributes associated with the manager. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>task_id</i> An application-specific task ID associated with this network operation.
<br/>
<i>transport</i> The name of the transport associated with this listener.
<br/>
<i>local_contact</i> The transport-specific contact string for the local side of the connection.
<br/>
<i>remote_contact</i> The transport-specific contact string for the remote side of the connection.
<br/>
<i>attr_array</i> An array of transport attributes associated with the listener. The end of the array is indicated by an attribute containing a NULL scope.</p> <h3>typedef globus_result_t(* globus_net_manager_pre_connect) (struct <b>globus_net_manager_s</b> *manager, const <b>globus_net_manager_attr_t</b> *manager_attr_array, const char *task_id, const char *transport, const char *remote_contact, const <b>globus_net_manager_attr_t</b> *attr_array, char **remote_contact_out, <b>globus_net_manager_attr_t</b> **attr_array_out)</h3>
<p>Net Manager Pre-Connect Function Signature. A function of this signature, if included in a network manager implementation, is called after initiating a connection to a transport-specific listener.</p>

<p>The network manager is passed the network transport-specific options and contact string for both ends of the connection. It may modify the attributes of the local side of the connection.</p>

<p>The globus_net_manager library aborts the connect operation if this function returns a value other than GLOBUS_SUCCESS. In this case, the globus_net_manager will not call any other <b>globus_net_manager_pre_connect</b> functions configured for this connection.</p>

<p><b>Parameters</b></p>
<p><i>manager</i> Pointer to the network manager struct that is being invoked.
<br/>
<i>manager_attr_array</i> An array of attributes associated with the manager. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>task_id</i> An application-specific task ID associated with this network operation.
<br/>
<i>transport</i> The name of the transport associated with this listener.
<br/>
<i>remote_contact</i> The transport-specific contact string for the remote side of the connection.
<br/>
<i>attr_array</i> An array of transport attributes associated with the listener. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>remote_contact_out</i> A pointer to the remote contact which the network manager wants to connect to. This may be NULL to indicate no change in the contact. This value will be freed() by the globus_net_manager library.
<br/>
<i>attr_array_out</i> A pointer to an array of transport options to apply to the listener prior to returning it to the service. This may be NULL to indicate no change in the options. If non-NULL, this array must be terminated with an attribute having a NULL scope. The array and the members of the <b>globus_net_manager_attr_t</b> struct will be freed by the globus_net_manager library by calling free().</p> <h3>typedef globus_result_t(* globus_net_manager_pre_listen) (struct <b>globus_net_manager_s</b> *manager, const <b>globus_net_manager_attr_t</b> *manager_attr_array, const char *task_id, const char *transport, const <b>globus_net_manager_attr_t</b> *attr_array, <b>globus_net_manager_attr_t</b> **attr_array_out)</h3>
<p>Net Manager Pre-Listen Function Signature. A function of this signature, if included in a network manager implementation, is called before the transport-specific listening port has been created.</p>

<p>The network manager is passed the network transport-specific options for the listener. It may modify these before the listener is created by the transport.</p>

<p>The globus_net_manager library aborts the listen operation if this function returns a value other than GLOBUS_SUCCESS. In this case, the globus_net_manager will not call any other <b>globus_net_manager_pre_listen</b> functions configured for this listener.</p>

<p><b>Parameters</b></p>
<p><i>manager</i> Pointer to the network manager struct that is being invoked.
<br/>
<i>manager_attr_array</i> An array of attributes associated with the manager. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>task_id</i> An application-specific task ID associated with this network operation.
<br/>
<i>transport</i> The name of the transport associated with this listener.
<br/>
<i>attr_array</i> An array of transport attributes associated with the listener. The end of the array is indicated by an attribute containing a NULL scope.
<br/>
<i>attr_array_out</i> A pointer to an array of transport options to apply to the listener prior to returning it to the service. This may be NULL to indicate no change in the options. If non-NULL, this array must be terminated with an attribute having a NULL scope. The array and the members of the <b>globus_net_manager_attr_t</b> struct will be freed by the globus_net_manager library by calling free().</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_net_manager from the source code.</p>
