---
title: "mysql_real_connect(3)"
name: "mysql_real_connect"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_real_connect/"
description: "mysql_real_connect – Establishes a connection to a database server."
---

<h3>Name</h3>
<p>mysql_real_connect - establishes a connection to a MariaDB database server</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>MYSQL * mysql_real_connect(MYSQL *mysql,
                           const char *host,
                           const char *user,
                           const char *passwd,
                           const char *db,
                           unsigned int port,
                           const char *unix_socket,
                           unsigned long flags);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Establishes a connection to a database server.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b></dd> 
<dt>•</dt> 
<dd>host - can be either a host name or an IP address. Passing the NULL value or the string “localhost” to this parameter, the local host is assumed. When possible, pipes will be used instead of the TCP/IP protocol. Since version 3.3.0 it is also possible to provide a comma separated list of hosts for simple fail over in case of one or more hosts are not available.</dd> 
<dt>•</dt> 
<dd>user - the user name. If NULL or an empty string “” is specified, the current user will be used.</dd> 
<dt>•</dt> 
<dd>passwd - If provided or NULL, the server will attempt to authenticate the user against those user records which have no password only. This allows one username to be used with different permissions (depending on if a password as provided or not).</dd> 
<dt>•</dt> 
<dd>db - if provided will specify the default database to be used when performing queries.</dd> 
<dt>•</dt> 
<dd>port - specifies the port number to attempt to connect to the server.</dd> 
<dt>•</dt> 
<dd>unix_socket - specifies the socket or named pipe that should be used.</dd> 
<dt>•</dt> 
<dd>flags - the flags allows various connection options to be set</dd>
</dl>

<table> <tr style="border-bottom-style: solid;"> <td>Flag</td> <td>Description</td> </tr> <tr> <td>CLIENT_FOUND_ROWS</td> <td>Return the number of matched rows instead of number of changed rows.</td> </tr> <tr> <td>CLIENT_NO_SCHEMA</td> <td>Forbids the use of database.tablename.column syntax and forces the SQL parser to generate an error.</td> </tr> <tr> <td>CLIENT_COMPRESS</td> <td>Use compression protocol</td> </tr> <tr> <td>CLIENT_IGNORE_SPACE</td> <td>Allows spaces after function names. All function names will become reserved words.</td> </tr> <tr> <td>CLIENT_LOCAL_FILES</td> <td>Allows LOAD DATA LOCAL statements</td> </tr> <tr> <td>CLIENT_MULTI_STATEMENTS</td> <td>Allows the client to send multiple statements in one command. Statements will be divided by a semicolon.</td> </tr> <tr> <td>CLIENT_MULTI_RESULTS</td> <td>Indicates that the client is able to handle multiple result sets from stored procedures or multi statements. This option will be automatically set if CLIENT_MULTI_STATEMENTS is set.</td> </tr> <tr> <td>CLIENT_REMEMBER_OPTIONS</td> <td>Remembers options passed to <b>mysql_optionsv(3)</b> if a connect attempt failed. If MYSQL_OPTIONS_RECONNECT option was set to true, options will be saved and used for reconnection.</td> </tr>
</table> <h3>Return value</h3>
<p>returns a connection handle (same as passed for 1st parameter) or NULL on error. On error, please check <b>mysql_errno(3)</b> and <b>mysql_error(3)</b> functions for more information.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The password doesn’t need to be encrypted before executing mysql_real_connect(). This will be handled in the client server protocol.</dd> 
<dt>•</dt> 
<dd>The connection handle can’t be reused for establishing a new connection. It must be closed and reinitialized before.</dd> 
<dt>•</dt> 
<dd>mysql_real_connect() must complete successfully before you can execute any other API functions beside <b>mysql_optionsv(3)</b>.</dd> 
<dt>•</dt> 
<dd>host parameter may contain multiple host/port combinations (supported since version 3.3.0). The following syntax is required:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>hostname and port must be separated by a colon (:)</dd> 
<dt>•</dt> 
<dd>IPv6 addresses must be enclosed within square brackets</dd> 
<dt>•</dt> 
<dd>hostname:port pairs must be be separated by a comma (,)</dd> 
<dt>•</dt> 
<dd>if only one host:port was specified, the host string needs to end with a comma.</dd> 
<dt>•</dt> 
<dd>if no port was specified, the default port will be used.</dd>
</dl>
<p><b>Examples for failover host string:</b></p>
<p>host=[::1]:3306,192.168.0.1:3306,test.example.com</p>
<p>host=127.0.0.1:3306,</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_init(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_close(3)</b></dd> 
<dt>•</dt> 
<dd><b>mariadb_reconnect(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_error(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_errno(3)</b></dd>
</dl>
