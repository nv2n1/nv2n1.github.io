---
title: "globus_xio_udp_get_numeric_contact(3)"
name: "globus_xio_udp_get_numeric_contact"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_udp_get_numeric_contact/"
description: "globus_xio_udp_driver_cntls – Attributes and Cntls"
---

<p>globus_xio_udp_driver_cntls – Attributes and Cntls</p>
<p> <br/> - Attributes and Cntls.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_udp_cmd_t { GLOBUS_XIO_UDP_SET_HANDLE, GLOBUS_XIO_UDP_SET_SERVICE, GLOBUS_XIO_UDP_GET_SERVICE, GLOBUS_XIO_UDP_SET_PORT, GLOBUS_XIO_UDP_GET_PORT, GLOBUS_XIO_UDP_SET_LISTEN_RANGE, GLOBUS_XIO_UDP_GET_LISTEN_RANGE, GLOBUS_XIO_UDP_SET_INTERFACE, GLOBUS_XIO_UDP_GET_INTERFACE, GLOBUS_XIO_UDP_SET_RESTRICT_PORT, GLOBUS_XIO_UDP_GET_RESTRICT_PORT, GLOBUS_XIO_UDP_SET_REUSEADDR, GLOBUS_XIO_UDP_GET_REUSEADDR, GLOBUS_XIO_UDP_SET_NO_IPV6, GLOBUS_XIO_UDP_GET_NO_IPV6, GLOBUS_XIO_UDP_GET_HANDLE, GLOBUS_XIO_UDP_SET_SNDBUF, GLOBUS_XIO_UDP_GET_SNDBUF, GLOBUS_XIO_UDP_SET_RCVBUF, GLOBUS_XIO_UDP_GET_RCVBUF, GLOBUS_XIO_UDP_GET_CONTACT, GLOBUS_XIO_UDP_GET_NUMERIC_CONTACT, GLOBUS_XIO_UDP_SET_CONTACT, GLOBUS_XIO_UDP_CONNECT, GLOBUS_XIO_UDP_SET_MULTICAST }</p><h3>Functions</h3><pre><code>globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_HANDLE, globus_xio_system_socket_t handle)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_SERVICE, const char *service_name)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_GET_SERVICE, char **service_name_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_PORT, int listener_port)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_GET_PORT, int *listener_port_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_LISTEN_RANGE, int listener_min_port, int listener_max_port)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_GET_LISTEN_RANGE, int *listener_min_port_out, int *listener_max_port_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_INTERFACE, const char *interface)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_GET_INTERFACE, char **interface_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_RESTRICT_PORT, globus_bool_t restrict_port)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_GET_RESTRICT_PORT, globus_bool_t *restrict_port_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_REUSEADDR, globus_bool_t resuseaddr)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_GET_REUSEADDR, globus_bool_t *resuseaddr_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_NO_IPV6, globus_bool_t no_ipv6)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_GET_NO_IPV6, globus_bool_t *no_ipv6_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_GET_HANDLE, globus_xio_system_socket_t *handle_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_UDP_GET_HANDLE, globus_xio_system_socket_t *handle_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_SNDBUF, int sndbuf)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_UDP_SET_SNDBUF, int sndbuf)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_GET_SNDBUF, int *sndbuf_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_UDP_GET_SNDBUF, int *sndbuf_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_RCVBUF, int rcvbuf)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_UDP_SET_RCVBUF, int rcvbuf)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_GET_RCVBUF, int *rcvbuf_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_UDP_GET_RCVBUF, int *rcvbuf_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_UDP_GET_CONTACT, char **contact_string_out)
globus_result_t globus_xio_data_descriptor_cntl (dd, driver, GLOBUS_XIO_UDP_GET_CONTACT, char **contact_string_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_UDP_GET_NUMERIC_CONTACT, char **contact_string_out)
globus_result_t globus_xio_data_descriptor_cntl (dd, driver, GLOBUS_XIO_UDP_GET_NUMERIC_CONTACT, char **contact_string_out)
globus_result_t globus_xio_data_descriptor_cntl (dd, driver, GLOBUS_XIO_UDP_SET_CONTACT, char *contact_string)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_UDP_CONNECT, char *contact_string)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_UDP_SET_MULTICAST, char *contact_string)</code></pre><h2>Detailed Description</h2>
<p>Attributes and Cntls.</p>
<p>UDP driver specific attrs and cntls.</p>

