---
title: "globus_xio_http_version_1_1(3)"
name: "globus_xio_http_version_1_1"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_http_version_1_1/"
description: "globus_xio_http_driver – Globus XIO HTTP Driver"
---

<p>globus_xio_http_driver – Globus XIO HTTP Driver</p>
<p> <br/> - Globus XIO HTTP Driver.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Opening/Closing Opening/Closing. Reading/Writing Reading/Writing. Server Server. Attributes and Cntls Attributes and Cntls. Error Types Error Types.</p><h3>Data Structures</h3><p>struct globus_xio_http_header_t HTTP Header.</p><h3>Enumerations</h3><p>enum globus_xio_http_version_t { }</p><h2>Detailed Description</h2>
<p>Globus XIO HTTP Driver.</p>
<p>This driver implements the HTTP/1.0 and HTTP/1.1 protocols within the Globus XIO framework. It may be used with the tcp driver for the standard HTTP protocol stack, or may be combined with the gsi driver for a HTTPS implementation.</p>

<p>This implementation supports user-defined HTTP headers, persistent connections, and chunked transfer encoding.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_http_version_t</b></h3>
<p>Valid HTTP versions, used with the <b>GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_HTTP_VERSION</b> attribute and the <b>GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_HTTP_VERSION</b> handle control</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_HTTP_VERSION_1_0 </i></b></dt> 
<dd>HTTP/1.0</dd> 
<dt><b><i>GLOBUS_XIO_HTTP_VERSION_1_1 </i></b></dt> 
<dd>HTTP/1.1</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
