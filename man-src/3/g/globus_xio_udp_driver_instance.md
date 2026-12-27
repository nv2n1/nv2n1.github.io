---

title: "globus_xio_udp_driver_instance(3)"
name: "globus_xio_udp_driver_instance"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_udp_driver_instance/"
description: "globus_xio_udp_driver_instance – Opening/Closing"
---

<p>globus_xio_udp_driver_instance – Opening/Closing</p>
<p> <br/> - Opening/Closing.</p>
  <h2>Detailed Description</h2>
<p>Opening/Closing.</p>
<p>An XIO handle with the udp driver can be created with <b>globus_xio_handle_create()</b>.</p>

<p>The handle can be created in two modes: open server or connected client. If the contact string does not have a host and port, the udp socket will accept messages from any sender. If a host and port is specified, the udp socket will be 'connected' immediately to that host:port. This blocks packets from any sender other than the contact string. A handle that starts out as an open server can later be 'connected' with <b>GLOBUS_XIO_UDP_CONNECT</b> (presumably after the first message is received from a sender and his contact info is available).</p>

<p>When the XIO handle is closed, the udp driver will destroy its internal resources and close the socket (unless this socket was set on the attr to <b>globus_xio_register_open()</b>).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
