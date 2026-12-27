---
title: "globus_xio_tcp_get_remote_numeric_contact(3)"
name: "globus_xio_tcp_get_remote_numeric_contact"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_tcp_get_remote_numeric_contact/"
description: "globus_xio_tcp_driver_cntls – Attributes and Cntls"
---

<p>globus_xio_tcp_driver_cntls – Attributes and Cntls</p>
<p> <br/> - Attributes and Cntls.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_tcp_cmd_t { GLOBUS_XIO_TCP_SET_SERVICE, GLOBUS_XIO_TCP_GET_SERVICE, GLOBUS_XIO_TCP_SET_PORT, GLOBUS_XIO_TCP_GET_PORT, GLOBUS_XIO_TCP_SET_BACKLOG, GLOBUS_XIO_TCP_GET_BACKLOG, GLOBUS_XIO_TCP_SET_LISTEN_RANGE, GLOBUS_XIO_TCP_GET_LISTEN_RANGE, GLOBUS_XIO_TCP_GET_HANDLE, GLOBUS_XIO_TCP_SET_HANDLE, GLOBUS_XIO_TCP_SET_INTERFACE, GLOBUS_XIO_TCP_GET_INTERFACE, GLOBUS_XIO_TCP_SET_RESTRICT_PORT, GLOBUS_XIO_TCP_GET_RESTRICT_PORT, GLOBUS_XIO_TCP_SET_REUSEADDR, GLOBUS_XIO_TCP_GET_REUSEADDR, GLOBUS_XIO_TCP_SET_NO_IPV6, GLOBUS_XIO_TCP_GET_NO_IPV6, GLOBUS_XIO_TCP_SET_CONNECT_RANGE, GLOBUS_XIO_TCP_GET_CONNECT_RANGE, GLOBUS_XIO_TCP_SET_KEEPALIVE, GLOBUS_XIO_TCP_GET_KEEPALIVE, GLOBUS_XIO_TCP_SET_LINGER, GLOBUS_XIO_TCP_GET_LINGER, GLOBUS_XIO_TCP_SET_OOBINLINE, GLOBUS_XIO_TCP_GET_OOBINLINE, GLOBUS_XIO_TCP_SET_SNDBUF, GLOBUS_XIO_TCP_GET_SNDBUF, GLOBUS_XIO_TCP_SET_RCVBUF, GLOBUS_XIO_TCP_GET_RCVBUF, GLOBUS_XIO_TCP_SET_NODELAY, GLOBUS_XIO_TCP_GET_NODELAY, GLOBUS_XIO_TCP_SET_SEND_FLAGS, GLOBUS_XIO_TCP_GET_SEND_FLAGS, GLOBUS_XIO_TCP_GET_LOCAL_CONTACT, GLOBUS_XIO_TCP_GET_LOCAL_NUMERIC_CONTACT, GLOBUS_XIO_TCP_GET_REMOTE_CONTACT, GLOBUS_XIO_TCP_GET_REMOTE_NUMERIC_CONTACT, GLOBUS_XIO_TCP_AFFECT_ATTR_DEFAULTS, GLOBUS_XIO_TCP_SET_BLOCKING_IO, GLOBUS_XIO_TCP_GET_BLOCKING_IO }</p><h3>Functions</h3><pre><code>globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_SERVICE, const char *service_name)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_SERVICE, char **service_name_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_PORT, int listener_port)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_PORT, int *listener_port_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_BACKLOG, int listener_backlog)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_BACKLOG, int *listener_backlog_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_LISTEN_RANGE, int listener_min_port, int listener_max_port)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_LISTEN_RANGE, int *listener_min_port_out, int *listener_max_port_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_HANDLE, globus_xio_system_socket_t *handle_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_HANDLE, globus_xio_system_socket_t *handle_out)
globus_result_t globus_xio_server_cntl (server, driver, GLOBUS_XIO_TCP_GET_HANDLE, globus_xio_system_socket_t *handle_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_HANDLE, globus_xio_system_socket_t handle)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_INTERFACE, const char *interface)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_INTERFACE, char **interface_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_RESTRICT_PORT, globus_bool_t restrict_port)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_RESTRICT_PORT, globus_bool_t *restrict_port_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_REUSEADDR, globus_bool_t resuseaddr)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_REUSEADDR, globus_bool_t *resuseaddr_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_NO_IPV6, globus_bool_t no_ipv6)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_NO_IPV6, globus_bool_t *no_ipv6_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_CONNECT_RANGE, int connector_min_port, int connector_max_port)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_CONNECT_RANGE, int *connector_min_port_out, int *connector_max_port_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_KEEPALIVE, globus_bool_t keepalive)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_SET_KEEPALIVE, globus_bool_t keepalive)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_KEEPALIVE, globus_bool_t *keepalive_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_KEEPALIVE, globus_bool_t *keepalive_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_LINGER, globus_bool_t linger, int linger_time)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_SET_LINGER, globus_bool_t linger, int linger_time)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_LINGER, globus_bool_t *linger_out, int *linger_time_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_LINGER, globus_bool_t *linger_out, int *linger_time_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_OOBINLINE, globus_bool_t oobinline)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_SET_OOBINLINE, globus_bool_t oobinline)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_OOBINLINE, globus_bool_t *oobinline_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_OOBINLINE, globus_bool_t *oobinline_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_SNDBUF, int sndbuf)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_SET_SNDBUF, int sndbuf)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_SNDBUF, int *sndbuf_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_SNDBUF, int *sndbuf_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_RCVBUF, int rcvbuf)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_SET_RCVBUF, int rcvbuf)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_RCVBUF, int *rcvbuf_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_RCVBUF, int *rcvbuf_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_NODELAY, globus_bool_t nodelay)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_SET_NODELAY, globus_bool_t nodelay)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_NODELAY, globus_bool_t *nodelay_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_NODELAY, globus_bool_t *nodelay_out)
globus_result_t globus_xio_data_descriptor_cntl (dd, driver, GLOBUS_XIO_TCP_SET_SEND_FLAGS, int send_flags)
globus_result_t globus_xio_data_descriptor_cntl (dd, driver, GLOBUS_XIO_TCP_GET_SEND_FLAGS, int *send_flags_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_LOCAL_CONTACT, char **contact_string_out)
globus_result_t globus_xio_server_cntl (server, driver, GLOBUS_XIO_TCP_GET_LOCAL_CONTACT, char **contact_string_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_LOCAL_NUMERIC_CONTACT, char **contact_string_out)
globus_result_t globus_xio_server_cntl (server, driver, GLOBUS_XIO_TCP_GET_LOCAL_NUMERIC_CONTACT, char **contact_string_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_REMOTE_CONTACT, char **contact_string_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_REMOTE_NUMERIC_CONTACT, char **contact_string_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_AFFECT_ATTR_DEFAULTS, globus_bool_t affect_global)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_SET_BLOCKING_IO, globus_bool_t use_blocking_io)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_SET_BLOCKING_IO, globus_bool_t use_blocking_io)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_TCP_GET_BLOCKING_IO, globus_bool_t *use_blocking_io_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_TCP_GET_BLOCKING_IO, globus_bool_t *use_blocking_io_out)</code></pre><h2>Detailed Description</h2>
<p>Attributes and Cntls.</p>
<p>Tcp driver specific attrs and cntls.</p>

