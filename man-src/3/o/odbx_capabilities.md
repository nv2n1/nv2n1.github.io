---
title: "odbx_capabilities(3)"
name: "odbx_capabilities"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_capabilities/"
description: "odbx_capabilities – Query implemented capabilities"
---

<p>odbx_capabilities – Query implemented capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_capabilities
(odbx_t* handle, unsigned int cap);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_capabilities</b>() ask the backend associated to the connection object returned by <b>odbx_init</b>() if a certain capability set is implemented by this backend. All backends have to implement the basic capability set and may implement further predefined functional sets if they are supported by the native database client library. This function can be called at any stage after <b>odbx_init</b>() returned successfully.</p>
<p>The first parameter handle has to be the connection object created and returned by <b>odbx_init</b>(). It becomes invalid as soon as it was supplied to <b>odbx_finish</b>() and <b>odbx_capabilities</b>() will return an error in this case.</p>
<p>cap is the number of the capability set as defined by macro constants in odbx.h. Valid constant names which can be supplied as second parameter to <b>odbx_capabilities</b>() are listed below:</p>
<dl> 
<dt>-ODBX_CAP_BASIC</dt> 
<dd>The core function set which have to be implemented by all backends. It consists of all functions necessary to connect to, send textual queries to and process simple results returned from the database server as well as error handling functions.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>odbx_capabilities</b>() returns ODBX_ENABLE if the requested capability is supported, ODBX_DISABLE if the capability is not supported or an error code whose value is less than zero if one of the supplied parameters is invalid. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>handle is NULL or the supplied connection object is invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_error</b>(), <b>odbx_error_type</b>(), <b>odbx_init</b>()</p>
