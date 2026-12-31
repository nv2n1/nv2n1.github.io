---

title: "myproxy-init(1)"
name: "myproxy-init"
section: "1"
letter: "m"
url: "/docs/linux/man/1-myproxy-init/"
description: "myproxy-init – store a credential for later retrieval"
---

<p>myproxy-init – store a credential for later retrieval</p> <h2>SYNOPSIS</h2>
<pre><code>myproxy-init [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>myproxy-init</b> command uploads a credential to a <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) for later retrieval. In the default mode, the command first prompts for the user's Grid pass phrase (if needed), which is used to create a proxy credential. The command then prompts for a MyProxy pass phrase, which will be required to later retrieve the credential. The MyProxy pass phrase must be entered a second time for confirmation. A credential with a lifetime of one week (by default) is then delegated to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) and stored with the given MyProxy pass phrase. Proxy credentials with default lifetime of 12 hours can then be retrieved by <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1) using the MyProxy passphrase. The default behavior can be overridden by options specified below.</p>
<p>The <b>myproxy-init</b> command can also upload a credential to a <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) to support credential renewal. Renewal allows a trusted service (for example, a batch job scheduler) to obtain a new credential for a user before the existing credential it has for that user expires. The <b>-R</b> argument to <b>myproxy-init</b> configures the credential for renewal by the specified service. Renewal requires two authentications. The renewing service must authenticate with its own credentials, matching the distinquished name specified by the <b>-R</b> argument, and must also authenticate with an existing credential that matches the distinguished name of the stored credential, to retrieve a new credential.</p>
<p>A credential may be used either for retrieval or renewal but not both. If both are desired, upload a different credential for each use, with a different name using the <b>-k</b> option.</p>
<p>The hostname where the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) is running must be specified by either defining the <b>MYPROXY_SERVER</b> environment variable or the <b>-s</b> option.</p>
<p>By default, <b>myproxy-init</b> will create a proxy credential from the user's end-entity credentials at <i>~/.globus/usercert.pem</i> and <i>~/.globus/userkey.pem</i> to delegate to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8). To specify an alternate location for the source certificate and key to delegate, use the <b>X509_USER_CERT</b> and <b>X509_USER_KEY</b> environment variables. To use a proxy credential as the source of the delegation, set both environment variables to the location of the proxy credential. To delegate a &quot;legacy globus proxy&quot;, set the <b>GT_PROXY_MODE</b> environment variable to &quot;old&quot;. To delegate an &quot;RFC 3820 compliant proxy&quot;, set the <b>GT_PROXY_MODE</b> environment variable to &quot;rfc&quot;.</p> <h2>OPTIONS</h2>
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
<dd>Specifies the MyProxy account under which the credential should be stored. By default, the command uses the value of the <b>LOGNAME</b> environment variable. Use this option to specify a different account username on the MyProxy server. The MyProxy username need not correspond to a real Unix username.</dd> 
<dt><b>-c</b><i> hours, </i><b>--cred_lifetime</b><i> hours</i></dt> 
<dd>Specifies the lifetime of the credential stored on the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) in hours. Specify <i>0</i> for the maximum possible lifetime, i.e., the lifetime of the original credential. Default: 1 week (168 hours)</dd> 
<dt><b>-t</b><i> hours, </i><b>--proxy_lifetime</b><i> hours</i></dt> 
<dd>Specifies the maximum lifetime of credentials retrieved from the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) using the stored credential. Default: 12 hours</dd> 
<dt><b>-C</b><i> filename, </i><b>--certfile</b><i> filename</i></dt> 
<dd>Specifies the filename of the source certificate.</dd> 
<dt><b>-y</b><i> filename, </i><b>--keyfile</b><i> filename</i></dt> 
<dd>Specifies the filename of the source private key.</dd> 
<dt><b>-d, --dn_as_username</b></dt> 
<dd>Use the certificate subject (DN) as the default username, instead of the <b>LOGNAME</b> environment variable.</dd> 
<dt><b>-a, --allow_anonymous_retrievers</b></dt> 
<dd>Allow credentials to be retrieved with just pass phrase authentication. By default, only entities with credentials that match the <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5) default retriever policy may retrieve credentials. This option allows entities without existing credentials to retrieve a credential using pass phrase authentication by including &quot;anonymous&quot; in the set of allowed retrievers. The <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5) server-wide policy must also allow &quot;anonymous&quot; clients for this option to have an effect.</dd> 
<dt><b>-A, --allow_anonymous_renewers</b></dt> 
<dd>Allow credentials to be renewed by any client. Any client with a valid credential with a subject name that matches the stored credential may retrieve a new credential from the MyProxy repository if this option is given. Since this effectively defeats the purpose of proxy credential lifetimes, it is not recommended. It is included only for sake of completeness.</dd> 
<dt><b>-r</b><i> name, </i><b>--retrievable_by</b><i> name</i></dt> 
<dd>Allow the specified entity to retrieve credentials. See <b>-x</b> and <b>-X</b> options for controlling name matching behavior.</dd> 
<dt><b>-R</b><i> name, </i><b>--renewable_by</b><i> name</i></dt> 
<dd>Allow the specified entity to renew credentials. See <b>-x</b> and <b>-X</b> options for controlling name matching behavior. This option implies <b>-n</b> since passphrase authentication is not used for credential renewal.</dd> 
<dt><b>-Z</b><i> name, </i><b>--retrievable_by_cert</b><i> name</i></dt> 
<dd>Allow the specified entity to retrieve credentials without a passphrase. See <b>-x</b> and <b>-X</b> options for controlling name matching behavior. This option implies <b>-n</b>.</dd> 
<dt><b>-x, --regex_dn_match</b></dt> 
<dd>Specifies that names used with following options <b>-r</b>, <b>-R</b>, and <b>-Z</b> will be matched against the full certificate subject distinguished name (DN) according to <b>REGULAR EXPRESSIONS</b> in <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5).</dd> 
<dt><b>-X, --match_cn_only</b></dt> 
<dd>Specifies that names used with following options <b>-r</b>, <b>-R</b>, and <b>-Z</b> will be matched against the certificate subject common name (CN) according to <b>REGULAR EXPRESSIONS</b> in <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5). For example, if an argument of <b>-r</b> &quot;Jim Basney&quot; is specified, then the resulting policy will be &quot;*/CN=Jim Basney&quot;. This is the default behavior.</dd> 
<dt><b>-k</b><i> name, </i><b>--credname</b><i> name</i></dt> 
<dd>Specifies the credential name.</dd> 
<dt><b>-K</b><i> description, </i><b>--creddesc</b><i> description</i></dt> 
<dd>Specifies credential description.</dd> 
<dt><b>-S, --stdin_pass</b></dt> 
<dd>By default, the command prompts for a passphrase and reads the passphrase from the active tty. When running the command non-interactively, there may be no associated tty. Specifying this option tells the command to read passphrases from standard input without prompts or confirmation.</dd> 
<dt><b>-L, --local_proxy</b></dt> 
<dd>In addition to storing a proxy credential on the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) with lifetime set by <b>--cred_lifetime</b> (default 1 week), create a local proxy credential with lifetime set by <b>--proxy_lifetime</b> (default 12 hours).</dd> 
<dt><b>-n, --no_passphrase</b></dt> 
<dd>Don't prompt for a credential passphrase. Store credentials without a credential passphrase, to be protected by other methods, such as PAM, SASL, or certificate-based authentication. This option is implied by <b>-R</b> since passphrase authentication is not used for credential renewal. Note that the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) always requires some type of authentication for retrieving credentials, so if you store a credential with no passphrase and other authentication methods are not configured, the credential will not be accessible.</dd> 
<dt><b>-m</b><i> voms, </i><b>--voms</b><i> voms</i></dt> 
<dd>Add VOMS attributes to the credential by running <b>voms-proxy-init</b> on the client-side before storing the credential on the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8). The VOMS VO name must be provided, as required by <b>voms-proxy-init -voms</b>. The <b>voms-proxy-init</b> command must be installed and configured to use this option. For example, the <b>VOMS_USERCONF</b> environment variable may need to be set for <b>voms-proxy-init</b> to run correctly.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 on success, &gt;0 on error</p> <h2>FILES</h2>
<dl> 
<dt><i>~/.globus/usercert.pem</i></dt> 
<dd>Default location of the certificate from which the proxy credential is created. Set the <b>X509_USER_CERT</b> environment variable to override.</dd> 
<dt><i>~/.globus/userkey.pem</i></dt> 
<dd>Default location of the private key from which the proxy credential is created. Set the <b>X509_USER_KEY</b> environment variable to override.</dd> 
<dt><i>/tmp/myproxy-proxy.&lt;uid&gt;.&lt;pid&gt;</i></dt> 
<dd>Location of the temporary proxy credential that is delegated to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8). It is removed after the delegation is completed.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GLOBUS_GSSAPI_NAME_COMPATIBILITY</b></dt> 
<dd>This client will, by default, perform a reverse-DNS lookup to determine the FQHN (Fully Qualified Host Name) to use in verifying the identity of the server by checking the FQHN against the CN in server's certificate. Setting this variable to <b>STRICT_RFC2818</b> will cause the reverse-DNS lookup to NOT be performed and the user-specified name to be used instead. This variable setting will be ignored if <b>MYPROXY_SERVER_DN</b> (described later) is set.</dd> 
<dt><b>MYPROXY_SERVER</b></dt> 
<dd>Specifies the hostname(s) where the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) is running. Multiple hostnames can be specified in a comma separated list with each hostname optionally followed by a ':' and port number. This environment variable can be used in place of the <b>-s</b> option.</dd> 
<dt><b>MYPROXY_SERVER_PORT</b></dt> 
<dd>Specifies the port where the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) is running. This environment variable can be used in place of the <b>-p</b> option.</dd> 
<dt><b>MYPROXY_SERVER_DN</b></dt> 
<dd>Specifies the distinguished name (DN) of the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8). All MyProxy client programs authenticate the server's identity. By default, MyProxy servers run with host credentials, so the MyProxy client programs expect the server to have a distinguished name with &quot;/CN=host/&lt;fqhn&gt;&quot; or &quot;/CN=myproxy/&lt;fqhn&gt;&quot; or &quot;/CN=&lt;fqhn&gt;&quot; (where &lt;fqhn&gt; is the fully-qualified hostname of the server). If the server is running with some other DN, you can set this environment variable to tell the MyProxy clients to accept the alternative DN. Also see <b>GLOBUS_GSSAPI_NAME_COMPATIBILITY</b> above.</dd> 
<dt><b>X509_USER_CERT</b></dt> 
<dd>Specifies a non-standard location for the certificate from which the proxy credential is created. The location may be the path to an end-entity certificate (ex. <i>~/.globus/usercert.pem</i>) or a proxy (ex. <i>/tmp/x509up_u&lt;uid&gt;</i>).</dd> 
<dt><b>X509_USER_KEY</b></dt> 
<dd>Specifies a non-standard location for the private key from which the proxy credential is created. The location may be the path to an end-entity private key (ex. <i>~/.globus/userkey.pem</i>) or a proxy (ex. <i>/tmp/x509up_u&lt;uid&gt;</i>).</dd> 
<dt><b>X509_CERT_DIR</b></dt> 
<dd>Specifies a non-standard location for the CA certificates directory.</dd> 
<dt><b>GT_PROXY_MODE</b></dt> 
<dd>Set to &quot;old&quot; to store a &quot;legacy globus proxy&quot; in the MyProxy repository. Set to &quot;rfc&quot; to store an &quot;RFC 3820 compliant proxy&quot; in the MyProxy repository.</dd> 
<dt><b>MYPROXY_TCP_PORT_RANGE</b></dt> 
<dd>Specifies a range of valid port numbers in the form &quot;min,max&quot; for the client side of the network connection to the server. By default, the client will bind to any available port. Use this environment variable to restrict the ports used to a range allowed by your firewall. If unset, MyProxy will follow the setting of the <b>GLOBUS_TCP_PORT_RANGE</b> environment variable.</dd> 
<dt><b>MYPROXY_KEYBITS</b></dt> 
<dd>Specifies the size for RSA keys generated by MyProxy. By default, MyProxy generates 2048 bit RSA keys. Set this environment variable to &quot;1024&quot; for 1024 bit RSA keys.</dd>
</dl> <h2>AUTHORS</h2>
<p>See <b>http://grid.ncsa.illinois.edu/myproxy/about</b> for the list of MyProxy authors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-myproxy-change-pass-phrase/">myproxy-change-pass-phrase</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-destroy/">myproxy-destroy</a></b>(1), <b>myproxy-get-trustroots</b>(1), <b><a href="/docs/linux/man/1-myproxy-info/">myproxy-info</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-retrieve/">myproxy-retrieve</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1), <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5), <b><a href="/docs/linux/man/8-myproxy-admin-adduser/">myproxy-admin-adduser</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-change-pass/">myproxy-admin-change-pass</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-query/">myproxy-admin-query</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8)</p>
