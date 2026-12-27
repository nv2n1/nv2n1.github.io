---
title: "mysql_optionsv(3)"
name: "mysql_optionsv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_optionsv/"
description: "mysql_optionsv – Used to set extra connect options and affect behavior for a connection."
---

<h3>Name</h3>
<p>mysql_optionsv - Used to set extra connect options and affect behavior of a connection</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_optionsv(MYSQL * mysql,
                   <b>enum</b> mysql_option,
                   const void * arg,
                   ...);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Used to set extra connect options and affect behavior for a connection. This function may be called multiple times to set several options. mysql_optionsv() should be called after <b>mysql_init(3)</b>.</p> <h3>Options</h3>
<p>The following table shows which variable type to use for each option.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Variable Type</td> <td>Values</td> </tr> <tr> <td>my_bool</td> <td>MYSQL_OPT_RECONNECT, MYSQL_SECURE_AUTH, MYSQL_REPORT_DATA_TRUNCATION, MYSQL_OPT_SSL_ENFORCE, MYSQL_OPT_SSL_VERIFY_SERVER_CERT, MARIADB_OPT_SKIP_READ_RESPONSE</td> </tr> <tr> <td>unsigned int</td> <td>MYSQL_OPT_PORT, MYSQL_OPT_LOCAL_INFILE, MYSQL_OPT_CONNECT_TIMEOUT, MYSQL_OPT_PROTOCOL, MYSQL_OPT_READ_TIMEOUT, MYSQL_OPT_WRITE_TIMEOUT</td> </tr> <tr> <td>unsigned long</td> <td>MYSQL_OPT_NET_BUFFER_LENGTH, MYSQL_OPT_MAX_ALLOWED_PACKET</td> </tr> <tr> <td>const char *</td> <td>MYSQL_INIT_COMMAND, MARIADB_OPT_UNIXSOCKET, MARIADB_OPT_PASSWORD , MARIADB_OPT_USER, MARIADB_OPT_HOST, MARIADB_OPT_SCHEMA, MYSQL_OPT_SSL_KEY, MYSQL_OPT_SSL_CERT, MYSQL_OPT_SSL_CA, MYSQL_OPT_SSL_CAPATH, MYSQL_SET_CHARSET_NAME, MYSQL_SET_CHARSET_DIR, MYSQL_OPT_SSL_CIPHER, MYSQL_SHARED_MEMORY_BASE_NAME, MYSQL_PLUGIN_DIR, MYSQL_DEFAULT_AUTH, MARIADB_OPT_SSL_FP, MARIADB_OPT_SSL_FP_LIST, MARIADB_OPT_TLS_PASSPHRASE, MARIADB_OPT_TLS_VERSION, MYSQL_OPT_BIND, MYSQL_OPT_CONNECT_ATTR_DELETE, MYSQL_OPT_CONNECT_ATTR_ADD, MARIADB_OPT_CONNECTION_HANDLER, MYSQL_SERVER_PUBLIC_KEY, MARIADB_OPT_RESTRICTED_AUTH</td> </tr> <tr> <td>const char*, unsigned int</td> <td>MARIADB_OPT_RPL_REGISTER_REPLICA</td> </tr> <tr> <td>-</td> <td>MYSQL_OPT_CONNECT_ATTR_RESET</td> </tr> <tr> <td>void *</td> <td>MARIADB_OPT_PROXY_HEADER</td> </tr>
</table>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_SSL_ENFORCE</dd>
</dl>
<p>Enable or disable TLS. This option can be used to enable TLS without having to provide TLS certificates, keys or CAs.</p>
<p><b>Note</b>: currenty this does not enforce TLS like the option name would suggest. If the server does not support TLS, the protocol will fall back to unencrypted communication. To enforce the use of TLS, use MYSQL_OPT_SSL_VERIFY_SERVER_CERT instead.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_INIT_COMMAND</dd>
</dl>
<p>Command(s) which will be executed when connecting and reconnecting to the server.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_COMPRESS</dd>
</dl>
<p>Use the compressed protocol for client server communication. If the server doesn’t support compressed protocol, the default protocol will be used.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_CONNECT_TIMEOUT</dd>
</dl>
<p>Connect timeout in seconds. This value will be passed as an unsigned ##int## parameter.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_LOCAL_INFILE</dd>
</dl>
<p>Enable or disable the use of LOAD DATA LOCAL INFILE</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_NAMED_PIPE</dd>
</dl>
<p>For Windows operating systems only: Use named pipes for client/server communication.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_PROGRESS_CALLBACK</dd>
</dl>
<p>Specifies a callback function which will be able to visualize the progress of certain long running statements (i.e. LOAD DATA LOCAL INFILE or ALTER TABLE). The callback function must be defined as followed:</p>
<dl> 
 
