---
title: "odbx_query(3)"
name: "odbx_query"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_query/"
description: "odbx_query – Send a statement to the database server"
---

<p>odbx_query – Send a statement to the database server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_query
(odbx_t* handle, const char* stmt, unsigned long length);</code></pre><h2>DESCRIPTION</h2>
<p>Sends the given statement to the database server associated to handle by <b>odbx_init</b>() for execution. The statement can contain non-displayable characters as arguments in conditions but they have to be escaped via <b>odbx_escape</b>() before adding them to the statement. Even more, every argument whose source is not controlled by the programmer must be escaped first to avoid SQL injection attacks to avoid serious harm!</p>
<p>After invoking <b>odbx_query</b>(), one or more result sets will be sent back by the server and are available via <b>odbx_result</b>(). Before these sets aren't processed by calling <b>odbx_row_fetch</b>(), no other queries can be sent to the database server. Otherwise, <b>odbx_query</b>() will return a backend error from the native database library.</p>
<p>The first parameter handle is the connection object created and returned by <b>odbx_init</b>() which becomes invalid as soon as it was supplied to <b>odbx_finish</b>().</p>
<p>The statement stored in the stmt parameter must be a valid statement understood by the receiving database server and it should be terminated by a \0 character. Some backends support multiple statements per query, which can be tested by calling <b>odbx_get_option</b>().</p>
<p>The length parameter must contain the length of the statement in bytes without the terminating \0 character. If variable sized character sets like UTF-8 are used, the same rule applies. This function doesn't support the wide character type (wchar_t) which uses two or four bytes per character. If you feed 0 (zero) as length parameter to the function, it will calculate the size of the statement on its own.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_query</b>() returns ODBX_ERR_SUCCESS, or an error code whose value is less than zero if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_BACKEND</dt> 
<dd>The native database library returned an error because it wasn't able to handle the statement correctly</dd> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>Either handle or stmt are NULL or handle is invalid</dd> 
<dt>-ODBX_ERR_NOMEM</dt> 
<dd>Allocating the required memory for the statement failed</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_error</b>(), <b>odbx_error_type</b>(), <b>odbx_escape</b>(), <b>odbx_result</b>()</p>