<p><b>See also</b></p>
<p><b>globus_xio_attr_cntl()</b></p>
<p><b>globus_xio_handle_cntl()</b></p>

<p><b>globus_xio_server_cntl()</b></p>

<p><b>globus_xio_data_descriptor_cntl()</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_tcp_cmd_t</b></h3>
<p>doxygen varargs filter stuff TCP driver specific cntls</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_TCP_SET_SERVICE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_SERVICE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_PORT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_PORT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_BACKLOG </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_BACKLOG </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_LISTEN_RANGE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_LISTEN_RANGE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_HANDLE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b>, <b>globus_xio_server_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_HANDLE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_INTERFACE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_INTERFACE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_RESTRICT_PORT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_RESTRICT_PORT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_REUSEADDR </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_REUSEADDR </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_NO_IPV6 </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_NO_IPV6 </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_CONNECT_RANGE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_CONNECT_RANGE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_KEEPALIVE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_KEEPALIVE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_LINGER </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_LINGER </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_OOBINLINE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_OOBINLINE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_SNDBUF </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_SNDBUF </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_RCVBUF </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_RCVBUF </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_NODELAY </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_NODELAY </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_SEND_FLAGS </i></b></dt> 
<dd>See usage for: <b>globus_xio_data_descriptor_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_SEND_FLAGS </i></b></dt> 
<dd>See usage for: <b>globus_xio_data_descriptor_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_LOCAL_CONTACT </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b>, <b>globus_xio_server_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_LOCAL_NUMERIC_CONTACT </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b>, <b>globus_xio_server_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_REMOTE_CONTACT </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_REMOTE_NUMERIC_CONTACT </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_AFFECT_ATTR_DEFAULTS </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_SET_BLOCKING_IO </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_TCP_GET_BLOCKING_IO </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_AFFECT_ATTR_DEFAULTS</b> , globus_bool_t affect_global)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Change the default attr values.</p>