<dd> <pre>static void report_progress(const MYSQL *mysql __attribute__((unused)),
                            uint stage, uint max_stage,
                            double progress __attribute__((unused)),
                            const char *proc_info __attribute__((unused)),
                            uint proc_info_length __attribute__((unused)))
    </pre> </dd> 
<dt>•</dt> 
<dd>MYSQL_OPT_PROTOCOL</dd>
</dl>
<p>Specify the type of client/server protocol. Possible values are: MYSQL_PROTOCOL_TCP, MYSQL_PROTOCOL_SOCKET, MYSQL_PROTOCOL_PIPE and MYSQL_PROTOCOL_MEMORY.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_RECONNECT</dd>
</dl>
<p>Enable or disable automatic reconnect.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_READ_TIMEOUT</dd>
</dl>
<p>Specifies the timeout in seconds for reading packets from the server.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_WRITE_TIMEOUT</dd>
</dl>
<p>Specifies the timeout in seconds for sending packets to the server.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_READ_DEFAULT_FILE</dd>
</dl>
<p>Read options from the specified configuration file. If an empty string is passed, the default configuration files (such as /etc/my.cnf, /etc/mysql/my.cnf) will be read. By default, configuration files are not processed unless this option is specified.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_READ_DEFAULT_GROUP Read options from the specified group within the default configuration file or the file specified by MYSQL_READ_DEFAULT_FILE. Passing an empty string will result in all sections being processed. If no specific file is provided via MYSQL_READ_DEFAULT_FILE, all available default configuration files will be considered.</dd>
</dl> <p><b>Note:</b> In addition to a specified group the following groups will be always processed:</p>
<dl> 
<dt>•</dt> 
<dd>[client]</dd> 
<dt>•</dt> 
<dd>[client-server]</dd> 
<dt>•</dt> 
<dd>[client-mariadb]</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>MYSQL_REPORT_DATA_TRUNCATION</dd>
</dl>
<p>Enable or disable reporting data truncation errors for prepared statements.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_BIND</dd>
</dl>
<p>Specify the network interface from which to connect to MariaDB Server.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_PLUGIN_DIR</dd>
</dl>
<p>Specify the location of client plugins.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_NONBLOCK</dd>
</dl>
<p>Specify stack size for non blocking operations. The argument for MYSQL_OPT_NONBLOCK is the size of the stack used to save the state of a non-blocking operation while it is waiting for I/O and the application is doing other processing. Normally, applications will not have to change this, and it can be passed as zero to use the default value.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_NET_BUFFER_LENGTH</dd>
</dl>
<p>Initial network buffer size in bytes. The default value is 16777216 (16MiB).</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_MAX_ALLOWED_PACKET</dd>
</dl>
<p>Maximum allowed packet length. The default value is 1073741824 (1GiB) on the client side. If the limit is exceeded by a packet sent by the server, an error is generated.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_OPT_CONNECTION_HANDLER</dd>
</dl>
<p>Specify the name of a connection handler plugin.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_OPT_USERDATA</dd>
</dl>
<p>Bundle user data to the current connection, e.g. for use in connection handler plugins. This option requires 4 parameters: connection, option, key and value:</p>
<dl> 
 
