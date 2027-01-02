---
title: "odbx_get_option(3)"
name: "odbx_get_option"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_get_option/"
description: "odbx_get_option – Query backend for implemented options"
---

<p>odbx_get_option – Query backend for implemented options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_get_option
(odbx_t* handle, unsigned int option, void* value);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_get_option</b>() asks the backend module associated to handle by <b>odbx_init</b>() for implemented options and their current values. This function can be used at every stage as long as handle points to a valid connection object. Its primary use is to find out supported features of the backend module and to enable them with <b>odbx_set_option</b>() before the connection to the database server is established by calling <b>odbx_bind</b>().</p>
<p>The first parameter handle is the connection object created and returned by <b>odbx_init</b>() which becomes invalid as soon as it was supplied to <b>odbx_finish</b>().</p>
<p>There are several option values defined as named constants in the odbx.h header file. A few of them are for informational purpose only while most of the options can also be set to different option values by <b>odbx_set_option</b>() to change the behavior of the backend module. The available options are:</p>
<dl> 
<dt>ODBX_OPT_API_VERSION</dt> 
<dd>The API version implemented by the backend. Currently, it returns only zero and is reserved for the future</dd> 
<dt>ODBX_OPT_THREAD_SAFE</dt> 
<dd>If it is safe to use this backend and especially the native database client library in an application which uses threads where more than one thread opens database connections via the OpenDBX library</dd> 
<dt>ODBX_OPT_TLS</dt> 
<dd>The database client library may support transmitting all data securely by encrypting the network traffic via SSL or TLS</dd> 
<dt>ODBX_OPT_MULTI_STATEMENTS</dt> 
<dd>The database server may be able to support multiple SQL statements in one query string sent via <b>odbx_query</b>()</dd> 
<dt>ODBX_OPT_PAGED_RESULTS</dt> 
<dd>All database servers and client libraries are able to transfer the records row by row. Some of them can also transfer multiple rows or even all at once to minimize server load, network traffic and latency. The downside of this is an increased memory consumption</dd> 
<dt>ODBX_OPT_COMPRESS</dt> 
<dd>Support of compressed network traffic between database client and server. This can lead to higher throughput if the network is the bottleneck</dd> 
<dt>ODBX_OPT_MODE</dt> 
<dd>Some database servers support different modes of operation, e.g. modes for compliance to other SQL implementations or completely different query languages. This option is available since OpenDBX 1.1.4</dd>
</dl>
<p>value must be a pointer to an integer variable where the backend module will store the result for the supplied option. If it's not stated otherwise, the value assigned to the value parameter by <b>odbx_get_option</b>() will be of boolean nature and therefore is ODBX_ENABLE for a supported option or ODBX_DISABLE for an option which isn't supported.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_get_option</b>() returns ODBX_ERR_SUCCESS, or an error code whose value is less than zero if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>One of the supplied parameters is invalid or is NULL and this isn't allowed in the used backend module or in the native database client library</dd> 
<dt>-ODBX_ERR_OPTION</dt> 
<dd>The value passed to the option parameter isn't one of the values listed in this manual. The content of value remains unchanged if this error occurs</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_bind</b>(), <b>odbx_error</b>(), <b>odbx_error_type</b>(), <b>odbx_init</b>(), <b>odbx_set_option</b>()</p>