<p><b>Parameters</b></p>
<p><i>affect_global</i> If GLOBUS_TRUE, any future cntls on this attr will access the global default attr (which all new attrs are initialized from) The default is GLOBUS_FALSE. Note: this should only be used at the application level and there should only be one. There is no mutex protecting the global attr. This feature should not be abused. There are some attrs that make no sense to change globally. Attrs that do include the tcp port range stuff, socket buffer sizes, etc.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_BACKLOG</b> , int * listener_backlog_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the listener backlog on an attr.</p>

<p><b>Parameters</b></p>
<p><i>listener_backlog_out</i> The backlog will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_BLOCKING_IO</b> , globus_bool_t * use_blocking_io_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the blocking io status in use or in attr.</p>

<p><b>Parameters</b></p>
<p><i>use_blocking_io_out</i> The flag will be set here. GLOBUS_TRUE for enabled.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_CONNECT_RANGE</b> , int * connector_min_port_out, int * connector_max_port_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp source port range on an attr.</p>

<p><b>Parameters</b></p>
<p><i>connector_min_port_out</i> The lower bound will be stored here.
<br/>
<i>connector_max_port_out</i> The upper bound will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_HANDLE</b> , globus_xio_system_socket_t * handle_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp socket handle on an attr, handle, or server.</p>

<p><b>Parameters</b></p>
<p><i>handle_out</i> The tcp socket will be stored here. If none is set, GLOBUS_XIO_TCP_INVALID_HANDLE will be set.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_INTERFACE</b> , char ** interface_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the interface on the attr.</p>

<p><b>Parameters</b></p>
<p><i>interface_out</i> A pointer to the interface will be stored here If one is set, NULL will be passed back. Otherwise, the interface will be duplicated with strdup() and the user should call free() on it.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_KEEPALIVE</b> , globus_bool_t * keepalive_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp keepalive flag.</p>

<p><b>Parameters</b></p>
<p><i>keepalive_out</i> The tcp keepalive flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_LINGER</b> , globus_bool_t * linger_out, int * linger_time_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp linger flag and time.</p>

<p><b>Parameters</b></p>
<p><i>linger_out</i> The linger flag will be stored here.
<br/>
<i>linger_time_out</i> The linger time will be set here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_LISTEN_RANGE</b> , int * listener_min_port_out, int * listener_max_port_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp port range on an attr.</p>

