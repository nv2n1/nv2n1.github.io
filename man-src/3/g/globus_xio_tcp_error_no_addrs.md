---
title: "globus_xio_tcp_error_no_addrs(3)"
name: "globus_xio_tcp_error_no_addrs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_tcp_error_no_addrs/"
description: "globus_xio_tcp_driver_errors – Error Types"
---

<p>globus_xio_tcp_driver_errors – Error Types</p>
<p> <br/> - Error Types.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_tcp_error_type_t { GLOBUS_XIO_TCP_ERROR_NO_ADDRS }</p><h2>Detailed Description</h2>
<p>Error Types.</p>
<p>The TCP driver is very close to the system code, so most errors reported by it are converted from the system errno. A few of the exceptions are GLOBUS_XIO_ERROR_EOF, GLOBUS_XIO_ERROR_COMMAND, GLOBUS_XIO_ERROR_CONTACT_STRING, GLOBUS_XIO_ERROR_CANCELED, and <b>GLOBUS_XIO_TCP_ERROR_NO_ADDRS</b></p>

<p><b>See also</b></p>
<p>globus_xio_driver_error_match()</p>
<p>globus_error_errno_match()</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_tcp_error_type_t</b></h3>
<p>TCP driver specific error types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_TCP_ERROR_NO_ADDRS </i></b></dt> 
<dd>Indicates that no IPv4/6 compatible sockets could be resolved for the specified hostname</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
