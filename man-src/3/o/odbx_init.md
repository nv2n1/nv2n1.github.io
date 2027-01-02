---
title: "odbx_init(3)"
name: "odbx_init"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_init/"
description: "odbx_init – Allocate per connection data structures"
---

<p>odbx_init – Allocate per connection data structures</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_init
(odbx_t** handle, const char* backend, const char* host, const char* port);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_init</b>() allocates and initializes an opaque object required for all further operations within the OpenDBX library which is used to identify the connection and to maintain per connection information. Depending on the backend it can open a connection to the database server but often this is done not until performing authentication through <b>odbx_bind</b>().</p>
<p>The pointer of the newly allocated connection object is stored in handle if <b>odbx_init</b>() completes successfully. Otherwise, the value of the handle variable will be undefined and must not be used as input for other functions of the library. The returned connection object must be freed by <b>odbx_finish</b>() to avoid memory leaks if it will be no longer used by the application.</p>
<p>The OpenDBX library provides access to several different database implementations through a single interface and therefore has to know which one of the available backend modules it should use for the operations. The backend parameter will be used to perform the lookup of the requested module. It has to be a zero-terminated ASCII string with all characters in in lower case. Currently, these backend modules are available:</p>
<dl> 
<dt>•</dt> 
<dd>firebird (Firebird/Interbase)</dd> 
<dt>•</dt> 
<dd>mssql (MS SQL Server via FreeTDS)</dd> 
<dt>•</dt> 
<dd>mysql (MySQL)</dd> 
<dt>•</dt> 
<dd>oracle (Oracle 8i/9i/10g)</dd> 
<dt>•</dt> 
<dd>pgsql (PostgreSQL)</dd> 
<dt>•</dt> 
<dd>sqlite (SQLite v2)</dd> 
<dt>•</dt> 
<dd>sqlite3 (SQLite v3)</dd> 
<dt>•</dt> 
<dd>sybase (Sybase ASE)</dd>
</dl>
<p>Connecting to a database server requires at least an identifier to know where the database is located. There are several kinds of identifiers like host names, IP addresses, named pipes, etc. which could be used. One of them can be provided via the host parameter and it is up to the native database library what it will accept. Most native libraries accept at least host names and IP addresses and also use the provided port in this case. The available methods for host are:</p>
<dl> 
<dt>host name string</dt> 
<dd>supported by Firebird/Interbase, MySQL, Oracle and PostgreSQL backends</dd> 
<dt>IP address string</dt> 
<dd>supported by Firebird/Interbase, MySQL, Oracle and PostgreSQL backends</dd> 
<dt>absolute path to Unix domain socket</dt> 
<dd>currently supported by the PostgreSQL backend only</dd> 
<dt>(relative) directory path with trailing slash/backslash</dt> 
<dd>required by SQLite and SQLite3 backends</dd> 
<dt>section name in configuration file</dt> 
<dd>required by MS SQL Server and Sybase ASE backends</dd>
</dl>
<p>Depending on the native database library, it's also possible to use database specific default values for the host and port parameters by supplying empty, zero-terminated strings or a NULL value.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_init</b>() returns ODBX_ERR_SUCCESS, or an error code whose value is less than zero if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_BACKEND</dt> 
<dd>The backend module returned an error because it couldn't setup the necessary structures</dd> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>handle is NULL and the allocated connection object can't be stored</dd> 
<dt>-ODBX_ERR_NOMEM</dt> 
<dd>Allocating new memory for the connection object failed</dd> 
<dt>-ODBX_ERR_SIZE</dt> 
<dd>The length of a string exceeded the available buffer size</dd> 
<dt>-ODBX_ERR_NOTEXIST</dt> 
<dd>A backend module with this name wasn't found. Either the module isn't installed, the given name was wrong or not in the correct character case</dd> 
<dt>-ODBX_ERR_NOOP</dt> 
<dd>The backend module doesn't provide the required function</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_bind</b>(), <b>odbx_capabilities</b>(), <b>odbx_error</b>(), <b>odbx_finish</b>(), <b>odbx_get_option</b>(), <b>odbx_set_option</b>()</p>