<p><b>Parameters</b></p>
<p><i>listener_min_port_out</i> The lower bound will be stored here.
<br/>
<i>listener_max_port_out</i> The upper bound will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_NO_IPV6</b> , globus_bool_t * no_ipv6_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the no ipv6 flag on an attr.</p>

<p><b>Parameters</b></p>
<p><i>no_ipv6_out</i> The no ipv6 flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_NODELAY</b> , globus_bool_t * nodelay_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp nodelay flag.</p>

<p><b>Parameters</b></p>
<p><i>nodelay_out</i> The no delay flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_OOBINLINE</b> , globus_bool_t * oobinline_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the oobinline flag.</p>

<p><b>Parameters</b></p>
<p><i>oobinline_out</i> The oobinline flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_PORT</b> , int * listener_port_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp port number to bind to.</p>

<p><b>Parameters</b></p>
<p><i>listener_port_out</i> The port will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_RCVBUF</b> , int * rcvbuf_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp receive buffer size on the attr or handle.</p>

<p><b>Parameters</b></p>
<p><i>rcvbuf_out</i> The receive buffer size will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_RESTRICT_PORT</b> , globus_bool_t * restrict_port_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the restrict port flag.</p>

<p><b>Parameters</b></p>
<p><i>restrict_port_out</i> The restrict port flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_REUSEADDR</b> , globus_bool_t * resuseaddr_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the reuseaddr flag on an attr.</p>

<p><b>Parameters</b></p>
<p><i>resuseaddr_out</i> The reuseaddr flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_SERVICE</b> , char ** service_name_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp service name to bind to.</p>

<p><b>Parameters</b></p>
<p><i>service_name_out</i> A pointer to the service name will be stored here If none is set, NULL will be passed back. Otherwise, the name will be duplicated with strdup() and the user should call free() on it.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_GET_SNDBUF</b> , int * sndbuf_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp send buffer size on the attr or handle.</p>

<p><b>Parameters</b></p>
<p><i>sndbuf_out</i> The send buffer size will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_BACKLOG</b> , int listener_backlog)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the listener backlog on a server.</p>

<p>Used only on attrs for <b>globus_xio_server_create()</b>. The default backlog is -1 (system maximum)</p>

<p><b>Parameters</b></p>
<p><i>listener_backlog</i> This indicates the maximum length of the system's queue of pending connections. Any connection attempts when the queue is full will fail. If backlog is equal to -1, then the system-specific maximum queue length will be used.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_BLOCKING_IO</b> , globus_bool_t use_blocking_io)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Enable true blocking io when making globus_xio_read/write() calls. Note: use with caution. you can deadlock an entire app with this.</p>

<p><b>Parameters</b></p>
<p><i>use_blocking_io</i> If GLOBUS_TRUE, true blocking io will be enabled. GLOBUS_FALSE will disable it (default);</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_CONNECT_RANGE</b> , int connector_min_port, int connector_max_port)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the tcp port range to confine the server to.</p>

<p>Used only on attrs for <b>globus_xio_register_open()</b>. It overrides the range set in the GLOBUS_TCP_SOURCE_RANGE env variable. If 'restrict port' is true, the connecting socket's local port will be constrained to the range specified.</p>

<p><b>Parameters</b></p>
<p><i>connector_min_port</i> The lower bound on the listener port. (default 0 -- no bound)
<br/>
<i>connector_max_port</i> The upper bound on the listener port. (default 0 -- no bound)</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_TCP_SET_RESTRICT_PORT</b></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_HANDLE</b> , globus_xio_system_socket_t handle)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the tcp socket to use for a handle or server.</p>

<p>Used only on attrs for <b>globus_xio_server_create()</b> or <b>globus_xio_register_open()</b>.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Use this handle (fd or SOCKET) for the listener or connection. Note: close() will not be called on this handle.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_INTERFACE</b> , const char * interface)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the interface to bind a listener or connection to.</p>

