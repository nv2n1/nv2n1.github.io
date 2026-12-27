---

title: "globus_xio_mode_e_driver_server(3)"
name: "globus_xio_mode_e_driver_server"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_mode_e_driver_server/"
description: "globus_xio_mode_e_driver_server – Server"
---

<p>globus_xio_mode_e_driver_server – Server</p>
<p> <br/> - Server.</p>
  <h2>Detailed Description</h2>
<p>Server.</p>
<p><b>globus_xio_server_create()</b> causes a mode_e listener to be created and listened upon. <b>globus_xio_server_register_accept()</b> performs an asynchronous accept(). <b>globus_xio_server_register_close()</b> cleans up the internal resources associated with the mode_e server.</p>

<p>All accepted handles inherit all mode_e specific attributes set in the attr to <b>globus_xio_server_create()</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
