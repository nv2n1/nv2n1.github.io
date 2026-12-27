---

title: "globus_xio_mode_e_driver_io(3)"
name: "globus_xio_mode_e_driver_io"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_mode_e_driver_io/"
description: "globus_xio_mode_e_driver_io – Reading/Writing"
---

<p>globus_xio_mode_e_driver_io – Reading/Writing</p>
<p> <br/> - Reading/Writing.</p>
  <h2>Detailed Description</h2>
<p>Reading/Writing.</p>
<p>Mode E is unidirectional. Clients can only write and the server can only read. The <b>globus_xio_register_read()</b> enforce that the waitforbytes parameter should be one. When multiple transport streams are used between the client and the server, data might not be delivered in order. <b>globus_xio_data_descriptor_cntl()</b> can be used to get the offset of the data.</p>

<p><b>globus_xio_register_write()</b> does not enforce any restriction on the waitforbytes parameter.</p>

<p>In any case, when an error or EOF occurs before the waitforbytes request has been met, the outgoing nbytes is set to the amount of data actually read/written before the error or EOF occurred.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