<p>Used only on attrs for <b>globus_xio_server_create()</b> or <b>globus_xio_register_open</b>.</p>

<p><b>Parameters</b></p>
<p><i>interface</i> The interface to use. Can be a hostname or numeric IP</p>
<p>string opt: iface=<i>string</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_KEEPALIVE</b> , globus_bool_t keepalive)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Enable tcp keepalive.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to determine whether or not to periodically send &quot;keepalive&quot; messages on a connected socket handle. This may enable earlier detection of broken connections.</p>

<p><b>Parameters</b></p>
<p><i>keepalive</i> GLOBUS_TRUE to enable, GLOBUS_FALSE to disable (default)</p>
<p>string opt: keepalive=<i>bool</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_LINGER</b> , globus_bool_t linger, int linger_time)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set tcp linger.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to determine what to do when data is in the socket's buffer when the socket is closed. If linger is set to true, then the close operation will block until the socket buffers are empty, or the linger_time has expired. If this is enabled, any data remaining after the linger time has expired, will be discarded. If this is disabled, close finishes immediately, but the OS will still attempt to transmit the remaining data.</p>

<p><b>Parameters</b></p>
<p><i>linger</i> GLOBUS_TRUE to enable, GLOBUS_FALSE to disable (default)
<br/>
<i>linger_time</i> The time (in seconds) to block at close time if linger is true and data is queued in the socket buffer.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_LISTEN_RANGE</b> , int listener_min_port, int listener_max_port)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the tcp port range to confine the server to.</p>

<p>Used only on attrs for <b>globus_xio_server_create()</b> where no specific service or port has been set. It overrides the range set in the GLOBUS_TCP_PORT_RANGE env variable. If 'restrict port' is true, the server's listening port will be constrained to the range specified.</p>

<p><b>Parameters</b></p>
<p><i>listener_min_port</i> The lower bound on the listener port. (default 0 -- no bound)
<br/>
<i>listener_max_port</i> The upper bound on the listener port. (default 0 -- no bound)</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_TCP_SET_RESTRICT_PORT</b></p>
<p>string opt: listen_range=<i>int</i>,<i>int</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_NO_IPV6</b> , globus_bool_t no_ipv6)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Restrict to IPV4 only.</p>

<p>Used only on attrs for <b>globus_xio_server_create()</b> or <b>globus_xio_register_open()</b>. Disallow IPV6 sockets from being used (default is to use either ipv4 or ipv6)</p>

<p><b>Parameters</b></p>
<p><i>no_ipv6</i> GLOBUS_TRUE to disallow ipv6, GLOBUS_FALSE to allow (default)</p>
<p>string opt: noipv6=<i>bool</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_NODELAY</b> , globus_bool_t nodelay)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Disable Nagle's algorithm.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to determine whether or not to disable Nagle's algorithm. If set to GLOBUS_TRUE, the socket will send packets as soon as possible with no unnecessary delays introduced.</p>

<p><b>Parameters</b></p>
<p><i>nodelay</i> GLOBUS_TRUE to disable nagle, GLOBUS_FALSE to enable (default)</p>
<p>string opt: nodelay=<i>bool</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_OOBINLINE</b> , globus_bool_t oobinline)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Receive out of band data (tcp urgent data) in normal stream.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to choose whether out-of-band data is received in the normal data queue. (Currently, there is no other way to receive OOB data)</p>

<p><b>Parameters</b></p>
<p><i>oobinline</i> GLOBUS_TRUE to enable, GLOBUS_FALSE to disable (default)</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_PORT</b> , int listener_port)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the tcp port number to bind to.</p>

<p>Used only on attrs for <b>globus_xio_server_create()</b>. The default port number is 0 (system assigned)</p>

