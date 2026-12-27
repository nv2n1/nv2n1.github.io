---
title: "globus_gass_transfer_error_already_registered(3)"
name: "globus_gass_transfer_error_already_registered"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gass_transfer_error_already_registered/"
description: "globus_gass_transfer – GASS Transfer API"
---

<p>globus_gass_transfer – GASS Transfer API</p>
<p> <br/> - GASS Transfer API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Activation Activation. Client-Initiated Operations GASS Transfer Client Operations. Implementing Servers GASS Server Implementation. Sending and Receiving Data Sending and Receiving Data. Referrals GASS Referrals. Request Handles Request Handles. Request Attributes Request Attributes. Listener attributes Listener attributes. Implementing Request Attributes Implementing Request Attributes. Protocol Modules Protocol Implementation API.</p><h3>Macros</h3><pre><code>#define GLOBUS_GASS_TRANSFER_LENGTH_UNKNOWN
#define GLOBUS_GASS_TRANSFER_TIMESTAMP_UNKNOWN</code></pre><h3>Enumerations</h3><p>enum { GLOBUS_GASS_TRANSFER_ERROR_BAD_PORT = 2, GLOBUS_GASS_TRANSFER_ERROR_INTERNAL_ERROR, GLOBUS_GASS_TRANSFER_ERROR_BAD_URL, GLOBUS_GASS_TRANSFER_ERROR_NOT_SUPPORTED, GLOBUS_GASS_TRANSFER_ERROR_NOT_IMPLEMENTED, GLOBUS_GASS_TRANSFER_ERROR_MALLOC_FAILED, GLOBUS_GASS_TRANSFER_ERROR_NOT_INITIALIZED, GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER, GLOBUS_GASS_TRANSFER_ERROR_NOT_REGISTERED, GLOBUS_GASS_TRANSFER_ERROR_NOT_FOUND, GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE, GLOBUS_GASS_TRANSFER_ERROR_TOO_LARGE, GLOBUS_GASS_TRANSFER_ERROR_REQUEST_FAILED, GLOBUS_GASS_TRANSFER_ERROR_DONE, GLOBUS_GASS_TRANSFER_ERROR_ALREADY_REGISTERED, GLOBUS_GASS_TRANSFER_ERROR_OPEN_FAILED, GLOBUS_GASS_TRANSFER_ERROR_TRANSFER_FAILED } enum</p><h2>Detailed Description</h2>
<p>GASS Transfer API.</p>
<p>The GASS Transfer API is the core part of the GASS (Global Access to Secondary Storage) component of the Grid Community Toolkit. The purpose of GASS is to provide a simple way to enable grid applications to securely stage and access data to and from remote file servers using a simple protocol-independent API.</p>

<p>The GASS Transfer API provides a way to implement both <b>client</b> and <b>server</b> components. These share common data block and request management functionality. Client-specific functions are provided to implement file &quot;get&quot;, &quot;put&quot;, and &quot;append&quot; operations. Server-specific functions are provided to implement servers which service such requests. Client and server functionality can be included in a single application, so one could implement proxies or cross-protocol bridges.</p>

<p>The GASS Transfer API is easily extensible to support different remote data access protocols. The standard Globus distribution includes client-side support for the http, and https protocols, as well as server-side support for the http and https protocols. An application which requires additional protocol support may add this through the <b>protocol module interface</b>.</p>

<p>The GASS Transfer API is defined in the header file &quot;globus_gass_transfer.h&quot;</p>

<p>The <b>GLOBUS_GASS_TRANSFER_MODULE</b> must be activated before calling any functions in this API.</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_GASS_TRANSFER_LENGTH_UNKNOWN</h3>
<p>Value for files we don't know the length of.</p> <h3>#define GLOBUS_GASS_TRANSFER_TIMESTAMP_UNKNOWN</h3>
<p>Value for timestamps we don't know the value of.</p> <h2>Enumeration Type Documentation</h2> <h3>anonymous enum</h3>
<p>GASS error codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_BAD_PORT </i></b></dt> 
<dd>Invalid port in URL</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_INTERNAL_ERROR </i></b></dt> 
<dd>Something bad occurred while processing the request</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_BAD_URL </i></b></dt> 
<dd>Unparsable URL</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_NOT_SUPPORTED </i></b></dt> 
<dd>Invalid file open mode in the GASS File library</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_NOT_IMPLEMENTED </i></b></dt> 
<dd>Operation not supported by GASS for this type of URL</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_MALLOC_FAILED </i></b></dt> 
<dd>Out of memory</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_NOT_INITIALIZED </i></b></dt> 
<dd>Uninitialized or invalid handle</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER </i></b></dt> 
<dd>NULL pointer passed as parameter</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_NOT_REGISTERED </i></b></dt> 
<dd>GASS Server not yet registered</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_NOT_FOUND </i></b></dt> 
<dd>URL not in cache</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_INVALID_USE </i></b></dt> 
<dd>Invalid use of a GASS handle</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_TOO_LARGE </i></b></dt> 
<dd>Bytes array exceeds GASS request size</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_REQUEST_FAILED </i></b></dt> 
<dd>GASS Transfer request did not complete successfully</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_DONE </i></b></dt> 
<dd>GASS handle already closed before this operation began</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_ALREADY_REGISTERED </i></b></dt> 
<dd>GASS handle already registered for processing</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_OPEN_FAILED </i></b></dt> 
<dd>Could not open local file</dd> 
<dt><b><i>GLOBUS_GASS_TRANSFER_ERROR_TRANSFER_FAILED </i></b></dt> 
<dd>A protocol error or client-initiated failure has occurred</dd>
</dl> <h3>anonymous enum</h3>
<p>Default buffer length for the globus_gass_transfer_assist library.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gass_transfer from the source code.</p>
