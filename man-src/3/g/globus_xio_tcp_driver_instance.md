---

title: "globus_xio_tcp_driver_instance(3)"
name: "globus_xio_tcp_driver_instance"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_tcp_driver_instance/"
description: "globus_xio_tcp_driver_instance – Opening/Closing"
---

<p>globus_xio_tcp_driver_instance – Opening/Closing</p>
<p> <br/> - Opening/Closing.</p>
  <h2>Detailed Description</h2>
<p>Opening/Closing.</p>
<p>An XIO handle with the tcp driver can be created with either <b>globus_xio_handle_create()</b> or <b>globus_xio_server_register_accept()</b>.</p>

<p>If the handle is created with <b>globus_xio_server_register_accept()</b>, the <b>globus_xio_register_open()</b> call does nothing more than initialize the internal handle with the accepted socket.</p>

<p>If the handle is created with <b>globus_xio_handle_create()</b>, and there is no handle set on the attr passed to the <b>globus_xio_register_open()</b> call, it performs the equivalent of an asynchronous connect() call. In this case, the contact string must contain a host name and service/port. Both the hostname and port number can be numeric or symbolic (eg: some.webserver.com:80 or 214.123.12.1:http). If the hostname is symbolic and it resolves to multiple ip addresses, each one will be attempted in succession, until the connect is successful or there are no more addresses.</p>

<p>When the XIO handle is closed, the tcp driver will destroy its internal resources and close the socket (unless this socket was set on an attr). Any write data pending in system buffers will be sent unless the linger option has been set. Any remaining data in recv buffers will be discarded and (on some systems) a connection reset sent to the peer.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