<p><b>Parameters</b></p>
<p><i>listener_port</i> The port number to use when setting up the listener. If the service name is also set, this will only be used if that can't be resolved.</p>
<p>string opt: port=<i>int</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_RCVBUF</b> , int rcvbuf)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the tcp socket receive buffer size.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to set the size of the receive buffer used on the socket. The receive buffer size is often used by the operating system to choose the appropriate TCP window size.</p>

<p><b>Parameters</b></p>
<p><i>rcvbuf</i> The receive buffer size in bytes. (default is system specific)</p>
<p>string opt: rcvbuf=<i>formatted int</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_RESTRICT_PORT</b> , globus_bool_t restrict_port)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Enable or disable the listener or connector range constraints.</p>

<p>Used only on attrs for <b>globus_xio_server_create()</b> or <b>globus_xio_register_open()</b>. This enables or ignores the port range found in the attr or in then env. By default, those ranges are enabled.</p>

<p><b>Parameters</b></p>
<p><i>restrict_port</i> GLOBUS_TRUE to enable (default), GLOBUS_FALSE to disable.</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_TCP_SET_LISTEN_RANGE</b></p>
<p><b>GLOBUS_XIO_TCP_SET_CONNECT_RANGE</b></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_REUSEADDR</b> , globus_bool_t resuseaddr)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Reuse addr when binding.</p>

<p>Used only on attrs for <b>globus_xio_server_create()</b> or <b>globus_xio_register_open()</b> to determine whether or not to allow reuse of addresses when binding a socket to a port number.</p>

<p><b>Parameters</b></p>
<p><i>resuseaddr</i> GLOBUS_TRUE to allow, GLOBUS_FALSE to disallow (default)</p>
<p>string opt: reuse=<i>bool</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_SERVICE</b> , const char * service_name)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the tcp service name to bind to.</p>

<p>Used only on attrs for <b>globus_xio_server_create()</b>.</p>

<p><b>Parameters</b></p>
<p><i>service_name</i> The service name to use when setting up the listener. If the service name cannot be resolved, the port (if one is set) will be used instead.</p>
<p>string opt: port=<i>string</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_TCP_SET_SNDBUF</b> , int sndbuf)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the tcp socket send buffer size.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to set the size of the send buffer used on the socket.</p>

