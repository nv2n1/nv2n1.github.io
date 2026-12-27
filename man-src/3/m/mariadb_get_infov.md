---
title: "mariadb_get_infov(3)"
name: "mariadb_get_infov"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_get_infov/"
description: "mariadb_get_infov – Retrieves generic or connection specific information."
---

<h3>Name</h3>
<p>mariadb_get_infov - retrieves generic or connection related information</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mariadb_get_infov(MYSQL * mysql,
                      <b>enum</b> mariadb_value value,
                      void * arg,
                      ...);
    </pre> </dd>
</dl> <h2>Description</h2>
<p>Retrieves generic or connection specific information. arg (and further arguments) must be a pointer to a variable of the type appropriate for the value argument. The following table shows which variable type to use for each value.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Variable Type</td> <td>Values</td> </tr> <tr> <td>unsigned int</td> <td>MARIADB_CLIENT_VERSION_ID, MARIADB_CONNECTION_ASYNC_TIMEOUT, MARIADB_CONNECTION_ASYNC_TIMEOUT_MS, MARIADB_CONNECTION_ERROR_ID, MARIADB_CONNECTION_PORT, MARIADB_CONNECTION_PROTOCOL_VERSION_ID, MARIADB_CONNECTION_PVIO_TYPE, MARIADB_CONNECTION_SERVER_STATUS, MARIADB_CONNECTION_SERVER_VERSION_ID, MARIADB_CONNECTION_TLS_VERSION_ID</td> </tr> <tr> <td>unsigned long</td> <td>MARIADB_CONNECTION_CLIENT_CAPABILITIES, MARIADB_CONNECTION_EXTENDED_SERVER_CAPABILITIES, MARIADB_CONNECTION_SERVER_CAPABILITIES</td> </tr> <tr> <td>size_t</td> <td>MARIADB_MAX_ALLOWED_PACKET, MARIADB_NET_BUFFER_LENGTH</td> </tr> <tr> <td>const char *</td> <td>MARIADB_CLIENT_VERSION, MARIADB_TLS_LIBRARY, MARIADB_CONNECTION_ERROR, MARIADB_CONNECTION_HOST, MARIADB_CONNECTION_INFO, MARIADB_CONNECTION_SCHEMA, MARIADB_CONNECTION_SERVER_TYPE, MARIADB_CONNECTION_SERVER_VERSION, MARIADB_CONNECTION_SQLSTATE, MARIADB_CONNECTION_SSL_CIPHER, MARIADB_CONNECTION_TLS_VERSION, MARIADB_CONNECTUION_UNIX_SOCKET, MARIADB_CONNECTION_USER,</td> </tr> <tr> <td>const char **</td> <td>MARIADB_CLIENT_ERRORS</td> </tr> <tr> <td>const *MY_CHARSET_INFO</td> <td>MARIADB_CHARSET_NAME, MARIADB_CONNECTION_CHARSET_INFO</td> </tr> <tr> <td>my_socket</td> <td>MARIADB_CONNECTION_SOCKET</td> </tr> <tr> <td>MARIADB_X509_INFO *</td> <td>MARIADB_TLS_PEER_CERT_INFO</td> </tr>
</table> <h3>Value types</h3> <h3>Generic information</h3>
<p>For these information types parameter mysql needs to be set to NULL.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CHARSET_NAME</dd>
</dl>
<p>Retrieves the charset information for a character set by it’s literal representation.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CLIENT_ERRORS</dd>
</dl>
<p>Retrieve array of client errors. This can be used in plugins to set global error messages (which are not exported by MariaDB Connector/C).</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CLIENT_VERSION</dd>
</dl>
<p>The client version in literal representation.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CLIENT_VERSION_ID</dd>
</dl>
<p>The client version in numeric format.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_MAX_ALLOWED_PACKET</dd>
</dl>
<p>Retrieves value of maximum allowed packet size.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_NET_BUFFER_LENGTH</dd>
</dl>
<p>Retrieves the length of net buffer.</p> <h3>Connection and TLS related information</h3>
<p>For these information types parameter mysql must be represent a valid connection handle which was allocated by <b>mysql_init(3)</b>.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_ASYNC_TIMEOUT</dd>
</dl>
<p>Retrieves the timeout for non blocking calls in seconds.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_ASYNC_TIMEOUT_MS</dd>
</dl>
<p>Retrieves the timeout for non blocking calls in milliseconds.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_CHARSET_INFO</dd>
</dl>
<p>Retrieves character set information for given connection.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_CLIENT_CAPABILITIES</dd>
</dl>
<p>Returns the capability flags of the client.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_ERROR</dd>
</dl>
<p>Retrieves error message for last used command.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_ERROR_ID</dd>
</dl>
<p>Retrieves error number for last used command. *MARIADB_CONNECTION_EXTENDED_SERVER_CAPABILITIES</p>
<p>Returns the extended capability flags of the connected MariaDB server</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_HOST</dd>
</dl>
<p>Returns host name of the connected MariaDB server</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_INFO</dd>
</dl>
<p>Retrieves generic info for last used command.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_PORT</dd>
</dl>
<p>Retrieves the port number of server host.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_PROTOCOL_VERSION_ID</dd>
</dl>
<p>Retrieves the protocol version number.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_PVIO_TYPE</dd>
</dl>
<p>Retrieves the pvio plugin used for specified connection.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_SCHEMA</dd>
</dl>
<p>Retrieves the current schema.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_SERVER_CAPABILITIES</dd>
</dl>
<p>Retrievrs the capability flags of the connected server.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_SERVER_STATUS</dd>
</dl>
<p>Returns server status after last operation.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_SERVER_TYPE</dd>
</dl>
<p>Retrieves the type of the server.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_SERVER_VERSION</dd>
</dl>
<p>Retrieves the server version in literal format.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_SERVER_VERSION_ID</dd>
</dl>
<p>Retrieves the server version in numeric format.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_SOCKET</dd>
</dl>
<p>Retrieves the handle (socket) for given connection.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_SQLSTATE</dd>
</dl>
<p>Retrieves current sqlstate information for last used command.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_SSL_CIPHER</dd>
</dl>
<p>Retrieves the TLS/SSL cipher in use.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_TLS_LIBRARY</dd>
</dl>
<p>Retrieves the name of TLS library.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_TLS_VERSION</dd>
</dl>
<p>Retrieves the TLS protocol version used in literal format.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_TLS_VERSION_ID</dd>
</dl>
<p>Retrieves the TLS protocol version used in numeric format.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_UNIX_SOCKET</dd>
</dl>
<p>Retrieves the file name of the unix socket</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_CONNECTION_USER</dd>
</dl>
<p>Retrieves connection’s user name.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_TLS_PEER_CERT_INFO Retrieves peer certificate information for TLS connections. The returned pointer to a MARIADB_X509_INFO structure becomes invalid after the connection has been closed. (Added in version 3.4.0)</dd> 
<dt>•</dt> 
<dd>MARIADB_TLS_VERIFY_STATUS Retrieves the status of a previous peer certificate verification. The status is represented as a combination of TLS verification flags. This option was added in version 3.4.1</dd>
</dl> <h3>Returns</h3>
<p>Returns zero on success, non zero if an error occurred (e.g. if an invalid option was specified),</p> <h3>Source file</h3>
<p>libmariadb/mariadb_lib.c</p> <h3>History</h3>
<p>This function was added in MariaDB Connector/C 3.0,</p> <h3>Examples</h3>
<dl> 
 
<dd> <pre>/* get server port for current connection */
unsigned int port;
mariadb_get_infov(mysql, MARIADB_CONNECTION_PORT, (void *)&amp;port);
    </pre> </dd> 
 
<dd> <pre>/* get user name for current connection */
const char *user;
mariadb_get_infov(mysql, MARIADB_CONNECTION_USER, (void *)&amp;user);
    </pre> </dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_get_optionv(3)</b></dd>
</dl>
