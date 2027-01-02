---
title: "odbx_finish(3)"
name: "odbx_finish"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_finish/"
description: "odbx_finish – Frees connection resources"
---

<p>odbx_finish – Frees connection resources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_finish
(odbx_t* handle);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_finish</b>() is responsible for freeing all resources allocated by <b>odbx_init</b>() and finally may shut down the connection to the database server. It must not be invoked before calling <b>odbx_unbind</b>() to avoid memory leaks and open connection descriptors on the client and server side which may block necessary resources later on.</p>
<p>The handle parameter has to be the connection object created and returned by <b>odbx_init</b>(). It becomes invalid after it was supplied to <b>odbx_finish</b>() for the first time and the function will return an error for all further invocations.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_finish</b>() returns ODBX_ERR_SUCCESS, or an error code whose value is less than zero if handle is invalid or one of the operations couldn't be completed successfully by the backend module. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>handle is NULL or the supplied connection object is invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_error</b>(), <b>odbx_error_type</b>(), <b>odbx_init</b>(), <b>odbx_unbind</b>()</p>