<p><b>Parameters</b></p>
<p><i>sndbuf</i> The send buffer size in bytes to use. (default is system specific)</p>
<p>string opt: sndbuf=<i>formatted int</i></p> <h3>globus_result_t globus_xio_data_descriptor_cntl (dd , driver , <b>GLOBUS_XIO_TCP_GET_SEND_FLAGS</b> , int * send_flags_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get tcp send flags.</p>

<p><b>Parameters</b></p>
<p><i>send_flags_out</i> The flags to use will be stored here.</p> <h3>globus_result_t globus_xio_data_descriptor_cntl (dd , driver , <b>GLOBUS_XIO_TCP_SET_SEND_FLAGS</b> , int send_flags)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set tcp send flags.</p>

<p>Used only for data descriptors to write calls.</p>

<p><b>Parameters</b></p>
<p><i>send_flags</i> The flags to use when sending data.</p>
<p><b>See also</b></p>
<p><b>globus_xio_tcp_send_flags_t</b></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_BLOCKING_IO</b> , globus_bool_t * use_blocking_io_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the blocking io status in use or in attr.</p>

<p><b>Parameters</b></p>
<p><i>use_blocking_io_out</i> The flag will be set here. GLOBUS_TRUE for enabled.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_HANDLE</b> , globus_xio_system_socket_t * handle_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp socket handle on an attr, handle, or server.</p>

<p><b>Parameters</b></p>
<p><i>handle_out</i> The tcp socket will be stored here. If none is set, GLOBUS_XIO_TCP_INVALID_HANDLE will be set.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_KEEPALIVE</b> , globus_bool_t * keepalive_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp keepalive flag.</p>

<p><b>Parameters</b></p>
<p><i>keepalive_out</i> The tcp keepalive flag will be stored here.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_LINGER</b> , globus_bool_t * linger_out, int * linger_time_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp linger flag and time.</p>

<p><b>Parameters</b></p>
<p><i>linger_out</i> The linger flag will be stored here.
<br/>
<i>linger_time_out</i> The linger time will be set here.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_LOCAL_CONTACT</b> , char ** contact_string_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get local socket info.</p>

<p><b>Parameters</b></p>
<p><i>contact_string_out</i> A pointer to a contact string for the local end of a connected socket or listener will be stored here. The user should free() it when done with it. It will be in the format: &lt;hostname&gt;:&lt;port&gt;</p>
<p><b>See also</b></p>
<p><b>globus_xio_server_get_contact_string()</b></p>
<p><b>GLOBUS_XIO_GET_LOCAL_CONTACT</b></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_LOCAL_NUMERIC_CONTACT</b> , char ** contact_string_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get local socket info.</p>

<p><b>Parameters</b></p>
<p><i>contact_string_out</i> A pointer to a contact string for the local end of a connected socket or listener will be stored here. The user should free() it when done with it. It will be in the format: &lt;ip&gt;:&lt;port&gt;</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_GET_LOCAL_NUMERIC_CONTACT</b></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_NODELAY</b> , globus_bool_t * nodelay_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp nodelay flag.</p>

<p><b>Parameters</b></p>
<p><i>nodelay_out</i> The no delay flag will be stored here.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_OOBINLINE</b> , globus_bool_t * oobinline_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the oobinline flag.</p>

<p><b>Parameters</b></p>
<p><i>oobinline_out</i> The oobinline flag will be stored here.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_RCVBUF</b> , int * rcvbuf_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp receive buffer size on the attr or handle.</p>

<p><b>Parameters</b></p>
<p><i>rcvbuf_out</i> The receive buffer size will be stored here.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_REMOTE_CONTACT</b> , char ** contact_string_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get remote socket info.</p>

<p><b>Parameters</b></p>
<p><i>contact_string_out</i> A pointer to a contact string for the remote end of a connected socket will be stored here. The user should free() it when done with it. It will be in the format: &lt;hostname&gt;:&lt;port&gt;</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_GET_REMOTE_CONTACT</b></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_REMOTE_NUMERIC_CONTACT</b> , char ** contact_string_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get remote socket info.</p>

<p><b>Parameters</b></p>
<p><i>contact_string_out</i> A pointer to a contact string for the remote end of a connected socket will be stored here. The user should free() it when done with it. It will be in the format: &lt;ip&gt;:&lt;port&gt;</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_GET_REMOTE_NUMERIC_CONTACT</b></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_GET_SNDBUF</b> , int * sndbuf_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp send buffer size on the attr or handle.</p>

<p><b>Parameters</b></p>
<p><i>sndbuf_out</i> The send buffer size will be stored here.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_SET_BLOCKING_IO</b> , globus_bool_t use_blocking_io)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Enable true blocking io when making globus_xio_read/write() calls. Note: use with caution. you can deadlock an entire app with this.</p>

<p><b>Parameters</b></p>
<p><i>use_blocking_io</i> If GLOBUS_TRUE, true blocking io will be enabled. GLOBUS_FALSE will disable it (default);</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_SET_KEEPALIVE</b> , globus_bool_t keepalive)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Enable tcp keepalive.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to determine whether or not to periodically send &quot;keepalive&quot; messages on a connected socket handle. This may enable earlier detection of broken connections.</p>

<p><b>Parameters</b></p>
<p><i>keepalive</i> GLOBUS_TRUE to enable, GLOBUS_FALSE to disable (default)</p>
<p>string opt: keepalive=<i>bool</i></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_SET_LINGER</b> , globus_bool_t linger, int linger_time)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set tcp linger.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to determine what to do when data is in the socket's buffer when the socket is closed. If linger is set to true, then the close operation will block until the socket buffers are empty, or the linger_time has expired. If this is enabled, any data remaining after the linger time has expired, will be discarded. If this is disabled, close finishes immediately, but the OS will still attempt to transmit the remaining data.</p>

