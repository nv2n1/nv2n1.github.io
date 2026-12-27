---
title: "globus_xio_http_handle_set_response_reason_phrase(3)"
name: "globus_xio_http_handle_set_response_reason_phrase"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_http_handle_set_response_reason_phrase/"
description: "globus_xio_http_driver_cntls – Attributes and Cntls"
---

<p>globus_xio_http_driver_cntls – Attributes and Cntls</p>
<p> <br/> - Attributes and Cntls.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_http_handle_cmd_t { GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_HEADER, GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_STATUS_CODE, GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_REASON_PHRASE, GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_HTTP_VERSION, GLOBUS_XIO_HTTP_HANDLE_SET_END_OF_ENTITY, GLOBUS_XIO_HTTP_HANDLE_SET_REQUEST_HEADER } enum globus_xio_http_attr_cmd_t { GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_METHOD, GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_HTTP_VERSION, GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_HEADER, GLOBUS_XIO_HTTP_ATTR_DELAY_WRITE_HEADER, GLOBUS_XIO_HTTP_GET_REQUEST, GLOBUS_XIO_HTTP_GET_RESPONSE }</p><h3>Functions</h3><pre><code>globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_HEADER, const char *header_name, const char *header_value)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_STATUS_CODE, int status)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_REASON_PHRASE, const char *reason)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_HTTP_VERSION, globus_xio_http_version_t version)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_HTTP_HANDLE_SET_END_OF_ENTITY)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_METHOD, const char *method)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_HTTP_VERSION, globus_xio_http_version_t version)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_HEADER, const char *header_name, const char *header_value)</code></pre><h2>Detailed Description</h2>
<p>Attributes and Cntls.</p>
<p>HTTP driver specific attrs and cntls.</p>

<p><b>See also</b></p>
<p><b>globus_xio_attr_cntl()</b></p>
<p><b>globus_xio_handle_cntl()</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_http_attr_cmd_t</b></h3>
<p>HTTP driver specific attribute and data descriptor cntls</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_METHOD </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_HTTP_VERSION </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_HEADER </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_HTTP_ATTR_DELAY_WRITE_HEADER </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_HTTP_GET_REQUEST </i></b></dt> 
<dd>See usage for: <b>globus_xio_data_descriptor_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_HTTP_GET_RESPONSE </i></b></dt> 
<dd>See usage for: <b>globus_xio_data_descriptor_cntl </b></dd>
</dl> <h3>enum <b>globus_xio_http_handle_cmd_t</b></h3>
<p>HTTP driver specific cntls</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_HEADER </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_STATUS_CODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_REASON_PHRASE </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_HTTP_VERSION </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_HTTP_HANDLE_SET_END_OF_ENTITY </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_HEADER</b> , const char * header_name, const char * header_value)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the value of an HTTP request header.</p>

<p><b>Parameters</b></p>
<p><i>header_name</i> Name of the HTTP header to set.
<br/>
<i>header_value</i> Value of the HTTP header</p>
<p>Certain headers will cause the HTTP driver to behave differently than normal. This must be called before</p>

<dl> 
<dt>•</dt> 
<dd>Transfer-Encoding: {identity|chunked} Override the default transfer encoding. If a server knows the exact length of the message body, or does not intend to support persistent connections, it may set this header to be &quot;identity&quot;. <p> <br/> If this is set to &quot;identity&quot; and any of the following are true, then the connection will be closed after the end of the message is sent:</p>  </dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>A Content-Length header is not present</dd> 
<dt> •</dt> 
<dd>The HTTP version is set to &quot;HTTP/1.0&quot;</dd> 
<dt> •</dt> 
<dd>The Connection header is set to &quot;close&quot; Attempts to set this to &quot;chunked&quot; with an &quot;HTTP/1.0&quot; client will fail with a GLOBUS_XIO_ERROR_HTTP_INVALID_HEADER error.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Content-Length: 1*Digit</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Provide a content length for the response message. If the &quot;chunked&quot; transfer encoding is being used, then this header will be silently ignored by the HTTP driver.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Connection: close</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>If present in the server response, the connection will be closed after the end of the data response is written. Otherwise, when persistent connections are enabled, the connection <i>may</i> be left open by the driver. Persistent connections are not yet implemented.</dd>
</dl> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_HTTP_VERSION</b> , <b>globus_xio_http_version_t</b> version)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the HTTP version to use for a client request.</p>

<p><b>Parameters</b></p>
<p><i>version</i> The HTTP version to use for the client request.</p>
<p>If the client is using HTTP/1.0 in a request which will send a request message body (such as a POST or PUT), then the client MUST set the &quot;Content-Length&quot; HTTP header to be the length of the message. If this attribute is not present, then the default of GLOBUS_XIO_HTTP_VERSION_1_1 will be used.</p>

<p>This attribute is ignored when opening the server side of an HTTP connection.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_HTTP_ATTR_SET_REQUEST_METHOD</b> , const char * method)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the HTTP method to use for a client request.</p>