<p><b>See also</b></p>
<p><b>globus_xio_attr_cntl()</b></p>
<p><b>globus_xio_handle_cntl()</b></p>

<p><b>globus_xio_data_descriptor_cntl()</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_udp_cmd_t</b></h3>
<p>doxygen varargs filter stuff UDP driver specific cntls</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_UDP_SET_HANDLE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_SERVICE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_SERVICE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_PORT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_PORT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_LISTEN_RANGE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_LISTEN_RANGE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_INTERFACE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_INTERFACE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_RESTRICT_PORT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_RESTRICT_PORT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_REUSEADDR </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_REUSEADDR </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_NO_IPV6 </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_NO_IPV6 </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_HANDLE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_SNDBUF </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_SNDBUF </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_RCVBUF </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_RCVBUF </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_CONTACT </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b>, <b>globus_xio_data_descriptor_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_GET_NUMERIC_CONTACT </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b>, <b>globus_xio_data_descriptor_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_CONTACT </i></b></dt> 
<dd>See usage for: <b>globus_xio_data_descriptor_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_CONNECT </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_UDP_SET_MULTICAST </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_GET_HANDLE</b> , globus_xio_system_socket_t * handle_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the socket handle on an attr or handle.</p>

<p><b>Parameters</b></p>
<p><i>handle_out</i> The udp socket will be stored here. If none is set, GLOBUS_XIO_UDP_INVALID_HANDLE will be set.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_GET_INTERFACE</b> , char ** interface_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the interface on the attr.</p>

<p><b>Parameters</b></p>
<p><i>interface_out</i> A pointer to the interface will be stored here If one is set, NULL will be passed back. Otherwise, the interface will be duplicated with strdup() and the user should call free() on it.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_GET_LISTEN_RANGE</b> , int * listener_min_port_out, int * listener_max_port_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the udp port range on an attr.</p>

<p><b>Parameters</b></p>
<p><i>listener_min_port_out</i> The lower bound will be stored here.
<br/>
<i>listener_max_port_out</i> The upper bound will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_GET_NO_IPV6</b> , globus_bool_t * no_ipv6_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the no ipv6 flag on an attr.</p>

<p><b>Parameters</b></p>
<p><i>no_ipv6_out</i> The no ipv6 flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_GET_PORT</b> , int * listener_port_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. the port number to listen on.</p>

<p><b>Parameters</b></p>
<p><i>listener_port_out</i> The port will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_GET_RCVBUF</b> , int * rcvbuf_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the receive buffer size on the attr or handle.</p>

<p><b>Parameters</b></p>
<p><i>rcvbuf_out</i> The receive buffer size will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_GET_RESTRICT_PORT</b> , globus_bool_t * restrict_port_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the restrict port flag.</p>

<p><b>Parameters</b></p>
<p><i>restrict_port_out</i> The restrict port flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_GET_REUSEADDR</b> , globus_bool_t * resuseaddr_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the reuseaddr flag on an attr.</p>

<p><b>Parameters</b></p>
<p><i>resuseaddr_out</i> The reuseaddr flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_GET_SERVICE</b> , char ** service_name_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the service name to listen on.</p>

<p><b>Parameters</b></p>
<p><i>service_name_out</i> A pointer to the service name will be stored here If none is set, NULL will be passed back. Otherwise, the name will be duplicated with strdup() and the user should call free() on it.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_GET_SNDBUF</b> , int * sndbuf_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the send buffer size on the attr or handle.</p>

<p><b>Parameters</b></p>
<p><i>sndbuf_out</i> The send buffer size will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_HANDLE</b> , globus_xio_system_socket_t handle)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the udp socket to use.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Use this handle (fd or SOCKET). Note: close() will not be called on this handle.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_INTERFACE</b> , const char * interface)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the interface to bind the socket to.</p>

<p><b>Parameters</b></p>
<p><i>interface</i> The interface to use. Can be a hostname or numeric IP</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_LISTEN_RANGE</b> , int listener_min_port, int listener_max_port)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the port range to confine the listener to.</p>

<p>Used only where no specific service or port has been set. It overrides the range set in the GLOBUS_UDP_PORT_RANGE env variable. If 'restrict port' is true, the listening port will be constrained to the range specified.</p>

