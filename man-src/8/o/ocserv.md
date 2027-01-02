---
title: "ocserv(8)"
name: "ocserv"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ocserv/"
description: "ocserv – OpenConnect VPN server"
---

<p><b>ocserv</b> - OpenConnect VPN server</p> <h2>SYNOPSIS</h2>
<p>ocserv [ -flag [value] | --option-name[[=| ]value] ]...</p><p>OpenConnect VPN server (ocserv) is a VPN server compatible with the OpenConnect VPN client. It follows the AnyConnect VPN protocol which is used by several CISCO routers.</p><h2>DESCRIPTION</h2>
<p>This is a standalone server that reads a configuration file (see below for more details), and waits for client connections. Log messages are directed to the syslog daemon facility.</p>
<p>The server maintains two connections/channels with the client. The main VPN channel is established over TCP, using HTTP and TLS. This is the control channel as well as the backup data channel. After its establishment a UDP channel using DTLS is initiated which serves as the main data channel. If the UDP channel fails to establish or is temporarily unavailable the backup channel over TCP/TLS is being used.</p>
<p>This server supports multiple authentication methods, including PAM and certificate authentication. Authenticated users are assigned an unprivileged worker process and obtain a networking (tun) device and an IP from a configurable pool of addresses.</p>
<p>Once authenticated, the server provides the client with an IP address and a list of routes that it may access. In order to allow high-speed transfers the server does not process or filter packets. It is expected that the server has or will set up any required routes or firewall rules.</p>
<p>It is possible to separate users into groups, which are either present on their certificate, or presented on login for the user to choose. That way a user may take advantage of the different settings that may apply per group. See the comments on the configuration file for more information.</p>
<p>It is also possible to run hostname-based virtual servers which could support different authentication methods. When multiple virtual servers are present clients are distinguished by the advertised server name over TLS (SNI). Clients which do not support or sent SNI, are directed to the default server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --foreground</b></dt> 
<dd>Do not fork server into background.</dd> 
<dt><b>-d, --debug</b>=<i>num</i></dt> 
<dd>Enable verbose network debugging information. <i>num</i> must be between zero and 9999.</dd> 
<dt><b>-c, --config</b>=<i>FILE</i></dt> 
<dd>Specify the configuration file for the server. The default is <i>/etc/ocserv/ocserv.conf</i>.</dd> 
<dt><b>-t, --test-config</b></dt> 
<dd>Test the provided configuration file and exit. A successful exit error code indicates a valid configuration.</dd> 
<dt><b>-p, --pid-file</b>=<i>FILE</i></dt> 
<dd>Specify a PID file for the server. This option is also available as the configuration file key <b>pid-file</b>.</dd> 
<dt><b>-e, --log-stderr</b></dt> 
<dd>Log to stderr.</dd> 
<dt><b>-s, --syslog</b></dt> 
<dd>Log to syslog (default).</dd> 
<dt><b>--syslog-facility</b>=<i>NAME</i></dt> 
<dd>Set the syslog facility used when logging to syslog. <i>NAME</i> must be one of: <b>daemon</b> (default), <b>user</b>, <b>auth</b>, <b>authpriv</b>, <b>local0</b> … <b>local7</b>. This option is also available as the configuration file key <b>syslog-facility</b>.</dd> 
<dt><b>--no-chdir</b></dt> 
<dd>Do not perform a chdir on daemonize.</dd> 
<dt><b>-x, --traceable</b></dt> 
<dd>Allows the process to be traced and dumped. Use for debugging purposes only.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Output version of program and exit.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Each configuration option has a <b>scope</b> that determines where it may appear.</p>
<p><b>Scope</b> takes one of three values:</p>
<ul> <li><i>global</i> — the option applies to the entire server and may only appear at the top level of the configuration file. Placing it inside a <b>[vhost:]</b> section is a configuration error that prevents the server from starting (e.g. <b>max-clients</b>, <b>device</b>, <b>route-add-cmd</b>).</li> <li><i>vhost</i> — the option may appear at the top level applying as a default for all virtual hosts, or inside a specific <b>[vhost:]</b> (e.g. <b>tls-priorities</b>, <b>banner</b>, <b>cookie-timeout</b>).</li> <li><i>vhost user</i> — the option may appear at the top level, in a <b>[vhost:]</b> section, and also in per-user or per-group supplemental configuration files (e.g. <b>routes</b>, <b>iroutes</b>, <b>no-udp</b>).</li>
</ul>
<dl> 
 

