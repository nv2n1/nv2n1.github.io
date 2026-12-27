---

title: "globus_xio_ordering_driver_instance(3)"
name: "globus_xio_ordering_driver_instance"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_ordering_driver_instance/"
description: "globus_xio_ordering_driver_instance – Opening/Closing"
---

<p>globus_xio_ordering_driver_instance – Opening/Closing</p>
<p> <br/> - Opening/Closing.</p>
  <h2>Detailed Description</h2>
<p>Opening/Closing.</p>
<p>Ordering driver is a transform driver and thus has to be used on top of a transport driver. An XIO handle with the ordering driver can be created with either <b>globus_xio_handle_create()</b> or <b>globus_xio_server_register_accept()</b>.</p>

<p>When the XIO handle is closed, the ordering driver will destroy its internal resources.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