<p><b>Parameters</b></p>
<p><i>listener_min_port</i> The lower bound on the listener port. (default 0 -- no bound)
<br/>
<i>listener_max_port</i> The upper bound on the listener port. (default 0 -- no bound)</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_UDP_SET_RESTRICT_PORT</b></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_MULTICAST</b> , char * contact_string)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Join a multicast group.</p>

<p>Specify a multicast group to join. All packets received will be to the specified multicast address. Do not use <b>GLOBUS_XIO_UDP_CONNECT</b>, <b>GLOBUS_XIO_UDP_SET_PORT</b>, or pass a contact string on the open. Consider using <b>GLOBUS_XIO_UDP_SET_REUSEADDR</b> to allow other apps to join this group. Use <b>GLOBUS_XIO_UDP_SET_INTERFACE</b> to specify the interface to use. Will not affect handles set with <b>GLOBUS_XIO_UDP_SET_HANDLE</b>. <b>GLOBUS_XIO_UDP_SET_RESTRICT_PORT</b> is ignored.</p>

<p><b>Parameters</b></p>
<p><i>contact_string</i> A pointer to a contact string of the multicast group to join with the format: &lt;hostname/ip&gt;:&lt;port/service&gt;</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_NO_IPV6</b> , globus_bool_t no_ipv6)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Restrict to IPV4 only.</p>

<p>Disallow IPV6 sockets from being used (default is to use either ipv4 or ipv6)</p>

<p><b>Parameters</b></p>
<p><i>no_ipv6</i> GLOBUS_TRUE to disallow ipv6, GLOBUS_FALSE to allow (default)</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_PORT</b> , int listener_port)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the port number to listen on.</p>

<p>The default is 0 (system assigned)</p>

<p><b>Parameters</b></p>
<p><i>listener_port</i> The port number to use when setting up the listener. If the service name is also set, this will only be used if that can't be resolved.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_RCVBUF</b> , int rcvbuf)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the socket receive buffer size.</p>

<p>Used to set the size of the receive buffer used on the socket.</p>

<p><b>Parameters</b></p>
<p><i>rcvbuf</i> The receive buffer size in bytes. (default is system specific)</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_RESTRICT_PORT</b> , globus_bool_t restrict_port)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Enable or disable the listener range constraints.</p>

<p>This enables or ignores the port range found in the attr or in then env. By default, those ranges are enabled.</p>

<p><b>Parameters</b></p>
<p><i>restrict_port</i> GLOBUS_TRUE to enable (default), GLOBUS_FALSE to disable.</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_UDP_SET_LISTEN_RANGE</b></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_REUSEADDR</b> , globus_bool_t resuseaddr)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Reuse addr when binding.</p>

<p>Used to determine whether or not to allow reuse of addresses when binding a socket to a port number.</p>

<p><b>Parameters</b></p>
<p><i>resuseaddr</i> GLOBUS_TRUE to allow, GLOBUS_FALSE to disallow (default)</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_SERVICE</b> , const char * service_name)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the udp service name to listen on.</p>

<p><b>Parameters</b></p>
<p><i>service_name</i> The service name to use when setting up the listener. If the service name cannot be resolved, the port (if one is set) will be used instead.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_UDP_SET_SNDBUF</b> , int sndbuf)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the socket send buffer size.</p>

<p>Used to set the size of the send buffer used on the socket.</p>

