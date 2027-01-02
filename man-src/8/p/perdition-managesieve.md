---
title: "perdition.managesieve(8)"
name: "perdition-managesieve"
section: "8"
letter: "p"
url: "/docs/linux/man/8-perdition-managesieve/"
description: "perdition – POP3 and IMAP4 proxy server"
---

<p>perdition – POP3 and IMAP4 proxy server</p> <h2>SYNOPSIS</h2>
<pre><code>perdition [options]
perdition.pop3 [options]
perdition.pop3s [options]
perdition.imap4 [options]
perdition.imap4s [options]
perdition.imaps [options]
perdition.managesieve [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>perdition</b> allows users to connect to a content-free POP3, IMAP4 or ManageSieve server that will redirect them to their real POP3, IMAP4 or ManageSieve server respectively. This enables mail retrieval and sieve management for a domain to be split across multiple real mail servers on a per user basis. This can also be used to as a POP3, IMAP4 and ManageSieve proxy especially in firewall applications. And as a method of migrating users to new servers.</p>
<p>When a connection is made to perdition in POP3 mode, it reads the users authentication credentials and then refers to its popmap to find the real-server that the user's connection should be forwarded to. A connection is made to the real-server and perdition then passes on the authentication credentials. If authentication is successful then perdition pipes data between the end-user and the real-server. If authentication fails then the real-server connection is closed and the client connection is reset to the state it was in on initial connection. That is new authentication credentials are expected.</p>
<p>N.B: No IMAP authentication schemes, other than the LOGIN command are accepted.</p>
<p>When invoked as <b>perdition.pop3</b>, <b>perdition.pop3s</b>, <b>perdition.imap4</b>, <b>perdition.imap4s</b> or <b>perdition.managesieve</b> then perdition will run in POP3, POP3S, IMAP4, IMAP4S or MANAGESIEVE mode respectively, unless overridden on the command line or in the configuration file. <b>perdition.imaps</b> also runs perdition in IMAP4S mode and is provided to get around the truncation of process names in the /proc filesystem on Linux which can cause init scripts to fail to stop perdition correctly.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A|--add_domain STATE[,STATE...][,STRIP_DEPTH]:</b></dt> 
<dd>Appends a domain to the USER based on the IP address connected to in given state(s). The domain name to append will be the reverse-lookup of the IP address connected to. If there is no reverse lookup for this IP address, then a domain will not be appended. Probably the easiest way to enforce this mapping is to add entries to /etc/hosts. <p>The valid states are servername_lookup, local_authentication, remote_login and all</p> <p><b>servername_lookup:</b> Append the domain to the username for lookup of username in Popmap. Will not take effect if client_server_specification is in effect.</p> <p><b>local_authentication:</b> Append the domain to the username for use in local authentication. Only has effect if authenticate_in is in effect.</p> <p><b>remote_login:</b> Send the username with the domain appended to the real-server for authentication.</p> <p><b>all:</b> Short-Hand for all of above states.</p> <p>The domain may also have leading levels striped, essentially to convert a hostname to a domain name. The depth of the strip defaults to 1, which would mean that www.au.vergenet.net would become au.vergenet.net. A depth of 2 would cause it to become vergenet.net and so forth. A depth of 0 leaves the name unchanged. The depth and may be specified by appending &quot;,STRIP_DEPTH&quot; to the state. For compatibility reasons the default depth is 1.</p> <p>e.g. all,2</p> <p>(the default value for add_domain is &quot;&quot;)</p> </dd> 
<dt><b>--authenticate_timeout:</b></dt> 
<dd>Idle timeout in seconds used while the user is unauthenticated. Zero for infinite timeout.</dd> 
<dt><b>-a, --authenticate_in:</b></dt> 
<dd>User is authenticated by perdition before connection to back-end server is made. Only available if perdition is compiled with pam support.</dd> 
<dt><b>-B, --no_bind_banner:</b></dt> 
<dd>Use the hostname derived from usname in the banner. In inetd mode this is always the case. In non-inetd mode if this option is not in effect then the IP address used to accept a connection will be used and if -n|--no_loookup is not in effect it will be resolved.</dd> 
<dt><b>-b, --bind_address SERVER[,SERVER...]:</b></dt> 
<dd>Bind to these addresses and ports. interfaces with this address. Format is as per the --outgoing_server option. If the port is omitted, then the listen_port will be used. <p>In non-inetd mode, connections will only be accepted to the listed servers. If un-set connections will be accepted on all addresses on the listen_port.</p> <p>(default &quot;&quot;)</p> </dd> 
<dt><b>-C|--connection_logging:</b></dt> 
<dd>Log interaction between clients, perdition and servers during authentication phase. <p><b>Note:</b> -d|--debug must be specified for this option to take effect.</p> </dd> 
<dt><b>--connect_relog SECONDS:</b></dt> 
<dd>How often to relog the connection. For use in conjunction with POP and IMAP before SMTP. If zero then the connection will not be reloged. <br/> (default 300)</dd> 
<dt><b>-c, --client_server_specification:</b></dt> 
<dd>Allow USER of the form user&lt;delimiter&gt;server[:port] to specify the server and port for a user.</dd> 
<dt><b>-D, --domain_delimiter STRING:</b></dt> 
<dd>Delimiter between username and domain. <br/> (default &quot;@&quot;)</dd> 
<dt><b>-d, --debug:</b></dt> 
<dd>Turn on verbose debugging.</dd> 
<dt><b>-e, --explicit_domain STRING:</b></dt> 
<dd>With -A, use STRING as the default domain rather than deriving from the IP address connected to. <br/> (default NULL)</dd> 
<dt><b>-F, --log_facility FACILITY:</b></dt> 
<dd>Facility to log to. If the facility has a leading '/' then it will be treated as a file. If is &quot;-&quot; or &quot;+&quot; then log to stdout or stderr respectively. Otherwise it is assumed to be the name of a syslog facility. See syslog.conf(5) for valid syslog facility names. <br/> (default &quot;mail&quot;) <br/> Notes: If an error occurs before options are read it may be logged to stderr. If stdout or stderr is specified as the facility, then the process will not fork and detach from the terminal.</dd> 
<dt><b>-f, --config_file FILENAME:</b></dt> 
<dd>Name of config file to read. Command line options override options set in config file. <p>The default is derived as follows:</p> <p>The sysconfig dir (&quot;/etc/perdition&quot; for example) is checked for &lt;basename&gt;.conf. If this is found then it is used. So if perdition is invoked as /usr/sbin/perdition.pop3, and /etc/perdition/perdition.pop3.conf exists then it will be used.</p> <p>Next the sysconfig dir is checked for peridtion.&lt;protocol&gt;.conf, where protocol is the ASCII representation of the protocol being used, one of &quot;imap4&quot;, &quot;imap4s&quot;, &quot;pop3&quot;, &quot;pop3s&quot; or &quot;managesieve&quot;. So if perdition is being run in imap4 mode, and /etc/perdition/perdition.imap4.conf exists, then it is used. Note that the protocol name is lowercase.</p> <p>Next the sysconfig dir is checked for perdition.conf, if it is found then it is used.</p> <p>If none of these files are found then no configuration file is used.</p> </dd> 
<dt><b>-g, --group GROUP:</b></dt> 
<dd>Group to run as. <br/> (default &quot;nobody&quot;)</dd> 
<dt><b>-h, --help:</b></dt> 
<dd>Display this message</dd> 
<dt><b>-I, --capability STRING:</b></dt> 
<dd>Deprecated in favour of --pop_capability and --imap_capability</dd> 
<dt><b>--imap_capability STRING:</b></dt> 
<dd>Capabilities for IMAP3 and IMAP4S <p>This string is taken as a string literal that will be returned when a client issues the CAPABILITY command. As such the capabilities should be space delimited. The default is &quot;IMAP4 IMAP4REV1&quot;. However, perdition does support RFC 2088 non-synchronising string literals, if the real servers also support this then the capability may be set to &quot;IMAP4 IMAP4REV1 LITERAL+&quot;.</p> <p>If perdition is running with ssl_mode includes to ssl_listen then the capability STARTTLS will be appended to the list of capabilities if it is not already present. Similarly this capability will be removed from the list of capabilities if present and perdition is not running with an ssl_mode that includes to ssl_listen.</p> <p>Perdition may also manipulate the capability in IMAP mode to add and remove the LOGINDISABLED capability if the no_login capability is in effect or if the ssl_mode includes tls_listen_force or tls_outgoing_force.</p> </dd> 
<dt><b>-i, --inetd_mode:</b></dt> 
<dd>Run in inetd mode</dd> 
<dt><b>-L, --connection_limit LIMIT:</b></dt> 
<dd>Maximum number of connections to accept simultaneously. A value of zero sets no limit on the number of simultaneous connections. <br/> (default 0)</dd> 
<dt><b>-l, --listen_port PORT_NUMBER|PORT_NAME:</b></dt> 
<dd>Port to listen on. <p>The default is 110, 995, 143, 993 and 4190 for POP3, POP3S, IMAP4, IMAP4S and MANAGESIEVE mode respectively.</p> </dd> 
<dt><b>--login_disabled:</b></dt> 
<dd>Do not allow users to log in. Also adds LOGINDISABLED to capability list in IMAP4 and IMAP4S mode.</dd> 
<dt><b>--log_passwd STATE:</b></dt> 
<dd>Log the users password. <br/> (default &quot;never&quot;) <p><b>fail:</b> log the password on failed connection attempts.</p> <p><b>ok:</b> log the password on successful connection attempts.</p> <p><b>never:</b> never log the password</p> <p><b>always:</b> always log the password</p> <p><b>Note:</b> -d|--debug must be specified for this option to take effect.</p> </dd> 
<dt><b>--lower_case state[,state...]:</b></dt> 
<dd>Convert usernames to lower case according the the locale in given state(s). See A|add_domain for a description of the states. <br/> (default &quot;(null)&quot;)</dd> 
<dt><b>--managesieve_capability STRING:</b></dt> 
<dd>Capabilities for ManageSieve <p>This string is taken as a string literal that will be returned when a client connects or issues the CAPABILITY command. As such the capabilities should be quoted, using escape char \, and double space delimited.</p> <p>If perdition is running with ssl_mode includes to ssl_listen then the capability STARTTLS will be appended to the list of capabilities if it is not already present. Similary this capability will be removed from the list of capabilities if present and perdition is not running with an ssl_mode that includes to ssl_listen.</p> <p>Examples</p> <p>Two options, each with a value <br/> &quot;\&quot;OPTION1\&quot; \&quot;VALUE\&quot; \&quot;OPTION2\&quot; \&quot;VALUE\&quot;&quot;</p> <p>Two options, but only one with a value <br/> &quot;\&quot;OPTION1\&quot; \&quot;OPTION2\&quot; \&quot;VALUE\&quot;&quot;</p> <p>(default &quot;&quot;IMPLEMENTATION&quot; &quot;perdition&quot; &quot;SIEVE&quot; &quot;comparator-i; octet comparator-i;ascii-casemap fileinto reject envelope encoded-character vacation subaddress comparator-i;ascii-numeric relational regex imap4flags copy include variables body enotify environment mailbox date&quot; &quot;SASL&quot; &quot;PLAIN&quot; &quot;NOTIFY&quot; &quot;mailto&quot; &quot;VERSION&quot; &quot;1.19-rc2&quot;&quot;)</p> </dd> 
<dt><b>-M, --map_library FILENAME:</b></dt> 
<dd>Library to open that provides functions to look up the server for a user. An empty (&quot;&quot;) library means that no library will be accessed and hence, no lookup will take place. <br/> (default &quot;/usr/lib/libperditiondb_gdbm.so.0&quot;)</dd> 
<dt><b>-m, --map_library_opt STRING:</b></dt> 
<dd>String option to pass to database access function provided by the library specified by the map_library directive. The treatment of this string is up to the library. See perditiondb(5) for more details of how individual map_libraries handle this string. <br/> (default &quot;&quot;)</dd> 
<dt><b>--no_daemon:</b></dt> 
<dd>Do not detach from terminal. Makes no sense if inetd_mode is in effect.</dd> 
<dt><b>-n, --no_lookup:</b></dt> 
<dd>Disable host and port lookup, implies no_bind_banner. Please note that if this option is enabled, then perdition will not resolve host or port names returned by popmap lookups, thus, your popmap must return ip addresses and port numbers.</dd> 
<dt><b>-O, --ok_line:</b></dt> 
<dd>Use STRING as the OK line to send to the client. Overridden by server_resp_line. OK and will be prepended to STRING, and in IMAP mode a tag will also be prepended to the string. <br/> (default &quot;You are so in&quot;)</dd> 
<dt><b>--server_ok_line:</b></dt> 
<dd>This option is deprecated and may be removed in a future release. Use server_resp_line instead. If authentication with the real-server is successful then send the servers +OK line to the client, instead of generating one.</dd> 
<dt><b>-o, --server_resp_line:</b></dt> 
<dd>If authentication with the real-server is successful then send the servers response line to the client, instead of generating one.</dd> 
<dt><b>-P, --protocol PROTOCOL:</b></dt> 
<dd>Protocol to use. <br/> (default &quot;POP3&quot;) available protocols: &quot;POP3, POP3S, IMAP4, IMAP4S&quot;</dd> 
<dt><b>-p, --outgoing_port PORT:</b></dt> 
<dd>Default real-server port. <br/> See listen_port for defaults.</dd> 
<dt><b>-s, --outgoing_server SERVER[,SERVER...]:</b></dt> 
<dd>Define a server to use if a user is not in the popmap. Format is servername|ip_address[:portname|portnumber]. Multiple servers may be delimited by a ','. If multiple servers are specified then they are used in a round robin fashion. <br/> (default &quot;&quot;)</dd> 
<dt><b>--pid_file FILENAME:</b></dt> 
<dd>Path for pidfile. Must be a full path starting with a '/'. To allow perdition to remove the pid file after the owner of the perdition process is changed to a non-root user, it is advised to specify a pid file in a subdirectory of the system var state directory (usually /var/run). This subdirectory should be unique to this perdition invocation and will be created and have its owner and permissions set to allow perdition to subsequently removed the pid file. <br/> Empty for no pid file. Not used in inetd mode. <br/> (default &lt;var_state_dir&gt;/&lt;basename&gt;/&lt;basename&gt;.pid)</dd> 
<dt><b>--pop_capability STRING:</b></dt> 
<dd>Capabilities for POP3 and POP3S <p>The capabilities should be delimited by a '.' spaces. Up until perdition 1.18 the delimiter was two spaces, &quot; &quot;. This is now deprecated and it is not valid to mix delimiters.</p> <p>The default capability is &quot;UIDL.USER&quot;.</p> <p>If perdition is running with ssl_mode includes to ssl_listen then the capability STLS will be appended to the list of capabilities if it is not already present. Similarly this capability will be removed from the list of capabilities it is present and perdition is not running with an ssl_mode that includes to ssl_listen.</p> </dd> 
<dt><b>-S, --strip_domain STATE[,STATE]:</b></dt> 
<dd>Allow USER of the from user&lt;delimiter&gt;domain where &lt;delimiter&gt;domain will be striped off in given state(s).See add_domain for a description of the states.</dd> 
<dt><b>-t, --timeout SECONDS:</b></dt> 
<dd>Idle timeout for post-authentication phase. Zero for infinite timeout. <br/> (default 1800)</dd> 
<dt><b>--tcp_keepalive:</b></dt> 
<dd>Turn on TCP Keep-Alive (see RFC 1122). This will turn on TCP Keep-Alive for both incoming connections from clients as well as connections made to the real POP3, IMAP4 or managesieve server. <br/> (default is disabled)</dd> 
<dt><b>-u, --username USERNAME:</b></dt> 
<dd>User to run as. <br/> (default &quot;nobody&quot;)</dd> 
<dt><b>-U, --username_from_database:</b></dt> 
<dd>If the servername in the popmap specified in the form: user&lt;delimiter&gt;domain then use the username given by the servername. If a servername is given in this form then the domain will be used as the server to connect to, regardless of this option.</dd> 
<dt><b>-q, --quiet:</b></dt> 
<dd>Only log errors. Overridden by debug</dd> 
<dt><b>--query_key FORMAT[,FORMAT...]:</b></dt> 
<dd>Instead of using the username as supplied by the end user, possibly modified by strip_domain, use the formats specified. The formats will be used in order to query the popmap. The result from the first successful lookup will be used. The format is comprised of a string of characters, delimited by ','. The following escape codes are valid: <p>\U: Long Username, the entire string supplied by <br/> the end user, less any effects of <br/> --strip_domain. <br/> \u: Short Username, the portion Long Username <br/> before the domain delimiter. <br/> \D: Domain Delimiter, as specified by <br/> --domain_delimiter <br/> \d: Domain the portion Long Username after the <br/> domain delimiter. <br/> \i: Source IP address of the connection <br/> \I: Destination IP address of the connection <br/> \p: Source port of the connection <br/> \P: Destination port of the connection <br/> \\: Literal \</p> <p>As a ',' is the delimiter between formats, it cannot appear within a format. All other characters other than the escape codes above, and ',' are treated as literals.</p> <p>Examples</p> <p>Use the supplied username, the default behaviour <br/> \U</p> <p>Use the user portion of the supplied username, if this doesn't work try the domain portion of the supplied username preceded by the domain delimiter <br/> \u,\D\d</p> <p>Use the destination IP address <br/> \I</p> <p>Escape codes interspersed with literals <br/> \u\da_domain,\da_domain</p> </dd>
</dl>
<p>The options below relate to SSL/TLS support. They are not available if perdition is compiled without SSL support.</p>
<dl> 
<dt><b>--ssl_mode MODE:</b></dt> 
<dd>Use SSL and or TLS for the listening and/or outgoing connections. A comma delimited list of: none, ssl_listen, ssl_outgoing, ssl_all, tls_listen, tls_outgoing, tls_all, tls_listen_force, tls_outgoing_force, tls_all_force. TLS is defined in RFC 2595. <br/> (default &quot;(null)&quot;) <p><b>none:</b> Do not use SSL or TLS for any connections. This is the same as providing no option, the default.</p> <p><b>ssl_listen:</b> When listening for incoming connections they will be treated as SSL connections.</p> <p><b>ssl_outgoing:</b> Use SSL to connect to real pop/imap servers.</p> <p><b>ssl_all:</b> Short-Hand for ssl_listen,ssl_outgoing.</p> <p><b>tls_listen:</b> When listening for incoming connections they will be treated as TLS connections.</p> <p><b>tls_outgoing:</b> Use TLS to connect to real pop/imap servers.</p> <p><b>tls_all:</b> Short-Hand for tls_listen,tls_outgoing.</p> <p><b>tls_listen_force:</b> Do not accept plain text authentication. In IMAP4 and IMAP4S mode, the LOGINDISABLED capability until TLS has been initialised by the client issuing a STARTTLS. In all modes mode plain-text authentication is ignored. Also sets tls_listen.</p> <p><b>tls_outgoing_force:</b> Do not send authentication information if TLS cannot be negotiated. Also sets tls_outgoing.</p> <p><b>tls_all_force:</b> Short-Hand for tls_listen_force,tls_outgoing_force.</p> </dd> 
<dt><b>--ssl_ca_chain_file:</b></dt> 
<dd>Sets the optional all-in-one file where you can assemble the certificates of Certification Authorities (CA) which form the certificate chain of the server certificate. This starts with the issuing CA certificate of the &quot;ssl_cert_file&quot; certificate and can range up to the root CA certificate. Such a file is simply the concatenation of the various PEM-encoded CA Certificate files, usually in certificate chain order. Overrides ssl_ca_file and ssl_ca_path. <br/> (default NULL, no CA certificate will be used)</dd> 
<dt><b>--ssl_ca_file FILENAME:</b></dt> 
<dd>Certificate Authorities to use when verifying certificates of real servers. Used for SSL or TLS outgoing connections. When building the Certificate Authorities chain, ssl_ca_file is used first, if set, and then ssl_ca_path, if set. See <a href="/docs/linux/man/3-ssl_ctx_load_verify_locations/">SSL_CTX_load_verify_locations</a>(3) for format details. <br/> (default &quot;/etc/perdition/perdition.ca.pem&quot;)</dd> 
<dt><b>--ssl_ca_path PATHNAME:</b></dt> 
<dd>Certificate Authorities to use when verifying certificates of real servers. Used for SSL or TLS outgoing connections. &quot;openssh c_rehash&quot; should be run in this directory when new certificates are added. When building the Certificate Authorities chain, ssl_ca_file is used first, if set, and then ssl_ca_path, if set. See <a href="/docs/linux/man/3-ssl_ctx_load_verify_locations/">SSL_CTX_load_verify_locations</a>(3) for details. <br/> (default &quot;/etc/perdition/perdition.ca/&quot;)</dd> 
<dt><b>--ssl_ca_accept_self_signed:</b></dt> 
<dd>Accept self-signed certificate authorities.</dd> 
<dt><b>--ssl_cert_file FILENAME:</b></dt> 
<dd>Certificate to use when listening for SSL or TLS connections. Should be in PEM format. <br/> (default &quot;/etc/perdition/perdition.crt.pem&quot;)</dd> 
<dt><b>--ssl_dh_params_file FILENAME:</b></dt> 
<dd>Diffie-Hellman parameters to use when offering EDH ciphersuites to clients. Should be in PEM format. <br/> (default: look for DH parameters in ssl_cert_file)</dd> 
<dt><b>--ssl_cert_accept_self_signed:</b></dt> 
<dd>Accept self-signed certificates. Used for SSL or TLS outgoing connections.</dd> 
<dt><b>--ssl_cert_accept_expired:</b></dt> 
<dd>Accept expired certificates. This includes server certificates and certificate authority certificates. Used for SSL or TLS outgoing connections.</dd> 
<dt><b>--ssl_cert_accept_not_yet_valid:</b></dt> 
<dd>Accept certificates that are not yet valid. This includes server certificates and certificate authority certificates. Used for SSL or TLS outgoing connections.</dd> 
<dt><b>--ssl_cert_verify_depth DEPTH:</b></dt> 
<dd>Chain Depth to recurse to when verifying certificates. Used for SSL or TLS outgoing connections. <br/> (default 9)</dd> 
<dt><b>--ssl_key_file FILENAME:</b></dt> 
<dd>Public key to use when listening for SSL or TLS connections. Should be in PEM format. <br/> (default &quot;/etc/perdition/perdition.key.pem&quot;)</dd> 
<dt><b>--ssl_listen_ciphers STRING:</b></dt> 
<dd>Cipher list when listening for SSL or TLS connections as per ciphers(1). If empty (&quot;&quot;) then openssl's default will be used. <br/> (default &quot;&quot;)</dd> 
<dt><b>--ssl_outgoing_ciphers STRING:</b></dt> 
<dd>Cipher list when making outgoing SSL or TLS connections as per ciphers(1). If empty (&quot;&quot;) then openssl's default will be used. <br/> (default &quot;&quot;)</dd> 
<dt><b>--ssl_no_cert_verify:</b></dt> 
<dd>Don't cryptographically verify the certificates. Used for SSL or TLS outgoing connections.</dd> 
<dt><b>--ssl_no_client_cert_verify:</b></dt> 
<dd>Don't cryptographically verify the end-user's certificate. Used for SSL or TLS outgoing connections.</dd> 
<dt><b>--ssl_no_cn_verify:</b></dt> 
<dd>Don't verify the real-server's common name with the name used. to connect to the server. Used for SSL or TLS outgoing connections.</dd> 
<dt><b>--ssl_passphrase_fd N:</b></dt> 
<dd>File descriptor to read the passphrase for the certificate from. Only the first line will be read. Only one of ssl_passphrase_fd and ssl_passphrase_file may be specified. (default 0)</dd> 
<dt><b>--ssl_passphrase_file FILENAME:</b></dt> 
<dd>File to read the passphrase for the certificate from. Only the first line will be read. Only one of ssl_passphrase_fd and ssl_passphrase_file may be specified. (default NULL, no file)</dd> 
<dt><b>--ssl_listen_ciphers STRING:</b></dt> 
<dd>Cipher list when listening for SSL or TLS connections as per ciphers(1). If empty (&quot;&quot;) then openssl's default will be used. <br/> (default &quot;&quot;)</dd> 
<dt><b>--ssl_outgoing_ciphers STRING:</b></dt> 
<dd>Cipher list when making outgoing SSL or TLS connections as per ciphers(1). If empty (&quot;&quot;) then openssl's default will be used. <br/> (default &quot;&quot;)</dd> 
<dt><b>--ssl_no_cert_verify:</b></dt> 
<dd>Don't cryptographically verify the certificates. Used for SSL or TLS outgoing connections.</dd> 
<dt><b>--ssl_no_client_cert_verify:</b></dt> 
<dd>Don't cryptographically verify the end-user's certificate. Used for SSL or TLS outgoing connections.</dd> 
<dt><b>--ssl_no_cn_verify:</b></dt> 
<dd>Don't verify the real-server's common name with the name used. to connect to the server. Used for SSL or TLS outgoing connections.</dd> 
<dt><b>--ssl_passphrase_fd N:</b></dt> 
<dd>File descriptor to read the passphrase for the certificate from. Only the first line will be read. Only one of ssl_passphrase_fd and ssl_passphrase_file may be specified. (default 0)</dd> 
<dt><b>--ssl_listen_min_proto_version PROTOCOL_VERSIONS:</b></dt> 
<dd>Minimum permited SSL/TLS protocol version when accepting incomming connections. May not be empty (&quot;&quot;). <p>The valid protocol versions are sslv3, tlsv1, tlsv1.1 and tlsv1.2.</p> <p>(default &quot;tlsv1&quot;)</p> </dd> 
<dt><b>--ssl_outgoing_min_proto_version PROTOCOL_VERSIONS:</b></dt> 
<dd>Minimum permited SSL/TLS protocol version when making outgoing connections. May not be empty (&quot;&quot;). <p>The valid protocol versions are sslv3, tlsv1, tlsv1.1 and tlsv1.2.</p> <p>(default &quot;tlsv1&quot;)</p> </dd> 
<dt><b>--ssl_listen_max_proto_version PROTOCOL_VERSIONS:</b></dt> 
<dd>Maximum permited SSL/TLS protocol version when accepting incommaxg connections. If empty (&quot;&quot;) then openssl's default will be used. <p>The valid protocol versions are sslv3, tlsv1, tlsv1.1 and tlsv1.2.</p> <p>(default &quot;&quot;)</p> </dd> 
<dt><b>--ssl_outgoing_max_proto_version PROTOCOL_VERSIONS:</b></dt> 
<dd>Maximum permited SSL/TLS protocol version when making outgoing connections. If empty (&quot;&quot;) then openssl's default will be used. <p>The valid protocol versions are sslv3, tlsv1, tlsv1.1 and tlsv1.2.</p> <p>(default &quot;&quot;)</p> </dd> 
<dt><b>--ssl_listen_compression:</b></dt> 
<dd>Allow SSL/TLS compression when accepting incoming connections.</dd> 
<dt><b>--ssl_outgoing_compression:</b></dt> 
<dd>Allow SSL/TLS compression when making outgoing connections.</dd> 
<dt><b>--ssl_no_cipher_server_preference:</b></dt> 
<dd>Disable SSL/TLS cipher server preference when accepting incoming connections.</dd> 
<dt>Notes:</dt> 
<dd>Default value for binary flags is off. <br/> If a string argument is empty (&quot;&quot;) then the option will not be used unless noted otherwise. <br/> The defaults given refer to the values if perdition is compiled with --sysconfdir=/etc as it would for many binary distributions. For the actual defaults of a given perdition binary run &quot;perdition --help&quot;</dd>
</dl> <h2>USER DATABASE (POPMAP)</h2>
<p>For information on mechanisms for resolving users to a host and port and information on the -M|--map_library and -m|--map_library_opt flags, please see <b>perditiondb</b>(5).</p>
<p>Note that by specifying an map library no map lookups will occur and all connections will use the -s|--outgoing_server. In this way perdition can be configured as a &quot;pure proxy&quot;.</p> <h2>STAND-ALONE MODE</h2>
<p>Normally perdition will bind to a port, and listen for connections. The default port is 110 in POP3 mode and 143 in IMAP4 mode, an alternate port can be specified with the -l|--listen_port command line option. In this mode perdition will fork to manage clients.</p>
<p><b>Stand-Alone Mode: Debian and RPM Installation</b></p>
<p>In the Debian and RPM distributions perdition can be started and stopped in stand-alone mode using:</p>
<p>/etc/init.d/perdition start <br/> /etc/init.d/perdition stop</p>
<p>Editing /etc/sysconfig/perdition (RPM) or /etc/default/perdition (Debian) allows control of whether perdition will be started in POP3 mode, IMAP4 mode or both (or neither).</p>
<p>The syntax for this file is:</p>

<pre>RUN_PERDITION=[yes|no]
FLAGS=&quot;flags&quot;
POP3=[yes|no]
POP3_FLAGS=&quot;flags&quot;
POP3S=[yes|no]
POP3S_FLAGS=&quot;flags&quot;
IMAP4=[yes|no]
IMAP4_FLAGS=&quot;flags&quot;
IMAP4S=[yes|no]
IMAP4S_FLAGS=&quot;flags&quot;</pre>
<p>The file is sourced into the init script so normal bash syntax applies. Blank lines are ignored, as is anything after a # on a line.</p>
<p>e.g.</p>

<pre>RUN_PERDITION=yes
POP3=on
POP3_FLAGS=&quot;--ssl_mode tls_listen&quot;
POP3S=on
IMAP4_FLAGS=&quot;--ssl_mode tls_listen&quot;
IMAP4=on
POP3S_FLAGS=&quot;--ssl_mode ssl_listen -p 110&quot;
IMAP4S=on
IMAP4S_FLAGS=&quot;--ssl_mode ssl_listen -p 143&quot;</pre> <h2>INETD MODE</h2>
<p>Perdition can be used in conjunction with inetd. This enables perdition to benefit from tcpd where access can be controlled to some extent using /etc/hosts.allow and /etc/hosts.deny. Sample /etc/inetd.conf entries follow:</p>
<p>pop3 stream tcp nowait root /usr/sbin/tcpd /usr/sbin/perdition.pop3 -i <br/> pop3s stream tcp nowait root /usr/sbin/tcpd /usr/sbin/perdition.pop3s -i <br/> imap2 stream tcp nowait root /usr/sbin/tcpd /usr/sbin/perdition.imap4 -i <br/> imaps stream tcp nowait root /usr/sbin/tcpd /usr/sbin/perdition.imap4s -i</p>
<p>inetd should then be restarted</p> <h2>LOCAL AUTHENTICATION</h2>
<p>If perdition has been compiled against libpam, it may be set up to authenticate the user locally once the USER and PASS commands are entered by specifying the -a|--authenticate_in option on the command line. This authentication happens before the connection to the foreign server is made and must succeed for a connection to the foreign server to be made.</p>
<p>This authentication uses PAM and a sample pam configuration file for perdition can be found in etc/pam.d/perdition in the source tree. This should be dropped into /etc/pam.d.</p> <h2>DOMAIN DELIMITER</h2>
<p>A multi character domain delimiter can be set using the -d|--domain delimiter option. This sets the delimiter used in conjunction with the -S|--strip_domain and -c|--client_server_specification options.</p> <h2>USER PORT SPECIFICATION</h2>
<p>If perdition is invoked with the -c|--client_server_specification flag then the user may optionally specify the server and port that perdition should connect to for the client using the syntax user&lt;delimiter&gt;host[:port].</p>
<p>Example:</p>
<pre>IMAP4
0 login henry@that.host:143
POP3
user james@other.host</pre> <h2>IDLE TIMEOUTS</h2>
<p>Perdition allows two idle timeouts to be configured. --authentication_timeout is used before the user has been successfully authenticated with the back-end server. And after that --timeout is used.</p>
<p>The default value for both timeouts is is 1800. A timeout value of 0 means that the timeouts are disabled and clients and back-end servers can idle indefinitely, though in practice a TCP timeout will be in effect.</p> <h2>LOOP DETECTION</h2>
<p>The greeting that perdition displays when accepting an incoming connection is &quot;+OK POP3 Ready &lt;hostname&gt;&quot; or &quot;* OK IMAP4 Ready &lt;hostname&gt;&quot; in POP3 and IMAP4 modes respectively. If when perdition connects to the back-end server the greeting string matches the greeting string of the perdition process making the connection then it is assumed that perdition is connecting to itself and a &quot;Re-Authentication Failure&quot; is returned to the client.</p> <h2>CONFIGURATION FILE</h2>
<p>The format of a line of the configuration file is:</p>
<p>&lt;key&gt; &lt;value&gt;</p>
<p>Key is either a short or long option as per perdition -h|--help, without the leading - or --. Blank lines are ignored, as is anything including and after a # (hash) on a line. If a \ precedes a new line then the lines will be concatenated. IF a \ precedes any other character, including a # (hash) it will be treated as a literal. Anything inside single quotes (') will be treated as a literal. Anything other than a (') inside double quotes (&quot;) will be treated as a literal. Whitespace in keys must be escaped or quoted. Whitespace in values need not be escaped or quoted.</p>
<p>Options that do not make sense in the configuration file such as h|help and f|config_file are ignored. Options specified on the command line override the options in this file.</p>
<p>Example configuration File.</p>
<pre># perdition.conf
l           110             #Short option used as key
group       mail            #Long option used as key
a                           #Option with no argument</pre> <h2>POP BEFORE SMTP</h2>
<p>Perdition supports POP before SMTP in both POP3 and IMAP4 mode by logging having logging the following messages:</p>
<p>When a user connects:</p>
<p>Connect: &lt;from_to&gt; [inetd_pid=&lt;pid&gt;]</p>
<p>When a user is authenticated</p>
<p>Auth: &lt;from_to&gt; client-secure=SECURE_STATUS authorisation_id=&quot;&lt;authorisation_id&gt;&quot; authentication_id=&quot;&lt;authentication_id&gt;&quot; password=&quot;&lt;password&gt;&quot; server=&quot;&lt;servername&gt;:&lt;port&gt;&quot; protocol=&lt;protocol&gt; server-secure=SECURE_STATUS status=failed...|ok</p>
<p>When a user disconnects</p>
<p>Close: &lt;from_to&gt; authorisation_id=&quot;&lt;authorisation_id&gt;&quot; authentication_id=&quot;&lt;authentication_id&gt;&quot; received=&lt;bytes&gt; sent=&lt;bytes&gt;</p>

<p>Where:</p>
<p><b>from_to</b> is &lt;src_ip_address&gt;:&lt;src_port&gt;-&gt;&lt;dest_ip_address&gt;:&lt;dest_port&gt;</p>

<p><b>SECURE_STATUS is one of:</b></p>

<p><b>ssl:</b> Uses SSL/TLS from the beginning of the connection. That is, IMAPS or POP3S.</p>

<p><b>starttls:</b> A STARTTLS or STLS command has been issued and SSL/TLS was subsequently negotiated.</p>
<p>Note that if the message is logged before SSL/TLS negotiation completed then the status will be plaintext. Even if the connection would have used starttls if successful. For example, if connecting to the real-server fails.</p>

<p><b>plaintext:</b> SSL/TLS is not in use.</p>
 <h2>LOGGING</h2>
<p>By default, logs are logged via syslog using the facility mail. You should inspect /etc/syslog.conf to find where these logs are written. Under Debian these logs will be written to /var/log/mail.log, under Red Hat 7.x these logs will be written to /var/log/maillog, under Solaris 8 these logs will be written to /var/log/syslog. Normally each session will have two perdition log entries. Logs are prepended, depending on syslog with the date, host, and perdition[&lt;pid&gt;]: .</p>
<p>Fatal errors are also logged with a priority of err. In stand-alone mode the startup parameters are logged on initialisation. If the -d|--debug command line option or configuration file directive is used then startup parameters are logged regardless of other configuration directives and in both stand-alone and identd mode additional debugging messages are logged with a priority of debug. As the flag implies, this is useful for debugging but is probably too verbose for production systems. If the -q|--quiet command line option or configuration file directive is used, only errors will be logged. This is overridden by -d|--debug.</p> <h2>SSL/TLS Support</h2>
<p>Perdition supports using SSLv2 and SSLv3 to encrypt sessions between end users and perdition and sessions between perdition and real servers. SSL may be used for either, both or none of these classes of connections.</p>
<p>The public key and certificate files should be in PEM format. As a quick guide, the files may be generated using openssl with the following command:</p>
<pre>openssl req -new -x509 -nodes \
  -out perdition.crt.pem -keyout perdition.key.pem -days 365</pre> <h2>Mixed-mode configurations</h2>
<p>Perdition can be used in a mixed-mode where the end-users connect to perdition using SSL and then perdition connects to the real-servers using palin-text. Or vice versa. This is achieved using --ssl_mode and at least one of -l|--listen_port and -p|--outgoing_port. When running this kind of configuration -P|--protocol values of IMAP and IMAPS are equivalent and likewise POP3 and POP3S are equivalent.</p>
<p>For example, to accept connections from end-users using POP3S on port 995 (the default POP3S port) and communicate with the real-servers using POP3 on port 110 (the default POP3 port) the following are equivalent.</p>
<p>--ssl_mode=ssl_listen --protocol=POP3S --outgoing_port=110</p>
<p>and</p>
<p>--ssl_mode=ssl_listen --protocol=POP3 --incoming_port=995</p>
<p>Perdition is not able to listen for connections from end-users using POP3/POP3S and communicate with real-servers using IMAP4/IMAP4S or vice-versa.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/perdition/perdition.conf</dt> 

</dl> <h2>SEE ALSO</h2>
<p>perditiondb(5), <a href="/docs/linux/man/8-inetd/">inetd</a>(8), syslog.conf(5), syslogd(8)</p> <h2>AUTHORS</h2>
<p><b>Lead</b> <br/> Horms &lt;horms@verge.net.au&gt;</p>
<p><b>Perditiondb Library Authors</b> <br/> Frederic Delchambre &lt;dedel@freegates.be&gt; (MySQL) <br/> Chris Stratford: &lt;chriss@uk.uu.net&gt; (LDAP and Berkeley DB) <br/> Nathan Neulinger &lt;nneul@umr.edu&gt; (NIS)</p>
<p><b>Contributing Authors</b> <br/> Daniel Roesen &lt;droesen@entire-systems.com&gt; <br/> Clinton Work &lt;work@scripty.com&gt; <br/> Youri &lt;ya@linkline.be&gt; <br/> Jeremy Nelson &lt;jnelson@optusnet.com.au&gt; <br/> Wim Bonis &lt;bonis@solution-service.de&gt; <br/> Arvid Requate &lt;arvid@Team.OWL-Online.DE&gt; <br/> Mikolaj J. Habryn &lt;dichro@rcpt.to&gt; <br/> Ronny Cook &lt;ronny@asiaonline.net&gt; <br/> Geoff Mitchell &lt;g.mitchell@videonetworks.com&gt; <br/> Willi Langenberger &lt;wlang@wu-wien.ac.at&gt; <br/> Matt Prigge &lt;mprigge@pobox.com&gt; <br/> Wolfgang Breyha &lt;wolfgang.breyha@uta.at&gt;</p>
