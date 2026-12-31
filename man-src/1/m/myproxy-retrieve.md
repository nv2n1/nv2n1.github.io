---

title: "myproxy-retrieve(1)"
name: "myproxy-retrieve"
section: "1"
letter: "m"
url: "/docs/linux/man/1-myproxy-retrieve/"
description: "myproxy-retrieve – retrieve an end-entity credential"
---

<p>myproxy-retrieve – retrieve an end-entity credential</p> <h2>SYNOPSIS</h2>
<pre><code>myproxy-retrieve [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>myproxy-retrieve</b> command retrieves a credential directly from the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) that was previously stored using <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1) or <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1). Unlike <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1), this command transfers the private key in the repository over the network (over a private channel). To obtain a proxy credential, we recommend using <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1) instead.</p>
<p>In the default mode, the command prompts for the pass phrase associated with the credential to be retrieved and stores the retrieved credential in the standard location ( <i>~/.globus/usercert.pem</i> and <i>~/.globus/userkey.pem</i>). You could then run <b>grid-proxy-init</b> to create a proxy credential from the retrieved credentials.</p> <h2>OPTIONS</h2>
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
<dt><b>-c</b><i> filename, </i><b>--certfile</b><i> filename</i></dt> 
<dd>Specifies the filename of where the certificate will be stored.</dd> 
<dt><b>-y</b><i> filename, </i><b>--keyfile</b><i> filename</i></dt> 
<dd>Specifies the filename of where the private key will be stored.</dd> 
<dt><b>-a</b><i> file, </i><b>--authorization</b><i> file</i></dt> 
<dd>Use this option to specify an existing, valid credential that you want to renew. Renewing a credential generally requires two certificate-based authentications. The client authenticates with its identity, using the credential in the standard location or specified by <b>X509_USER_PROXY</b> or <b>X509_USER_CERT</b> and <b>X509_USER_KEY</b> in addition to authenticating with the existing credential, in the location specified by this option, that it wants to renew.</dd> 
<dt><b>-k</b><i> name, </i><b>--credname</b><i> name</i></dt> 
<dd>Specifies the name of the credential that is to be retrieved or renewed.</dd> 
<dt><b>-S, --stdin_pass</b></dt> 
<dd>By default, the command prompts for a passphrase and reads the passphrase from the active tty. When running the command non-interactively, there may be no associated tty. Specifying this option tells the command to read passphrases from standard input without prompts or confirmation.</dd> 
<dt><b>-T, --trustroots</b></dt> 
<dd>Retrieve CA certificates directory from server (if available) to store in the location specified by the <b>X509_CERT_DIR</b> environment variable if set or <i>/etc/grid-security/certificates</i> if running as root or <i>~/.globus/certificates</i> if running as non-root.</dd> 
<dt><b>-n, --no_passphrase</b></dt> 
<dd>Don't prompt for a credential passphrase. Use other methods for authentication, such as Kerberos ticket or X.509 certificate.</dd>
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
<dd>Specifies a non-standard location for the certificate to be used for authentication to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8). Also specifies the location for where the retrieved certificate will be stored unless the <b>-c</b> option is given.</dd> 
<dt><b>X509_USER_KEY</b></dt> 
<dd>Specifies a non-standard location for the private key to be used for authentication to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8). Also specifies the location for where the retrieved private key will be stored unless the <b>-y</b> option is given.</dd> 
<dt><b>X509_USER_PROXY</b></dt> 
<dd>Specifies a non-standard location for the proxy credential to be used for authentication to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8).</dd> 
<dt><b>X509_CERT_DIR</b></dt> 
<dd>Specifies a non-standard location for the CA certificates directory.</dd>
</dl> <h2>AUTHORS</h2>
<p>See <b>http://grid.ncsa.illinois.edu/myproxy/about</b> for the list of MyProxy authors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-myproxy-change-pass-phrase/">myproxy-change-pass-phrase</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-destroy/">myproxy-destroy</a></b>(1), <b>myproxy-get-trustroots</b>(1), <b><a href="/docs/linux/man/1-myproxy-info/">myproxy-info</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1), <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5), <b><a href="/docs/linux/man/8-myproxy-admin-adduser/">myproxy-admin-adduser</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-change-pass/">myproxy-admin-change-pass</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-query/">myproxy-admin-query</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8)</p>
