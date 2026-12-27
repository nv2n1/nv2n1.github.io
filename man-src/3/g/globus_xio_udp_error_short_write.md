---
title: "globus_xio_udp_error_short_write(3)"
name: "globus_xio_udp_error_short_write"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_udp_error_short_write/"
description: "globus_xio_udp_driver_errors – Error Types"
---

<p>globus_xio_udp_driver_errors – Error Types</p>
<p> <br/> - Error Types.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_udp_error_type_t { GLOBUS_XIO_UDP_ERROR_NO_ADDRS, GLOBUS_XIO_UDP_ERROR_SHORT_WRITE }</p><h2>Detailed Description</h2>
<p>Error Types.</p>
<p>The UDP driver is very close to the system code, so most errors reported by it are converted from the system errno. A few of the exceptions are GLOBUS_XIO_ERROR_COMMAND, GLOBUS_XIO_ERROR_CONTACT_STRING, GLOBUS_XIO_ERROR_CANCELED, <b>GLOBUS_XIO_UDP_ERROR_NO_ADDRS</b>, and <b>GLOBUS_XIO_UDP_ERROR_SHORT_WRITE</b></p>

<p><b>See also</b></p>
<p>globus_xio_driver_error_match()</p>
<p>globus_error_errno_match()</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_udp_error_type_t</b></h3>
<p>UDP driver specific error types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_UDP_ERROR_NO_ADDRS </i></b></dt> 
<dd>Indicates that no IPv4/6 compatible sockets could be resolved for the specified hostname</dd> 
<dt><b><i>GLOBUS_XIO_UDP_ERROR_SHORT_WRITE </i></b></dt> 
<dd>Indicates that a write of the full buffer failed. Possibly need to increase the send buffer size.</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
