---
title: "myproxy-server(8)"
name: "myproxy-server"
section: "8"
letter: "m"
url: "/docs/linux/man/8-myproxy-server/"
description: "myproxy-server – store credentials in an online repository"
---

<p>myproxy-server – store credentials in an online repository</p> <h2>SYNOPSIS</h2>
<pre><code>myproxy-server [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>myproxy-server</b> is a server that runs on a trusted, secure host and manages a database of security credentials for use from remote sites. The <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1) program stores credentials with associated policies that specify credential lifetimes and who is authorized to retrieve credentials. The <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5) file sets server-wide policies that are used in conjunction with the policies set by <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1) to control who is authorized to store and retrieve credentials.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-u, --usage</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enables verbose debugging output to the terminal.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Displays version information and exits.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Run the server in debug mode. In this mode, the server will run in the foreground, will accept one connection, write log messages to the terminal while processing the incoming request, and exit after completing one request.</dd> 
<dt><b>-l</b><i> hostname/ipaddr, </i><b>--listen</b><i> hostname/ipaddr</i></dt> 
<dd>Specifies the hostname or IP address that the <b>myproxy-server</b> should listen (bind) to. Default: all interfaces on the localhost</dd> 
<dt><b>-p</b><i> port, </i><b>--port</b><i> port</i></dt> 
<dd>Specifies the TCP port number that the <b>myproxy-server</b> should listen on. Default: 7512</dd> 
<dt><b>-c</b><i> file, </i><b>--config</b><i> file</i></dt> 
<dd>Specifies the location of the <b>myproxy-server</b> configuration file. Default: /etc/myproxy-server.config or $GLOBUS_LOCATION/etc/myproxy-server.config</dd> 
<dt><b>-s</b><i> dir, </i><b>--storage</b><i> dir</i></dt> 
<dd>Specifies the location of the credential storage directory. The directory must be accessible only by the user running the <b>myproxy-server</b> process for security reasons. Default: /var/lib/myproxy or /var/myproxy or $GLOBUS_LOCATION/var/myproxy</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/myproxy-server.config</i></dt> 
<dd>Default location of the server configuration file (see <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5)). If not found, <i>$GLOBUS_LOCATION/etc/myproxy-server.config</i> will be used. An alternate location can be specified by using the <b>-c</b> option.</dd> 
<dt><i>/var/lib/myproxy</i></dt> 
<dd>Default location of the credential storage directory. If not found, <i>/var/myproxy</i> or <i>$GLOBUS_LOCATION/var/myproxy</i> will be used. If none of these directories exist, the myproxy-server will first attempt to create <i>/var/lib/myproxy</i> and if that fails will attempt to create <i>$GLOBUS_LOCATION/var/myproxy</i> and use that. The directory must be accessible only by the user running the <b>myproxy-server</b> process for security reasons. An alternate location can be specified by using the <b>-s</b> option.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GLOBUS_LOCATION</b></dt> 
<dd>Specifies the root of the MyProxy installation, used to find the default location of the <i>myproxy-server.config</i> file and the credential storage directory.</dd> 
<dt><b>LD_LIBRARY_PATH</b></dt> 
<dd>The MyProxy server is typically linked dynamically with Globus security libraries, which must be present in the dynamic linker's search path. This typically requires <i>$GLOBUS_LOCATION/lib</i> to be included in the list in the <b>LD_LIBRARY_PATH</b> environment variable, which is set by the <i>$GLOBUS_LOCATION/libexec/globus-script-initializer</i> script, which should be called from any <b>myproxy-server</b> startup script. Alternatively, to set <b>LD_LIBRARY_PATH</b> appropriately for the Globus libraries in an interactive shell, source <i>$GLOBUS_LOCATION/etc/globus-user-env.sh</i> (for sh shells) or <i>$GLOBUS_LOCATION/etc/globus-user.env.csh</i> (for csh shells).</dd> 
<dt><b>MYPROXY_SERVER_PORT</b></dt> 
<dd>Specifies the port where the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) is running. This environment variable can be used in place of the <b>-p</b> option.</dd> 
<dt><b>X509_USER_CERT</b></dt> 
<dd>Specifies an alternative location for the server's certificate. By default, the server uses <i>/etc/grid-security/hostcert.pem</i> when running as root or <i>~/.globus/usercert.pem</i> when running as non-root.</dd> 
<dt><b>X509_USER_KEY</b></dt> 
<dd>Specifies an alternative location for the server's private key. By default, the server uses <i>/etc/grid-security/hostkey.pem</i> when running as root or <i>~/.globus/userkey.pem</i> when running as non-root.</dd> 
<dt><b>X509_USER_PROXY</b></dt> 
<dd>Specifies an alternative location for the server's certificate and private key (in the same file). Use when running the server with a proxy credential. Note that the proxy will need to be periodically renewed before expiration to allow the <b>myproxy-server</b> to keep functioning. When the <b>myproxy-server</b> runs with a non-host credential, clients must have the <b>MYPROXY_SERVER_DN</b> environment variable set to the distinguished name of the certificate being used by the server.</dd> 
<dt><b>X509_CERT_DIR</b></dt> 
<dd>Specifies a non-standard location for the CA certificates directory.</dd> 
<dt><b>MYPROXY_KEYBITS</b></dt> 
<dd>Specifies the size for RSA keys generated by MyProxy. By default, MyProxy generates 2048 bit RSA keys. Set this environment variable to &quot;1024&quot; for 1024 bit RSA keys.</dd>
</dl> <h2>AUTHORS</h2>
<p>See <b>http://grid.ncsa.illinois.edu/myproxy/about</b> for the list of MyProxy authors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-myproxy-change-pass-phrase/">myproxy-change-pass-phrase</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-destroy/">myproxy-destroy</a></b>(1), <b>myproxy-get-trustroots</b>(1), <b><a href="/docs/linux/man/1-myproxy-info/">myproxy-info</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-retrieve/">myproxy-retrieve</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1), <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5), <b><a href="/docs/linux/man/8-myproxy-admin-adduser/">myproxy-admin-adduser</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-change-pass/">myproxy-admin-change-pass</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-query/">myproxy-admin-query</a></b>(8)</p>
