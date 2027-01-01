---
title: "myproxy-get-trustroots(1)"
name: "myproxy-get-trustroots"
section: "1"
letter: "m"
url: "/docs/linux/man/1-myproxy-get-trustroots/"
description: "myproxy-get-trustroots – fetch trustroots from a myproxy-server"
---

<p>myproxy-get-trustroots – fetch trustroots from a myproxy-server</p> <h2>SYNOPSIS</h2>
<pre><code>myproxy-get-trustroots [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>myproxy-get-trustroots</b> command retrieves the trusted certificates from the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) and stores them in the location specified by the <b>X509_CERT_DIR</b> environment variable if set or <i>/etc/grid-security/certificates</i> if running as root or <i>~/.globus/certificates</i> if running as non-root.</p>
<p>An example cron job for running <b>myproxy-get-trustroots</b> periodically to keep the <b>X509_CERT_DIR</b> up-to-date is provided at <i>$GLOBUS_LOCATION/share/myproxy/myproxy-get-trustroots.cron</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b, --bootstrap</b></dt> 
<dd>Unless this option is specified, then if the <b>X509_CERT_DIR</b> exists and the CA that signed the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) certificate is not trusted, <b>myproxy-get-trustroots</b> will fail with an error, to protect against man-in-the-middle attacks. If, however, this option is specified, <b>myproxy-get-trustroots</b> will accept the CA to bootstrap trust.</dd> 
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
<dt><b>-q, --quiet</b></dt> 
<dd>Only write output messages on error.</dd>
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
<dt><b>MYPROXY_TCP_PORT_RANGE</b></dt> 
<dd>Specifies a range of valid port numbers in the form &quot;min,max&quot; for the client side of the network connection to the server. By default, the client will bind to any available port. Use this environment variable to restrict the ports used to a range allowed by your firewall. If unset, MyProxy will follow the setting of the <b>GLOBUS_TCP_PORT_RANGE</b> environment variable.</dd> 
<dt><b>X509_USER_CERT</b></dt> 
<dd>Specifies a non-standard location for the certificate to be used for authentication to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8).</dd> 
<dt><b>X509_USER_KEY</b></dt> 
<dd>Specifies a non-standard location for the private key to be used for authentication to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8).</dd> 
<dt><b>X509_USER_PROXY</b></dt> 
<dd>Specifies a non-standard location for the proxy credential to be used for authentication to the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8).</dd> 
<dt><b>X509_CERT_DIR</b></dt> 
<dd>Specifies a non-standard location for the CA certificates directory.</dd>
</dl> <h2>AUTHORS</h2>
<p>See <b>http://grid.ncsa.illinois.edu/myproxy/about</b> for the list of MyProxy authors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-myproxy-change-pass-phrase/">myproxy-change-pass-phrase</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-destroy/">myproxy-destroy</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-info/">myproxy-info</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-retrieve/">myproxy-retrieve</a></b>(1), <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5), <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1), <b><a href="/docs/linux/man/8-myproxy-admin-adduser/">myproxy-admin-adduser</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-change-pass/">myproxy-admin-change-pass</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-query/">myproxy-admin-query</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8)</p>
