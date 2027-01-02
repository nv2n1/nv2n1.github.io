---
title: "odbx_set_option(3)"
name: "odbx_set_option"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_set_option/"
description: "odbx_set_option – Change behaviour of the database backend"
---

<p>odbx_set_option – Change behaviour of the database backend</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_set_option
(odbx_t* handle, unsigned int option, void* value);</code></pre><h2>DESCRIPTION</h2>
<p>Changes the value of the specified option in the backend module or the native database library associated to handle by <b>odbx_init</b>(). Before trying to set an option, it should be tested with <b>odbx_get_option</b>() first to ensure that it is supported by the backend. Almost all options need to be set before connecting to the database server using <b>odbx_bind</b>() to take any effect.</p>
<p>The first parameter handle is the connection object created and returned by <b>odbx_init</b>() which becomes invalid as soon as it was supplied to <b>odbx_finish</b>().</p>
<p>There are several option values defined as named constants in the odbx.h header file. The available options whose values can be changed are:</p>
<dl> 
<dt>ODBX_OPT_TLS</dt> 
<dd>Use encryption to transmit all data securely over the network via SSL or TLS. This option can be set to ODBX_TLS_NEVER (the default value) to prevent encrpytion, ODBX_TLS_ALWAYS to enforce encryption and to fail if it can't be used between the client library and the server or ODBX_TLS_TRY to use encryption if possible with the option to fall back to a connection which isn't encrypted.</dd> 
<dt>ODBX_OPT_MULTI_STATEMENTS</dt> 
<dd>Enables the database server to accept multiple statements in one query string sent via <b>odbx_query</b>() if the value of value is set to ODBX_ENABLE. Although, it might be possible to disable it by setting it to ODBX_DISABLE.</dd> 
<dt>ODBX_OPT_PAGED_RESULTS</dt> 
<dd>All database servers and client libraries are able to transfer the records row by row. Some of them can also transfer multiple rows or even all at once to minimize server load, network traffic and latency. The downside of this is an increased memory consumption. If paged results are supported by the backend, passing positive values will fetch the specified number of records at once from the database server. The value of zero (&quot;0&quot;) is special in this case because it asks the backend module to retrieve all records at once</dd> 
<dt>ODBX_OPT_COMPRESS</dt> 
<dd>Enable compressed network traffic between database client and server. This can maximize the throughput if the network is the bottleneck. Pass an integer variable with ODBX_ENABLE to enable compression or with ODBX_DISABLE to disable it for this connection</dd> 
<dt>ODBX_OPT_MODE</dt> 
<dd>Some database servers support different modes of operation, e.g. modes for compliance to other SQL implementations or completely different query languages. This option is available since OpenDBX 1.1.4. value must point to a zero terminated string and for a detailed description of the MySQL modes look at their website ⟨http://dev.mysql.com/doc/refman/5.0/en/server-sql-mode.html⟩</dd>
</dl>
<p>If not stated otherwise, the type of the variable passed to the third parameter value must be an integer pointer. Its values should be in the range specified by the option being changed.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_set_option</b>() returns ODBX_ERR_SUCCESS, or an error code whose value is less than zero if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>One of the supplied parameters is invalid or is NULL and this isn't allowed in the used backend module or in the native database client library</dd> 
<dt>-ODBX_ERR_OPTION</dt> 
<dd>The value passed to the option parameter isn't one of the values listed in this manual. The content of value remains unchanged if this error occurs</dd> 
<dt>-ODBX_ERR_OPTRO</dt> 
<dd>The option isn't intended for being changed and could only be read via <b>odbx_get_option</b>()</dd> 
<dt>-ODBX_ERR_OPTWR</dt> 
<dd>Setting the option failed for various reasons. It's most likely that the value passed via value didn't match the range of values expected by the backend or the native database library</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_bind</b>(), <b>odbx_error</b>(), <b>odbx_get_option</b>()</p>
