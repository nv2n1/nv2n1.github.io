---
title: "globus_xio_tcp_invalid_handle(3)"
name: "globus_xio_tcp_invalid_handle"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_tcp_invalid_handle/"
description: "globus_xio_tcp_driver_types – Types"
---

<p>globus_xio_tcp_driver_types – Types</p>
<p> <br/> - Types.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_XIO_TCP_INVALID_HANDLE</code></pre><h3>Enumerations</h3><p>enum globus_xio_tcp_send_flags_t { GLOBUS_XIO_TCP_SEND_OOB = MSG_OOB }</p><h2>Detailed Description</h2>
<p>Types.</p>

 <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_XIO_TCP_INVALID_HANDLE</h3>
<p>Invalid handle type</p>

<p><b>See also</b></p>
<p><b>GLOBUS_XIO_TCP_SET_HANDLE</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_tcp_send_flags_t</b></h3>
<p>TCP driver specific types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_TCP_SEND_OOB </i></b></dt> 
<dd>Use this with <b>GLOBUS_XIO_TCP_SET_SEND_FLAGS</b> to send a TCP message out of band (Urgent data flag set)</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
