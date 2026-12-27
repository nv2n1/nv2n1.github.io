---
title: "memcached_return_t(3)"
name: "memcached_return_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_return_t/"
description: "memcached_return_t – Return type values"
---

<p>memcached_return_t – Return type values</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>bool memcached_success(memcached_return_t rc)</b></dt> 

</dl><dl> 
<dt><b>bool memcached_continue(memcached_return_t rc)</b></dt> 

</dl><dl> 
<dt><b>bool memcached_failed(memcached_return_t rc)</b></dt> 

</dl><dl> 
<dt><b>bool memcached_fatal(memcached_return_t rc)</b></dt> 

</dl><dl> 
<dt><b>typedef enum memcached_return_t memcached_return_t</b></dt> 

</dl><dl> 
<dt><b>enum memcached_return_t</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_AUTH_CONTINUE</b></dt> 
<dd>Authentication has been paused.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_AUTH_FAILURE</b></dt> 
<dd>The credentials provided are not valid for this server.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_AUTH_PROBLEM</b></dt> 
<dd>An unknown issue has occurred during authentication.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BAD_KEY_PROVIDED</b></dt> 
<dd>The key provided is not a valid key.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BUFFERED</b></dt> 
<dd>The request has been buffered.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CLIENT_ERROR</b></dt> 
<dd>An unknown client error has occurred internally.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CONNECTION_BIND_FAILURE</b></dt> 
<dd>Deprecated since version &lt;0.30.  <p>We were not able to bind() to the socket.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CONNECTION_FAILURE</b></dt> 
<dd>A unknown error has occurred while trying to connect to a server.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CONNECTION_SOCKET_CREATE_FAILURE</b></dt> 
<dd>Deprecated since version &lt;0.30.  <p>An error has occurred while trying to connect to a server. It is likely that either the number of file descriptors need to be increased or you are out of memory.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_DATA_DOES_NOT_EXIST</b></dt> 
<dd>The data requested with the key given was not found.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_DATA_EXISTS</b></dt> 
<dd>The data requested with the key given was not found.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_DELETED</b></dt> 
<dd>The object requested by the key has been deleted.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_DEPRECATED</b></dt> 
<dd>The method that was requested has been deprecated.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_E2BIG</b></dt> 
<dd>Item is too large for the server to store.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_END</b></dt> 
<dd>The server has completed returning all of the objects requested.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_ERRNO</b></dt> 
<dd>An error has occurred in the driver which has set errno.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_FAIL_UNIX_SOCKET</b></dt> 
<dd>A connection was not established with the server via a unix domain socket.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_FAILURE</b></dt> 
<dd>Deprecated since version &lt;0.30.  <p>A unknown failure has occurred in the server.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_FETCH_NOTFINISHED</b></dt> 
<dd>A request has been made, but the server has not finished the fetch of the last request.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_HOST_LOOKUP_FAILURE</b></dt> 
<dd>A DNS failure has occurred.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_INVALID_ARGUMENTS</b></dt> 
<dd>The arguments supplied to the given function were not valid.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_INVALID_HOST_PROTOCOL</b></dt> 
<dd>The server you are connecting too has an invalid protocol. Most likely you are connecting to an older server that does not speak the binary protocol.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_ITEM</b></dt> 
<dd>An item has been fetched (this is an internal error only).</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_KEY_TOO_BIG</b></dt> 
<dd>The key that has been provided is too large for the given server.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_MAXIMUM_RETURN</b></dt> 
<dd>This in an internal only state.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_MEMORY_ALLOCATION_FAILURE</b></dt> 
<dd>An error has occurred while trying to allocate memory.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_NO_KEY_PROVIDED</b></dt> 
<dd>Deprecated since version &lt;0.30: Use <b>MEMCACHED_BAD_KEY_PROVIDED</b> instead.  <p>No key was provided.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_NO_SERVERS</b></dt> 
<dd>No servers have been added to the memcached_st object.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_NOTFOUND</b></dt> 
<dd>The object requested was not found.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_NOTSTORED</b></dt> 
<dd>The request to store an object failed.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_NOT_SUPPORTED</b></dt> 
<dd>The given method is not supported in the server.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_PARSE_ERROR</b></dt> 
<dd>An error has occurred while trying to parse the configuration string. You should use memparse to determine what the error was.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_PARSE_USER_ERROR</b></dt> 
<dd>An error has occurred in parsing the configuration string.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_PARTIAL_READ</b></dt> 
<dd>The read was only partially successful.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_PROTOCOL_ERROR</b></dt> 
<dd>An unknown error has occurred in the protocol.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_READ_FAILURE</b></dt> 
<dd>A read failure has occurred.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_SERVER_ERROR</b></dt> 
<dd>An unknown error has occurred in the server.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_SERVER_MARKED_DEAD</b></dt> 
<dd>The requested server has been marked dead.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_SOME_ERRORS</b></dt> 
<dd>A multi request has been made, and some undetermined number of errors have occurred.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_STAT</b></dt> 
<dd>A &quot;stat&quot; command has been returned in the protocol.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_STORED</b></dt> 
<dd>The requested object has been successfully stored on the server.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_SUCCESS</b></dt> 
<dd>The request was successfully executed.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_TIMEOUT</b></dt> 
<dd>Operation has timed out.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_UNKNOWN_READ_FAILURE</b></dt> 
<dd>An unknown read failure only occurs when either there is a bug in the server, or in rare cases where an ethernet nic is reporting dubious information.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_UNKNOWN_STAT_KEY</b></dt> 
<dd>The server you are communicating with has a stat key which has not be defined in the protocol.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_VALUE</b></dt> 
<dd>A value has been returned from the server (this is an internal condition only).</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_WRITE_FAILURE</b></dt> 
<dd>An error has occurred while trying to write to a server.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3)</b></p>