</dl>
<p>The description of each option in the configuration file carries a <b>[scope:]</b> annotation that identifies its scope.</p>
<p>Furthermore, certain configuration options specified are not-reloadable and a change only takes effect when restarting the server. These options are marked as <b>(non-reloadable)</b> in their scope annotation.</p> <h2>PER-USER AND PER-GROUP CONFIGURATION</h2>
<p>Options with <i>vhost user</i> scope may be further overridden for individual users or groups through supplemental INI-format configuration files. The relevant directories are set with <b>config-per-user</b> and <b>config-per-group</b> in the main configuration file.</p>
<p>When a user connects, ocserv looks for a file named after their username in the per-user directory and a file named after their group in the per-group directory. Values found there override the corresponding values from the active virtual host configuration for that session only; they do not affect other connected users.</p>
<p>Ocserv rereads these files when the user is connected, so there is no need to reload ocserv after you modify per-user or per-group configuration.</p>
<p>Options not specified within a virtual host, or within a per-user/group file, fall back to the global configuration value, or to the built-in default if not set globally.</p> <h2>VIRTUAL HOSTS</h2>
<p>Ocserv supports virtual hosts, allowing a single instance to serve multiple domains with different configurations. This feature operates similarly to virtual hosts in Apache or Nginx — when clients connect requesting a specific domain name (via TLS SNI), the server selects the corresponding virtual host configuration. If no matching virtual host is found, the connection falls back to the global configuration.</p>
<p>Virtual host sections are introduced in the configuration file with a header of the form:</p>
<dl> 
 
<dd> <pre>[vhost:www.example.com]</pre> </dd> 
 

