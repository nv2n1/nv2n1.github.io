---

title: "globus_xio_mode_e_driver_instance(3)"
name: "globus_xio_mode_e_driver_instance"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_mode_e_driver_instance/"
description: "globus_xio_mode_e_driver_instance – Opening/Closing"
---

<p>globus_xio_mode_e_driver_instance – Opening/Closing</p>
<p> <br/> - Opening/Closing.</p>
  <h2>Detailed Description</h2>
<p>Opening/Closing.</p>
<p>An XIO handle with the mode_e driver can be created with either <b>globus_xio_handle_create()</b> or <b>globus_xio_server_register_accept()</b>.</p>

<p>If the handle is created with <b>globus_xio_handle_create()</b>, the contact string passed to ref <b>globus_xio_register_open()</b> call must contain a host name and service/port. The number of streams required can be specified on the attr using <b>GLOBUS_XIO_MODE_E_SET_NUM_STREAMS</b> (default is one stream). The stack of drivers to be used on the streams can be specified on the attr using <b>GLOBUS_XIO_MODE_E_SET_STACK</b> (default is a stack containing TCP driver).</p>

<p>When the XIO handle is closed, the mode_e driver will destroy its internal resources and close the stream(s).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