<p><b>Parameters</b></p>
<p><i>sndbuf</i> The send buffer size in bytes to use. (default is system specific)</p> <h3>globus_result_t globus_xio_data_descriptor_cntl (dd , driver , <b>GLOBUS_XIO_UDP_GET_CONTACT</b> , char ** contact_string_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the contact string associated with a handle or data descriptor.</p>

<p>Use with <b>globus_xio_handle_cntl()</b> to get a contact string for the udp listener. Use with <b>globus_xio_data_descriptor_cntl()</b> to get the sender's contact string from a data descriptor passed to <b>globus_xio_register_read()</b>.</p>

<p><b>Parameters</b></p>
<p><i>contact_string_out</i> A pointer to a contact string will be stored here. The user should free() it when done with it. It will be in the format: &lt;hostname&gt;:&lt;port&gt;</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_GET_LOCAL_CONTACT</b></p> <h3>globus_result_t globus_xio_data_descriptor_cntl (dd , driver , <b>GLOBUS_XIO_UDP_GET_NUMERIC_CONTACT</b> , char ** contact_string_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the contact string associated with a handle or data descriptor.</p>

<p>Use with <b>globus_xio_handle_cntl()</b> to get a contact string for the udp listener. Use with <b>globus_xio_data_descriptor_cntl()</b> to get the sender's contact string from a data descriptor passed to <b>globus_xio_register_read()</b>.</p>

<p><b>Parameters</b></p>
<p><i>contact_string_out</i> A pointer to a contact string will be stored here. The user should free() it when done with it. It will be in the format: &lt;ip&gt;:&lt;port&gt;</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_GET_LOCAL_NUMERIC_CONTACT</b></p> <h3>globus_result_t globus_xio_data_descriptor_cntl (dd , driver , <b>GLOBUS_XIO_UDP_SET_CONTACT</b> , char * contact_string)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the destination contact.</p>

<p>Use on a data descriptor passed to <b>globus_xio_register_write()</b> to specify the recipient of the data. This is necessary with unconnected handles or to send to recipients other than the connected one.</p>

<p><b>Parameters</b></p>
<p><i>contact_string</i> A pointer to a contact string of the format &lt;hostname/ip&gt;:&lt;port/service&gt;</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_UDP_CONNECT</b></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_UDP_CONNECT</b> , char * contact_string)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the default destination contact.</p>

<p>Connecting a handle to a specific contact blocks packets from any other contact. It also sets the default destination of all outgoing packets so, using <b>GLOBUS_XIO_UDP_SET_CONTACT</b> is unnecessary.</p>

<p><b>Parameters</b></p>
<p><i>contact_string</i> A pointer to a contact string of the format &lt;hostname/ip&gt;:&lt;port/service&gt;</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_UDP_GET_CONTACT</b> , char ** contact_string_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the contact string associated with a handle or data descriptor.</p>

<p>Use with <b>globus_xio_handle_cntl()</b> to get a contact string for the udp listener. Use with <b>globus_xio_data_descriptor_cntl()</b> to get the sender's contact string from a data descriptor passed to <b>globus_xio_register_read()</b>.</p>

<p><b>Parameters</b></p>
<p><i>contact_string_out</i> A pointer to a contact string will be stored here. The user should free() it when done with it. It will be in the format: &lt;hostname&gt;:&lt;port&gt;</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_GET_LOCAL_CONTACT</b></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_UDP_GET_HANDLE</b> , globus_xio_system_socket_t * handle_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the socket handle on an attr or handle.</p>

<p><b>Parameters</b></p>
<p><i>handle_out</i> The udp socket will be stored here. If none is set, GLOBUS_XIO_UDP_INVALID_HANDLE will be set.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_UDP_GET_NUMERIC_CONTACT</b> , char ** contact_string_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the contact string associated with a handle or data descriptor.</p>

<p>Use with <b>globus_xio_handle_cntl()</b> to get a contact string for the udp listener. Use with <b>globus_xio_data_descriptor_cntl()</b> to get the sender's contact string from a data descriptor passed to <b>globus_xio_register_read()</b>.</p>

<p><b>Parameters</b></p>
<p><i>contact_string_out</i> A pointer to a contact string will be stored here. The user should free() it when done with it. It will be in the format: &lt;ip&gt;:&lt;port&gt;</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_GET_LOCAL_NUMERIC_CONTACT</b></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_UDP_GET_RCVBUF</b> , int * rcvbuf_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the receive buffer size on the attr or handle.</p>

<p><b>Parameters</b></p>
<p><i>rcvbuf_out</i> The receive buffer size will be stored here.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_UDP_GET_SNDBUF</b> , int * sndbuf_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the send buffer size on the attr or handle.</p>

<p><b>Parameters</b></p>
<p><i>sndbuf_out</i> The send buffer size will be stored here.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_UDP_SET_RCVBUF</b> , int rcvbuf)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the socket receive buffer size.</p>

<p>Used to set the size of the receive buffer used on the socket.</p>

<p><b>Parameters</b></p>
<p><i>rcvbuf</i> The receive buffer size in bytes. (default is system specific)</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_UDP_SET_SNDBUF</b> , int sndbuf)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the socket send buffer size.</p>

<p>Used to set the size of the send buffer used on the socket.</p>

<p><b>Parameters</b></p>
<p><i>sndbuf</i> The send buffer size in bytes to use. (default is system specific)</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