<p><b>Parameters</b></p>
<p><i>linger</i> GLOBUS_TRUE to enable, GLOBUS_FALSE to disable (default)
<br/>
<i>linger_time</i> The time (in seconds) to block at close time if linger is true and data is queued in the socket buffer.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_SET_NODELAY</b> , globus_bool_t nodelay)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Disable Nagle's algorithm.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to determine whether or not to disable Nagle's algorithm. If set to GLOBUS_TRUE, the socket will send packets as soon as possible with no unnecessary delays introduced.</p>

<p><b>Parameters</b></p>
<p><i>nodelay</i> GLOBUS_TRUE to disable nagle, GLOBUS_FALSE to enable (default)</p>
<p>string opt: nodelay=<i>bool</i></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_SET_OOBINLINE</b> , globus_bool_t oobinline)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Receive out of band data (tcp urgent data) in normal stream.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to choose whether out-of-band data is received in the normal data queue. (Currently, there is no other way to receive OOB data)</p>

<p><b>Parameters</b></p>
<p><i>oobinline</i> GLOBUS_TRUE to enable, GLOBUS_FALSE to disable (default)</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_SET_RCVBUF</b> , int rcvbuf)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the tcp socket receive buffer size.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to set the size of the receive buffer used on the socket. The receive buffer size is often used by the operating system to choose the appropriate TCP window size.</p>

<p><b>Parameters</b></p>
<p><i>rcvbuf</i> The receive buffer size in bytes. (default is system specific)</p>
<p>string opt: rcvbuf=<i>formatted int</i></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_TCP_SET_SNDBUF</b> , int sndbuf)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the tcp socket send buffer size.</p>

<p>Used on attrs for <b>globus_xio_server_create()</b>, <b>globus_xio_register_open()</b> and with <b>globus_xio_handle_cntl()</b> to set the size of the send buffer used on the socket.</p>

<p><b>Parameters</b></p>
<p><i>sndbuf</i> The send buffer size in bytes to use. (default is system specific)</p>
<p>string opt: sndbuf=<i>formatted int</i></p> <h3>globus_result_t globus_xio_server_cntl (server , driver , <b>GLOBUS_XIO_TCP_GET_HANDLE</b> , globus_xio_system_socket_t * handle_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the tcp socket handle on an attr, handle, or server.</p>

<p><b>Parameters</b></p>
<p><i>handle_out</i> The tcp socket will be stored here. If none is set, GLOBUS_XIO_TCP_INVALID_HANDLE will be set.</p> <h3>globus_result_t globus_xio_server_cntl (server , driver , <b>GLOBUS_XIO_TCP_GET_LOCAL_CONTACT</b> , char ** contact_string_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get local socket info.</p>

<p><b>Parameters</b></p>
<p><i>contact_string_out</i> A pointer to a contact string for the local end of a connected socket or listener will be stored here. The user should free() it when done with it. It will be in the format: &lt;hostname&gt;:&lt;port&gt;</p>
<p><b>See also</b></p>
<p><b>globus_xio_server_get_contact_string()</b></p>
<p><b>GLOBUS_XIO_GET_LOCAL_CONTACT</b></p> <h3>globus_result_t globus_xio_server_cntl (server , driver , <b>GLOBUS_XIO_TCP_GET_LOCAL_NUMERIC_CONTACT</b> , char ** contact_string_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get local socket info.</p>

<p><b>Parameters</b></p>
<p><i>contact_string_out</i> A pointer to a contact string for the local end of a connected socket or listener will be stored here. The user should free() it when done with it. It will be in the format: &lt;ip&gt;:&lt;port&gt;</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_GET_LOCAL_NUMERIC_CONTACT</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