<dd> <pre>mysql_optionsv(mysql, MARIADB_OPT_USERDATA, (void *)&quot;my_key&quot;, (void *)value);
    </pre> </dd> 
<dt>•</dt> 
<dd>MARIADB_OPT_CONNECTION_READ_ONLY</dd>
</dl>
<p>This option is used by connection handler plugins and indicates that the current connection will be used for read operations only.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_CAN_HANDLE_EXPIRED_PASSWORDS</dd>
</dl>
<p>If this option is set, the client indicates that it will be able to handle expired passwords by setting the CLIENT_CAN_HANDLE_EXPIRED_PASSWORDS capability flag. If the password has expired and CLIENT_CAN_HANDLE_EXPIRED_PASSWORDS is set, the server will not return an error when connecting, but put the connection in sandbox mode, where all commands will return error 1820 (ER_MUST_CHANGE_PASSWORD) unless a new password was set. This option was added in MariaDB Connector/C 3.0.4</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_OPT_STATUS_CALLBACK</dd>
</dl>
<p>Specifies a callback function which will be called whenever the server status changes or the server sent session_track information to the client:</p>
<dl> 
 
<dd> <pre>mysql_optionsv(mysql, MARIADB_OPT_STATUS_CALLBACK, function, data)
    </pre> </dd>
</dl>
<p>The callback function must be defined as follows:</p>
<dl> 
 
<dd> <pre>    void status_callback(void *data, <b>enum</b> enum_mariadb_status_info type, ..)
    </pre> </dd>
</dl>
<p>Parameters:</p>
<dl> 
 
<dd> <pre>    - data  Pointer passed with registration of callback function
            (usually a connection handle)
    - type  Information type  STATUS_TYPE or SESSION_TRACK_TYPE  
    </pre> </dd>
</dl>
<p>Variadic Parameters:</p>
<dl> 
 
<dd> <pre> if (type == STATUS_TYPE):
    - server status (unsigned int)
 if (type == SESSION_TRACK_TYPE)
    - enum enum_session_state_type track_type - session track type
    if (track_type == SESSION_TRACK_SYSTEM_VARIABLES)
      - MARIADB_CONST_STRING *key
      - MARIADB_CONST_STRING *value
    else
      - MARIADB_CONST_STRING *value
    </pre> </dd>
