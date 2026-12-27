---

title: "globus_xio_file_driver_envs(3)"
name: "globus_xio_file_driver_envs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_file_driver_envs/"
description: "globus_xio_file_driver_envs – Environment Variables"
---

<p>globus_xio_file_driver_envs – Environment Variables</p>
<p> <br/> - Environment Variables.</p>
  <h2>Detailed Description</h2>
<p>Environment Variables.</p>
<p>The file driver uses the following environment variables</p>
<ul> <li>GLOBUS_XIO_FILE_DEBUG Available if using a debug build. See globus_debug.h for format. The File driver defines the levels TRACE for all function call tracing and INFO for write buffer sizes</li> <li>GLOBUS_XIO_SYSTEM_DEBUG Available if using a debug build. See globus_debug.h for format. The File driver uses globus_xio_system (along with the TCP and UDP drivers) which defines the following levels: TRACE for all function call tracing, DATA for data read and written counts, INFO for some special events, and RAW which dumps the raw buffers actually read or written. This can contain binary data, so be careful when you enable it.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
