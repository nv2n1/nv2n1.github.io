---

title: "globus_xio_http_driver_instance(3)"
name: "globus_xio_http_driver_instance"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_http_driver_instance/"
description: "globus_xio_http_driver_instance – Opening/Closing"
---

<p>globus_xio_http_driver_instance – Opening/Closing</p>
<p> <br/> - Opening/Closing.</p>
  <h2>Detailed Description</h2>
<p>Opening/Closing.</p>
<p>An XIO handle with the http driver can be created with either <b>globus_xio_handle_create()</b> or <b>globus_xio_server_register_accept()</b>.</p>

<p>If the handle is created with <b>globus_xio_server_register_accept()</b>, then an HTTP service handle will be created when <b>globus_xio_register_open()</b> is called. The XIO application must call one of the functions in the <b>globus_xio_read()</b> family to receive the HTTP request metadata. This metadata will be returned in the data descriptor associated with that first read: the application should use the GLOBUS_XIO_HTTP_GET_REQUEST descriptor cntl to extract this metadata.</p>

<p>If the handle is created with <b>globus_xio_handle_create()</b>, then an HTTP client handle will be created when <b>globus_xio_register_open()</b> is called. HTTP request headers, version and method may be chosen by setting attributes.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
