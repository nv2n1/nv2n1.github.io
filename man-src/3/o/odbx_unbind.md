---
title: "odbx_unbind(3)"
name: "odbx_unbind"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_unbind/"
description: "odbx_unbind – Disconnects from the database"
---

<p>odbx_unbind – Disconnects from the database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_unbind
(odbx_t* handle);</code></pre><h2>DESCRIPTION</h2>
<p>Releases the binding of the connection to the database and user associated by <b>odbx_bind</b>() to the supplied connection object. This is useful for switching to a different database or binding to the database with different credentials. It is also possible to set new connection related options before rebinding to the database server. If an open transaction exists while this function is executed in the firebird backend, it will be committed to the database and closed. The behavior of the other backends for open transactions may vary.</p>
<p>It's necessary to process all result sets returned by the database server before using this function. Otherwise, it might return an error depending on the native database client library and the backend module. This function must be invoked before calling <b>odbx_finish</b>() to avoid memory leaks and connections left open which may block necessary resources later on.</p>
<p>The handle parameter has to be the connection object created and returned by <b>odbx_init</b>(). It becomes invalid after it was supplied to <b>odbx_finish</b>() and <b>odbx_unbind</b>() will return an error in this case.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_unbind</b>() returns ODBX_ERR_SUCCESS, or an error code whose value is less than zero if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>handle is NULL or the supplied connection object is invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_bind</b>(), <b>odbx_error</b>(), <b>odbx_finish</b>()</p>