</dl>
<p>` Note: Specifying a callback function overwrites the internal session tracking function, so API functions mysql_session_track_get_first()/next() can’t be used.</p>
<p>An example can be found in unittest/libmariadb/connection.c (test_status_callback)</p>
<p>Addid in version 3.3.2</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_OPT_SKIP_READ_RESPONSE</dd>
</dl>
<p>Don’t read response packets in binary protocol.</p>
<p>Added in version 3.1.13</p> <h3>Replication/Binlog API options</h3>
<dl> 
<dt>•</dt> 
<dd>MARIADB_OPT_RPL_REGISTER_REPLICA</dd>
</dl>
<p>Specifies host name and port for Binlog/API. When this option was set, rpl_open() will register replica with server_id, host and port to the connected server. This information can be retrieved by SHOW SLAVE STATUS command. This option was added in version 3.3.1</p> <h3>TLS/SSL and Security options</h3>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_SSL_KEY</dd>
</dl>
<p>Specify the name of a key for a secure connection. If the key is protected with a passphrase, the passphrase needs to be specified with MARIADB_OPT_PASSPHRASE option.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_SSL_CERT</dd>
</dl>
<p>Specify the name of a certificate for a secure connection.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_SSL_CA</dd>
</dl>
<p>Specify the name of a file which contains one or more trusted CAs.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_SSL_CAPATH</dd>
</dl>
<p>Specify the path which contains trusted CAs.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_SSL_CIPHER</dd>
</dl>
<p>Specify one or more (SSLv3, TLSv1.0 or TLSv1.2) cipher suites for TLS encryption. Even if Connector/C supports TLSv1.3 protocol, it is not possible yet to specify TLSv1.3 cipher suites.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_SSL_CRL</dd>
</dl>
<p>Specify a file with a certificate revocation list.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_SSL_CRLPATH</dd>
</dl>
<p>Specify a directory with contains files with certificate revocation lists.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_OPT_SSL_FP</dd>
</dl>
<p>Specify the fingerprint hash of a server certificate for validation during the TLS handshake. For versions prior to 3.4.0 the hash is a SHA1 hash, for versions 3.4.0 and newer SHA256,SHA384 or SHA512.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_OPT_SSL_FP_LIST</dd>
</dl>
<p>Specify a file which contains one or more fingerprint hashes of server certificates for validation during the TLS handshake. For versions prior to 3.4.0 the hash is a SHA1 hash, for versions 3.4.0 and newer SHA256,SHA384 or SHA512.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_OPT_SSL_PASPHRASE</dd>
</dl>
<p>Specify a passphrase for a passphrase protected client key.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_SSL_VERIFY_SERVER_CERT</dd>
</dl>
<p>Enable (or disable) the verification of the host name against common name (CN) of the server’s host certificate.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_SERVER_PUBLIC_KEY</dd>
</dl>
<p>Specifies the name of the file which contains the RSA public key of the database server. The format of this file must be in PEM format. This option is used by the caching_sha2_password plugin and was added in Connector/C 3.1.0</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_OPT_TLS_CIPHER_STRENGTH</dd>
</dl>
<p>This option is not in use anymore.</p>
<dl> 
<dt>•</dt> 
<dd>MARIADB_OPT_RESTRICTED_AUTH</dd>
</dl>
<p>Specifies one or more comma separated authentication plugins which are allowed for authentication. If the database server asks for an authentication plugin not listed in this option, MariaDB Connector/C will return an error. This option was added in MariaDB Connector/C 3.3.0</p> <h3>Proxy settings</h3>
<p>As per the proxy protocol specification, the connecting client can prefix its first packet with a proxy protocol header. The server will parse the header and assume the client’s IP address is the one set in the proxy header. * MARIADB_OPT_PROXY_HEADER - specifies the proxy header which will be prefixed to the first packet. Parameters are void * for the prefix buffer and size_t for length of the buffer:</p>
<dl> 
 
<dd> <pre>const char *hdr=&quot;PROXY TCP4 192.168.0.1 192.168.0.11 56324 443\r\n&quot;;
mysql_optionsv(mysql, MARIADB_OPT_PROXY_HEADER, hdr,  strlen(hdr));
    </pre> </dd>
</dl> <h3>Connection Attributes</h3>
<p>Connection attributes are stored in the session_connect_attrs and session_account_connect_attrsPerformance Schema tables. By default, MariaDB Connector/C sends the following connection attributes to the server: * _client_name: always “libmariadb” * _client_version: version of MariaDB Connector/C * _os: operation system * _pid: process id * _platform: e.g. x86 or x64 * _server_host: the host name (as specified in mysql_real_connect). This attribute was added in Connector/C 3.0.5</p>
<p><b>Note:</b> If the Performance Schema is disabled, connection attributes will not be stored on server.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_CONNECT_ATTR_DELETE</dd>
</dl>
<p>Deletes a connection attribute for the given key.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_CONNECT_ATTR_ADD</dd>
</dl>
<p>Adds a key/value pair to connection attributes. The total length of the stored connection attributes is limited to a maximum of 65535 bytes.</p>
<dl> 
<dt>•</dt> 
<dd>MYSQL_OPT_CONNECT_ATTR_RESET</dd>
</dl>
<p>Clears the current list of connection attributes.</p> <h3>See Also</h3>
<p><i></i><b><i>mysql_init(3)</i></b><i> </i><b>mysql_real_connect(3)</b></p>
