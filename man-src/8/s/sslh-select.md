---
title: "sslh-select(8)"
name: "sslh-select"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sslh-select/"
description: "sslh-select – sslh accepts connections on specified ports, and forwards them further based on tests performed on the first data packet sent by the remote client."
---

<pre> sslh - protocol demultiplexer
</pre> <h2>SYNOPSIS</h2>
<pre><code>sslh [-Fconfig file] [-t num] [--transparent] [-p listening address [-p listening address ...] [--tls target address for TLS] [--ssh target address for SSH] [--openvpn target address for OpenVPN] [--http target address for HTTP] [--xmpp target address for XMPP] [--tinc target address for TINC] [--anyprot default target address] [--on-timeout protocol name] [-u username] [-C chroot] [-P pidfile] [-v] [-i] [-V] [-f] [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>sslh</b> accepts connections on specified ports, and forwards them further based on tests performed on the first data packet sent by the remote client.</p>
<p>Probes for HTTP, SSL, SSH, OpenVPN, tinc, XMPP are implemented, and any other protocol that can be tested using a regular expression, can be recognised. A typical use case is to allow serving several services on port 443 (e.g. to connect to ssh from inside a corporate firewall, which almost never block port 443) while still serving HTTPS on that port.</p>
<p>Hence <b>sslh</b> acts as a protocol demultiplexer, or a switchboard. Its name comes from its original function to serve SSH and HTTPS on the same port.</p> <h3>Libwrap support</h3>
<p>One drawback of <b>sslh</b> is that the servers do not see the original IP address of the client anymore, as the connection is forwarded through <b>sslh</b>.</p>
<p>For this reason, <b>sslh</b> can be compiled with <b>libwrap</b> to check accesses defined in <i>/etc/hosts.allow</i> and <i>/etc/hosts.deny</i>. Libwrap services can be defined using the configuration file.</p> <h3>Configuration file</h3>
<p>A configuration file can be supplied to <b>sslh</b>. Command line arguments override file settings. <b>sslh</b> uses <b>libconfig</b> to parse the configuration file, so the general file format is indicated in &lt;http://www.hyperrealm.com/libconfig/libconfig_manual.html&gt;. Please refer to the example configuration file provided with <b>sslh</b> for the specific format (Options have the same names as on the command line, except for the list of listen ports and the list of protocols).</p>
<p>The configuration file makes it possible to specify protocols using regular expressions: a list of regular expressions is given as the <i>regex_patterns</i> parameter, and if the first packet received from the client matches any of these expressions, <b>sslh</b> connects to that protocol.</p> <h3>Probing protocols</h3>
<p>When receiving an incoming connection, <b>sslh</b> will read the first bytes sent by the connecting client. It will then probe for the protocol in the order specified on the command line (or the configuration file). Therefore <b>--anyprot</b> should alway be used last, as it always succeeds and further protocols will never be tried.</p>
<p>If no data is sent by the client, <b>sslh</b> will eventually time out and connect to the protocol specified with <b>--on-timeout</b>, or <i>ssh</i> if none is specified.</p> <h3>Logging</h3>
<p>As a security/authorization program, <b>sslh</b> logs to the LOG_AUTH facility, with priority LOG_INFO for normal connections and LOG_ERR for failures.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b><i>filename</i>, <b>--config</b> <i>filename</i></dt> 
<dd>Uses <i>filename</i> as configuration file. If other command-line options are specified, they will override the configuration file's settings.</dd> 
<dt><b>-t</b> <i>num</i>, <b>--timeout</b> <i>num</i></dt> 
<dd>Timeout before forwarding the connection to the timeout protocol (which should usually be SSH). Default is 2s.</dd> 
<dt><b>--on-timeout</b> <i>protocol name</i></dt> 
<dd>Name of the protocol to connect to after the timeout period is over. Default is to forward to the first specified protocol. It usually makes sense to specify 'ssh' as the timeout protocol, as the SSH specification does not tell who is supposed to speak first and a large number of SSH clients wait for the server to send its banner.</dd> 
<dt><b>--transparent</b></dt> 
<dd>Makes <b>sslh</b> behave as a transparent proxy, i.e. the receiving service sees the original client's IP address. This works on Linux only and involves <b>iptables</b> settings. Refer to the README for more information.</dd> 
<dt><b>-p</b> <i>listening address</i>, <b>--listen</b> <i>listening address</i></dt> 
<dd>Interface and port on which to listen, e.g. <i>foobar:443</i>, where <i>foobar</i> is the name of an interface (typically the IP address on which the Internet connection ends up). <p>This can be specified several times to bind <b>sslh</b> to several addresses.</p> </dd> 
<dt><b>--tls</b> <i>target address</i></dt> 
<dd>Interface and port on which to forward SSL connection, typically <i>localhost:443</i>. <p>Note that you can set <b>sslh</b> to listen on <i>ext_ip:443</i> and <b>httpd</b> to listen on <i>localhost:443</i>: this allows clients inside your network to just connect directly to <b>httpd</b>.</p> <p>Also, <b>sslh</b> probes for SSLv3 (or TLSv1) handshake and will reject connections from clients requesting SSLv2. This is compliant with RFC6176 which prohibits the usage of SSLv2. If you wish to accept SSLv2, use <b>--anyprot</b> instead.</p> </dd> 
<dt><b>--ssh</b> <i>target address</i></dt> 
<dd>Interface and port on which to forward SSH connections, typically <i>localhost:22</i>.</dd> 
<dt><b>--openvpn</b> <i>target address</i></dt> 
<dd>Interface and port on which to forward OpenVPN connections, typically <i>localhost:1194</i>.</dd> 
<dt><b>--xmpp</b> <i>target address</i></dt> 
<dd>Interface and port on which to forward XMPP connections, typically <i>localhost:5222</i>.</dd> 
<dt><b>--http</b> <i>target address</i></dt> 
<dd>Interface and port on which to forward HTTP connections, typically <i>localhost:80</i>.</dd> 
<dt><b>--tinc</b> <i>target address</i></dt> 
<dd>Interface and port on which to forward tinc connections, typically <i>localhost:655</i>. <p>This is experimental. If you use this feature, please report the results (even if it works!)</p> </dd> 
<dt><b>--anyprot</b> <i>target address</i></dt> 
<dd>Interface and port on which to forward if no other protocol has been found. Because <b>sslh</b> tries protocols in the order specified on the command line, this should be specified last. If no default is specified, <b>sslh</b> will forward unknown protocols to the first protocol specified.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verboseness.</dd> 
<dt><b>-n</b>, <b>--numeric</b></dt> 
<dd>Do not attempt to resolve hostnames: logs will contain IP addresses. This is mostly useful if the system's DNS is slow and running the <i>sslh-select</i> variant, as DNS requests will hang all connections.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints <b>sslh</b> version.</dd> 
<dt><b>-u</b> <i>username</i>, <b>--user</b> <i>username</i></dt> 
<dd>Requires to run under the specified username.</dd> 
<dt><b>-C</b> <i>chroot</i>, <b>--chroot</b> <i>chroot</i></dt> 
<dd>Requires to run under the specified chroot.</dd> 
<dt><b>-P</b> <i>pidfile</i>, <b>--pidfile</b> <i>pidfile</i></dt> 
<dd>Specifies a file in which to write the PID of the main server.</dd> 
<dt><b>-i</b>, <b>--inetd</b></dt> 
<dd>Runs as an <i>inetd</i> server. Options <b>-P</b> (PID file), <b>-p</b> (listen address), <b>-u</b> (user) are ignored.</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>Runs in foreground. The server will not fork and will remain connected to the terminal. Messages normally sent to <b>syslog</b> will also be sent to <i>stderr</i>.</dd> 
<dt><b>--background</b></dt> 
<dd>Runs in background. This overrides <b>foreground</b> if set in the configuration file (or on the command line, but there is no point setting both on the command line unless you have a personality disorder).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/init.d/sslh</i></dt> 
<dd>Start-up script. The standard actions <b>start</b>, <b>stop</b> and <b>restart</b> are supported.</dd> 
<dt><i>/etc/default/sslh</i></dt> 
<dd>Server configuration. These are environment variables loaded by the start-up script and passed to <b>sslh</b> as command-line arguments. Refer to the OPTIONS section for a detailed explanation of the variables used by <b>sslh</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The latest version is available from &lt;http://www.rutschle.net/tech/sslh&gt;, and can be tracked from &lt;http://freecode.com/projects/sslh&gt;.</p> <h2>AUTHOR</h2>
<p>Written by Yves Rutschle.</p>
