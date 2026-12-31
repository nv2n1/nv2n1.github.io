---

title: "myproxy-get-delegation(1)"
name: "myproxy-get-delegation"
section: "1"
letter: "m"
url: "/docs/linux/man/1-myproxy-get-delegation/"
description: "myproxy-logon – retrieve a credential"
---

<p>myproxy-logon – retrieve a credential</p> <h2>SYNOPSIS</h2>
<p>myproxy-logon [ options ]</p><p>myproxy-get-delegation [ options ]</p><h2>DESCRIPTION</h2>
<p>The <b>myproxy-logon</b> command retrieves a proxy credential from the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) that was previously stored using <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1) or <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1). It can also be used to retrieve short-lived end entity credentials from a <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) configured to act as a Certificate Authority. In the default mode, the command prompts for the MyProxy pass phrase associated with the credential to be retrieved and stores the retrieved credential in the location specified by the <b>X509_USER_PROXY environment variable</b> or <i>/tmp/x509up_u&lt;uid&gt;</i> if that environment variable is not set.</p>
<p>The <b>myproxy-logon</b> command is also available under the name <b>myproxy-get-delegation</b> for backward compatibility.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-u, --usage</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enables verbose debugging output to the terminal.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Displays version information and exits.</dd> 
<dt><b>-s</b><i> hostname[:port], </i><b>--pshost</b><i> hostname[:port]</i></dt> 
<dd>Specifies the hostname(s) of the myproxy-server(s). Multiple hostnames, each hostname optionally followed by a ':' and port number, may be specified in a comma-separated list. This option is required if the <b>MYPROXY_SERVER</b> environment variable is not defined. If specified, this option overrides the <b>MYPROXY_SERVER</b> environment variable. If a port number is specified with a hostname, it will override the -p option as well as the <b>MYPROXY_SERVER_PORT</b> environment variable for that host.</dd> 
<dt><b>-p</b><i> port, </i><b>--psport</b><i> port</i></dt> 
<dd>Specifies the TCP port number of the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8). Default: 7512</dd> 
<dt><b>-l</b><i> username, </i><b>--username</b><i> username</i></dt> 
<dd>Specifies the MyProxy account under which the credential to retrieve is stored. By default, the command uses the value of the <b>LOGNAME</b> environment variable. Use this option to specify a different account username on the MyProxy server. The MyProxy username need not correspond to a real Unix username.</dd> 
<dt><b>-d, --dn_as_username</b></dt> 
<dd>Use the certificate subject (DN) as the default username, instead of the <b>LOGNAME</b> environment variable. When used with the <b>-a</b> option, the certificate subject of the authorization credential is used. Otherwise, the certificate subject of the default credential is used.</dd> 
<dt><b>-t</b><i> hours, </i><b>--proxy_lifetime</b><i> hours</i></dt> 
<dd>Specifies the lifetime of credentials retrieved from the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) using the stored credential. The resulting lifetime is the shorter of the requested lifetime and the lifetime specified when the credential was stored using <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1). Default: 12 hours</dd> 
<dt><b>-o</b><i> file, </i><b>--out</b><i> file</i></dt> 
<dd>Specifies where the retrieved proxy credential should be stored. If this option is not specified, the proxy credential will be stored in the location specified by the <b>X509_USER_PROXY</b> environment variable or <i>/tmp/x509up_u&lt;uid&gt;</i> if that environment variable is not set. To write the credential to the command's standard output rather than to a file, use <b>-o</b> <b>-</b>.</dd> 
<dt><b>-a</b><i> file, </i><b>--authorization</b><i> file</i></dt> 
<dd>Use this option to specify an existing, valid credential that you want to renew. Renewing a credential generally requires two certificate-based authentications. The client authenticates with its identity, using the credential in the standard location or specified by the <b>X509_USER_PROXY</b> or <b>X509_USER_CERT</b> and <b>X509_USER_KEY</b> environment variables in addition to authenticating with the existing credential, in the location specified by this option, that it wants to renew.</dd> 
<dt><b>-k</b><i> name, </i><b>--credname</b><i> name</i></dt> 
<dd>Specifies the name of the credential that is to be retrieved or renewed.</dd> 
<dt><b>-S, --stdin_pass</b></dt> 
<dd>By default, the command prompts for a passphrase and reads the passphrase from the active tty. When running the command non-interactively, there may be no associated tty. Specifying this option tells the command to read passphrases from standard input without prompts or confirmation.</dd> 
<dt><b>-n, --no_passphrase</b></dt> 
<dd>Don't prompt for a credential passphrase. Use other methods for authentication, such as Kerberos ticket or X.509 certificate. This option is implied by <b>-a</b> since passphrase authentication is not used for credential renewal.</dd> 
<dt><b>-T, --trustroots</b></dt> 
<dd>Retrieve CA certificates directory from server (if available) to store in the location specified by the <b>X509_CERT_DIR</b> environment variable if set or <i>/etc/grid-security/certificates</i> if running as root or <i>~/.globus/certificates</i> if running as non-root.</dd> 
<dt><b>-b, --bootstrap</b></dt> 
<dd>Unless this option is specified, then if the <b>X509_CERT_DIR</b> exists and the CA that signed the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) certificate is not trusted, <b>myproxy-logon</b> will fail with an error, to protect against man-in-the-middle attacks. If, however, this option is specified, <b>myproxy-logon</b> will accept the CA to bootstrap trust. This option implies <b>-T</b>.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Only write output messages on error.</dd> 
<dt><b>-N, --no_credentials</b></dt> 
<dd>Authenticate only. Don't retrieve credentials.</dd> 
<dt><b>-m</b><i> voms, </i><b>--voms</b><i> voms</i></dt> 
<dd>Add VOMS attributes to the credential by running <b>voms-proxy-init</b> on the client-side after retrieving the credential from the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8). The VOMS VO name must be provided, as required by <b>voms-proxy-init -voms</b>. The <b>voms-proxy-init</b> command must also be installed and configured to use this option. For example, the <b>VOMS_USERCONF</b> environment variable may need to be set for <b>voms-proxy-init</b> to run correctly.</dd> 
<dt><b>-Q</b><i> file, </i><b>--certreq</b><i> file</i></dt> 
<dd>Specify the path to a PEM formatted certificate request to use when requesting a certificate from the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8), rather than allowing <b>myproxy-logon</b> to generate the private key and certificate request itself. In this case, <b>myproxy-logon</b> will not output a private key but will only output the signed certificate and (as needed) certificate chain. To read the certificate request from standard input rather than from a file, use <b>-Q</b> <b>-</b>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 on success, &gt;0 on error</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GLOBUS_GSSAPI_NAME_COMPATIBILITY</b></dt> 
<dd>This client will, by default, perform a reverse-DNS lookup to determine the FQHN (Fully Qualified Host Name) to use in verifying the identity of the server by checking the FQHN against the CN in server's certificate. Setting this variable to <b>STRICT_RFC2818</b> will cause the reverse-DNS lookup to NOT be performed and the user-specified name to be used instead. This variable setting will be ignored if <b>MYPROXY_SERVER_DN</b> (described later) is set.</dd> 
<dt><b>MYPROXY_SERVER</b></dt> 
<dd>Specifies the hostname(s) where the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) is running. Multiple hostnames can be specified in a comma separated list with each hostname optionally followed by a ':' and port number. This environment variable can be used in place of the <b>-s</b> option.</dd> 
<dt><b>MYPROXY_SERVER_PORT</b></dt> 
<dd>Specifies the port where the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) is running. This environment variable can be used in place of the <b>-p</b> option.</dd> 
<dt><b>MYPROXY_SERVER_DN</b></dt> 
<dd>Specifies the distinguished name (DN) of the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8). All MyProxy client programs authenticate the server's identity. By default, MyProxy servers run with host credentials, so the MyProxy client programs expect the server to have a distinguished name with &quot;/CN=host/&lt;fqhn&gt;&quot; or &quot;/CN=myproxy/&lt;fqhn&gt;&quot; or &quot;/CN=&lt;fqhn&gt;&quot; (where &lt;fqhn&gt; is the fully-qualified hostname of the server). If the server is running with some other DN, you can set this environment variable to tell the MyProxy clients to accept the alternative DN. Also see <b>GLOBUS_GSSAPI_NAME_COMPATIBILITY</b> above.</dd> 
<dt><b>MYPROXY_TCP_PORT_RANGE</b></dt> 
<dd>Specifies a range of valid port numbers in the form &quot;min,max&quot; for the client side of the network connection to the server. By default, the client will bind to any available port. Use this environment variable to restrict the ports used to a range allowed by your firewall. If unset, MyProxy will follow the setting of the <b>GLOBUS_TCP_PORT_RANGE</b> environment variable.</dd> 
<dt><b>X509_USER_CERT</b></dt> 
<dd>Specifies a non-standard location for the certificate to be used for authentication to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8).</dd> 
<dt><b>X509_USER_KEY</b></dt> 
<dd>Specifies a non-standard location for the private key to be used for authentication to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8).</dd> 
<dt><b>X509_USER_PROXY</b></dt> 
<dd>Specifies a non-standard location for the proxy credential to be used for authentication to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8). Also specifies the output location for the proxy credential to be retrieved from the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) unless the <b>-o</b> option is given.</dd> 
<dt><b>X509_CERT_DIR</b></dt> 
<dd>Specifies a non-standard location for the CA certificates directory.</dd> 
<dt><b>MYPROXY_KEYBITS</b></dt> 
<dd>Specifies the size for RSA keys generated by MyProxy. By default, MyProxy generates 2048 bit RSA keys. Set this environment variable to &quot;1024&quot; for 1024 bit RSA keys.</dd>
</dl> <h2>AUTHORS</h2>
<p>See <b>http://grid.ncsa.illinois.edu/myproxy/about</b> for the list of MyProxy authors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-myproxy-change-pass-phrase/">myproxy-change-pass-phrase</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-destroy/">myproxy-destroy</a></b>(1), <b>myproxy-get-trustroots</b>(1), <b><a href="/docs/linux/man/1-myproxy-info/">myproxy-info</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-retrieve/">myproxy-retrieve</a></b>(1), <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5), <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1), <b><a href="/docs/linux/man/8-myproxy-admin-adduser/">myproxy-admin-adduser</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-change-pass/">myproxy-admin-change-pass</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-query/">myproxy-admin-query</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8)</p>