<p><b>Parameters</b></p>
<p><i>method</i> The request method string (&quot;GET&quot;, &quot;PUT&quot;, &quot;POST&quot;, etc) that will be used in the HTTP request.</p>
<p>If this is not set on the target before it is opened, it will default to GET.</p>

<p>This attribute is ignored when opening the server side of an HTTP connection.</p>

<p>Setting this attribute may fail with</p>
<ul> <li>GLOBUS_XIO_ERROR_MEMORY</li> <li>GLOBUS_XIO_ERROR_PARAMETER</li>
</ul> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_HTTP_HANDLE_SET_END_OF_ENTITY</b> )</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Indicate end-of-entity for an HTTP body.</p>

<p>HTTP clients and servers must call this command to indicate to the driver that the entity-body which is being sent is completed. Subsequent attempts to write data on the handle will fail.</p>

<p>This handle command MUST be called on the client side of an HTTP connection when the HTTP method is OPTIONS, POST, or PUT, or when the open attributes indicate that an entity will be sent. This handle command MUST be called on the server side of an HTTP request connection when the HTTP method was OPTIONS, GET, POST, or TRACE.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_HEADER</b> , const char * header_name, const char * header_value)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the value of a response HTTP header.</p>

<p><b>Parameters</b></p>
<p><i>header_name</i> Name of the HTTP header to set.
<br/>
<i>header_value</i> Value of the HTTP header</p>
<p>Certain headers will cause changes in how the HTTP protocol will be handled. These include:</p>
<dl> 
<dt>•</dt> 
<dd>Transfer-Encoding: {identity|chunked} Override the default transfer encoding. If a server knows the exact length of the message body, or does not intend to support persistent connections, it may set this header to be &quot;identity&quot;. <p> <br/> If this is set to &quot;identity&quot; and any of the following are true, then the connection will be closed after the end of the response is sent:</p>  </dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>A Content-Length header is not present</dd> 
<dt> •</dt> 
<dd>The HTTP version is set to &quot;HTTP/1.0&quot;</dd> 
<dt> •</dt> 
<dd>The Connection header is set to &quot;close&quot; Attempts to set this to &quot;chunked&quot; with an &quot;HTTP/1.0&quot; client will fail with a GLOBUS_XIO_ERROR_HTTP_INVALID_HEADER error.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Content-Length: 1*Digit</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Provide a content length for the response message. If the &quot;chunked&quot; transfer encoding is being used, then this header will be silently ignored by the HTTP driver.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Connection: close</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>The HTTP connection will be closed after the end of the data response is written.</dd>
</dl>
<p><b>Returns</b></p>
<p>This handle control function can fail with</p><ul> <li>GLOBUS_XIO_ERROR_MEMORY</li> <li>GLOBUS_XIO_ERROR_PARAMETER</li> <li>GLOBUS_XIO_ERROR_HTTP_INVALID_HEADER</li>
</ul> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_HTTP_VERSION</b> , <b>globus_xio_http_version_t</b> version)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the response HTTP version.</p>

<p><b>Parameters</b></p>
<p><i>version</i> The HTTP version to be used in the server response line.</p>
<p>If this cntl is not called by a server, then the default of GLOBUS_XIO_HTTP_VERSION_1_1 will be used, though no HTTP/1.1 features (chunking, persistent connections, etc) will be assumed if the client request was an HTTP/1.0 request. If this is called on the client-side of an HTTP connection, the handle control will fail with GLOBUS_XIO_ERROR_PARAMETER.</p>

<p><b>Returns</b></p>
<p>This handle control function can fail with</p><ul> <li>GLOBUS_XIO_ERROR_MEMORY</li> <li>GLOBUS_XIO_ERROR_PARAMETER</li>
</ul> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_REASON_PHRASE</b> , const char * reason)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the response reason phrase.</p>

<p><b>Parameters</b></p>
<p><i>reason</i> The value of the HTTP response string, as per RFC 2616.</p>
<p>If this cntl is not called by a server, then a default value based on the handle's response status code will be generated. If this is called on the client-side of an HTTP connection, the handle control will fail with a GLOBUS_XIO_ERROR_PARAMETER error.</p>

<p><b>Returns</b></p>
<p>This handle control function can fail with</p><ul> <li>GLOBUS_XIO_ERROR_MEMORY</li> <li>GLOBUS_XIO_ERROR_PARAMETER</li>
</ul> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_HTTP_HANDLE_SET_RESPONSE_STATUS_CODE</b> , int status)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the response status code.</p>

<p><b>Parameters</b></p>
<p><i>status</i> Value in the range 100-599 which will be used as the HTTP response code, as per RFC 2616.</p>
<p>If this cntl is not called by a server, then the default value of 200 (&quot;Ok&quot;) will be used. If this is called on the client-side of an HTTP connection, the handle control will fail with a GLOBUS_XIO_ERROR_PARAMETER error.</p>

<p><b>Returns</b></p>
<p>This handle control function can fail with</p><dl> 
<dt>•</dt> 
<dd>GLOBUS_XIO_ERROR_PARAMETER</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
