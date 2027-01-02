---
title: "odbx_bind(3)"
name: "odbx_bind"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_bind/"
description: "odbx_bind, odbx_bind_simple – User authentication for a database connection"
---

<p>odbx_bind, odbx_bind_simple – User authentication for a database connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_bind
(odbx_t* handle, const char* database, const char* who, const char* cred, int method);
int odbx_bind_simple
(odbx_t* handle, const char* database, const char* who, const char* cred);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_bind</b>() associates a connection created by <b>odbx_init</b>() to a specific database after the server verified and accepted the user credentials. All further operations will (normally) only affect the tables and records within this database. The operations may be limited to certain subset depending on the privileges granted to the given user account. If binding to the database instance succeeded, <b>odbx_bind</b>() also enables compatibility to the ANSI SQL standard if this is possible for the database server implementation.</p>
<p><b>odbx_bind_simple</b>() performs the same tasks as <b>odbx_bind</b>() but can't do anything else than simple user name / password authentication. It shouldn't be used in applications linking to the OpenDBX library version 1.1.1 or later and it will be removed from the library at a later stage.</p>
<p>Both functions accept almost the same parameters. The handle parameter always has to be a pointer to a valid connection object allocated by <b>odbx_init</b>(). The availability of certain options or the behavior of the connection associated to the given odbx_t pointer can be queried by calling <b>odbx_get_option</b>() respectively changed by <b>odbx_set_option</b>(). Changes must be done before calling <b>odbx_bind</b>() to take any effect. Examples of options are the thread-safetiness of the native database client library or the support for sending multiple statements at once.</p>
<p>database is necessary to let the database server know which database should be used for executing all further requests. In combination with the authentication parameters who and cred, it usually allows or denies operations on tables and records within this database. Contrary to that, SQLite doesn't use who and cred but relies on the file system permissions instead to grant access to the whole database file. If they are used, the supplied values for all three parameters must be zero-terminated strings and should be in exactly the same character case as stored by the database manager. Otherwise, if they are unused they can also be NULL. Some database libraries also support default values provided by a configuration file if a parameter is NULL.</p>
<p>method specifies the mechanism for authenticating a user account before it can perform operations on tables and records. Currently, all database backend modules only support the ODBX_BIND_SIMPLE method which provides basic user name / password authentication. In this case, the parameter who must be the name of an user account while cred has to be the password that belongs to the given account.</p>
<p>An already associated connection object can be detached from the database and rebound to the same database server. It is possible to bind it to another database, with another user account and other options set by detaching the connection object with <b>odbx_unbind</b>() first before invoking <b>odbx_bind</b>() with the same or with different parameters again.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_init</b>() returns ODBX_ERR_SUCCESS, or an error code whose value is less than zero if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_BACKEND</dt> 
<dd>The backend module returned an error because it couldn't connect to the database or the authentication using the supplied parameters failed</dd> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>One of the supplied parameters is invalid or is NULL and this isn't allowed in the used backend module or in the native database client library</dd> 
<dt>-ODBX_ERR_NOMEM</dt> 
<dd>Allocating additionally required memory failed</dd> 
<dt>-ODBX_ERR_SIZE</dt> 
<dd>The length of a string exceeded the available buffer size</dd> 
<dt>-ODBX_ERR_NOTSUP</dt> 
<dd>The supplied authentication method is not supported by the backend module</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_error</b>(), <b>odbx_error_type</b>(), <b>odbx_init</b>(), <b>odbx_query</b>(), <b>odbx_unbind</b>()</p>