</dl>
<p>All options that follow (until the next section header or end of file) apply only to that virtual host.</p> <h2>AUTHENTICATION</h2>
<p>Users can be authenticated in multiple ways, which are explained in the following paragraphs. Connected users can be managed using the <i>occtl</i> tool.</p> <h3>Password authentication</h3>
<p>If your system supports Pluggable Authentication Modules (PAM), then ocserv will take advantage of it to password authenticate its users. Otherwise a plain password file similar to the UNIX password file is also supported. In that case the 'ocpasswd' tool can be used for its management. Note that password authentication can be used in conjunction with certificate authentication.</p> <h3>GSSAPI authentication</h3>
<p>ocserv will take advantage of the MIT Kerberos project GSSAPI libraries, and allow authentication using any method GSSAPI supports. That is, mainly, Kerberos authentication. That is often more useful to be combined with PAM or other password authentication methods so that a fallback mechanism can be used when GSSAPI fails (e.g., when the user doesn't already have a Kerberos ticket). The GSSAPI authentication is implemented using SPNEGO over HTTP (RFC4559).</p> <h3>Public key (certificate) authentication</h3>
<p>Public key authentication allows the user to be authenticated by the possession of the private key that corresponds to a known to the server public key. That allows the usage of common smart cards for user authentication.</p>
<p>In ocserv, a certificate authority (CA) is used to sign the client certificates. That certificate authority can be local, used only by the server to sign its user's known public keys which are then given to users in a form of certificates. That authority need also provide a CRL to allow the server to reject the revoked clients (see <i>ca-cert</i>, <i>crl</i>).</p>
<p>In certificate authentication each client presents a certificate and signs data provided by the server, as part of TLS authentication, to prove his possession of the corresponding private key. The certificate need also contain user identifying information, for example, the user ID of the client must be embedded in the certificate's Distinguished Name (DN), i.e., in the Common Name, or UID fields. For the server to read the name, the <i>cert-user-oid</i> configuration option must be set.</p>
<p>The following examples demonstrate how to use certtool from GnuTLS to generate such CA.</p> <h3>Generating the CA</h3>
<pre>$ certtool --generate-privkey --outfile ca-key.pem
$ cat &lt;&lt; _EOF_ &gt;ca.tmpl
cn = &quot;VPN CA&quot;
organization = &quot;Big Corp&quot;
serial = 1
expiration_days = -1
ca
signing_key
cert_signing_key
crl_signing_key
_EOF_
$ certtool --generate-self-signed --load-privkey ca-key.pem \
           --template ca.tmpl --outfile ca-cert.pem</pre> <h3>Generating a local server certificate</h3>
<p>The following example generates the server key and certificate pair. The key generated is an RSA one, but different types can be used by specifying the 'ecdsa' or 'dsa' options to certtool.</p>
<dl> 
 
<dd> <pre>$ certtool --generate-privkey --outfile server-key.pem
$ cat &lt;&lt; _EOF_ &gt;server.tmpl
cn = &quot;VPN server&quot;
dns_name = &quot;www.example.com&quot;
dns_name = &quot;vpn1.example.com&quot;
#ip_address = &quot;1.2.3.4&quot;
organization = &quot;MyCompany&quot;
expiration_days = -1
signing_key
encryption_key #only if the generated key is an RSA one
tls_www_server
_EOF_
$ certtool --generate-certificate --load-privkey server-key.pem \
           --load-ca-certificate ca-cert.pem --load-ca-privkey ca-key.pem \
           --template server.tmpl --outfile server-cert.pem</pre> </dd> 
 

</dl>
<p>From this point the clients need ca-cert.pem to be able to securely connect to the server.</p>
<p>Note that it is a better practice to use two separate RSA keys, one with the signing_key option and another with the encryption_key.</p> <h3>Generating an external CA-signed server certificate</h3>
<pre>$ certtool --generate-privkey --outfile server-key.pem
$ cat &lt;&lt; _EOF_ &gt;server.tmpl
cn = &quot;My server&quot;
dns_name = &quot;www.example.com&quot;
organization = &quot;MyCompany&quot;
expiration_days = -1
signing_key
encryption_key #only if the generated key is an RSA one
tls_www_server
_EOF_
$ certtool --generate-request --load-privkey server-key.pem \
           --template server.tmpl --outfile server-cert.csr</pre>
<p>At this point you need to provide the server-cert.csr to your CA, and they will send you the server certificate.</p> <h3>Generating the client certificates</h3>
<p>Note that it is recommended to leave detailed personal information out of the certificate as it is sent in clear during TLS authentication. The following process generates a certificate and converts it to PKCS #12 that is protected by a PIN and most clients are able to import (the 3DES cipher is used in the example because it is supported by far more devices than AES).</p>
<dl> 
 
<dd> <pre>$ certtool --generate-privkey --outfile user-key.pem
$ cat &lt;&lt; _EOF_ &gt;user.tmpl
dn = &quot;cn=Full Name,O=Example Org,UID=username&quot;
#if usernames are SAN(rfc822name) email addresses
#email = &quot;username@example.com&quot;
expiration_days = 365
signing_key
tls_www_client
_EOF_
$ certtool --generate-certificate --load-privkey user-key.pem \
           --load-ca-certificate ca-cert.pem --load-ca-privkey ca-key.pem \
           --template user.tmpl --outfile user-cert.pem
$ certtool --to-p12 --load-privkey user-key.pem \
           --pkcs-cipher 3des-pkcs12 \
           --load-certificate user-cert.pem \
           --outfile user.p12 --outder</pre> </dd> 
 

</dl> <h3>Revoking a client certificate</h3>
<p>To revoke the previous client certificate, i.e., preventing the user from accessing the VPN resources prior to its certificate expiration, use:</p>
<dl> 
 
<dd> <pre>$ cat &lt;&lt; _EOF_ &gt;crl.tmpl
crl_next_update = 365
crl_number = 1
_EOF_
$ cat user-cert.pem &gt;&gt;revoked.pem
$ certtool --generate-crl --load-ca-privkey ca-key.pem \
           --load-ca-certificate ca-cert.pem --load-certificate revoked.pem \
           --template crl.tmpl --outfile crl.pem</pre> </dd> 
 

</dl>
<p>After that you may want to notify ocserv of the new CRL by using the HUP signal, or wait for it to reload it.</p>
<p>When there are no revoked certificates an empty revocation list should be generated as follows.</p>
<dl> 
 
<dd> <pre>$ certtool --generate-crl --load-ca-privkey ca-key.pem \
           --load-ca-certificate ca-cert.pem \
           --template crl.tmpl --outfile crl.pem</pre> </dd> 
 

</dl> <h2>FILES</h2> <h3>ocserv's configuration file format</h3>
<p>By default, if no other file is specified, ocserv looks for its configuration file at <i>/etc/ocserv/ocserv.conf</i>. An example configuration file follows.</p>
<p>@CONFIGFILE@</p> <h2>IMPLEMENTATION NOTES</h2>
<p>Note that while this server utilizes privilege separation and all authentication occurs on the security module, due to a TLS protocol limitation this does not apply for TLS client certificate authentication. To take advantage of privilege separation combine certificate and password authentication.</p> <h2>NETWORKING CONSIDERATIONS</h2>
<p>In certain setups, where a firewall may be blocking ICMP responses, setting the MSS of TCP connections to MTU will eliminate the &quot;black hole&quot; connection issues. See http://lartc.org/howto/lartc.cookbook.mtu-mss.html for instructions to enable it on a Linux system.</p> <h2>AUTHORS</h2>
<p>Written by Nikos Mavrogiannopoulos. Many people have contributed to it.</p> <h2>REPORTING BUGS</h2>
<p>Issue tracker: https://gitlab.com/openconnect/ocserv/-/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2024 Nikos Mavrogiannopoulos and others, all rights reserved. This program is released under the terms of the GNU General Public License, version 2.</p> <h2>SEE ALSO</h2>
<p>occtl(8), ocpasswd(8), <a href="/docs/linux/man/8-openconnect/">openconnect</a>(8)</p>
