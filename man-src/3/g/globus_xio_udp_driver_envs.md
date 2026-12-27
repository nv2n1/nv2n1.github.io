---

title: "globus_xio_udp_driver_envs(3)"
name: "globus_xio_udp_driver_envs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_udp_driver_envs/"
description: "globus_xio_udp_driver_envs – Env Variables"
---

<p>globus_xio_udp_driver_envs – Env Variables</p>
<p> <br/> - Env Variables.</p>
  <h2>Detailed Description</h2>
<p>Env Variables.</p>
<p>The udp driver uses the following environment variables</p>
<ul> <li>GLOBUS_HOSTNAME Used when setting the hostname in the contact string</li> <li>GLOBUS_UDP_PORT_RANGE Used to restrict the port the udp socket binds to</li> <li>GLOBUS_XIO_SYSTEM_DEBUG Available if using a debug build. See globus_debug.h for format. The UDP driver uses globus_xio_system (along with the File and TCP drivers) which defines the following levels: TRACE for all function call tracing, DATA for data read and written counts, INFO for some special events, and RAW which dumps the raw buffers actually read or written. This can contain binary data, so be careful when you enable it.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
