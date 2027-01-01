---
title: "openconnect(8)"
name: "openconnect"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openconnect/"
description: "openconnect – Multi-protocol VPN client, for Cisco AnyConnect VPNs and others"
---

<p>openconnect – Multi-protocol VPN client, for Cisco AnyConnect VPNs and others</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>openconnect</code></td> <td>[<b>--config</b> <i>configfile</i>] [<b>-b,--background</b>] [<b>--pid-file</b> <i>pidfile</i>] [<b>-c,--certificate</b> <i>cert</i>] [<b>-e,--cert-expire-warning</b> <i>days</i>] [<b>-k,--sslkey</b> <i>key</i>] [<b>-C,--cookie</b> <i>cookie</i>] [<b>--cookie-on-stdin</b>] [<b>--compression</b> <i>MODE</i>] [<b>-d,--deflate</b>] [<b>-D,--no-deflate</b>] [<b>--force-dpd</b> <i>interval</i>] [<b>--force-trojan</b> <i>interval</i>] [<b>-F,--form-entry</b> <i>form:opt=value</i>] [<b>-g,--usergroup</b> <i>group</i>] [<b>-h,--help</b>] [<b>--http-auth</b> <i>methods</i>] [<b>--external-browser</b> <i>browser</i>] [<b>-i,--interface</b> <i>ifname</i>] [<b>-l,--syslog</b>] [<b>--timestamp</b>] [<b>--passtos</b>] [<b>-U,--setuid</b> <i>user</i>] [<b>--csd-user</b> <i>user</i>] [<b>-m,--mtu</b> <i>mtu</i>] [<b>--base-mtu</b> <i>mtu</i>] [<b>-p,--key-password</b> <i>pass</i>] [<b>-P,--proxy</b> <i>proxyurl</i>] [<b>--proxy-auth</b> <i>methods</i>] [<b>--no-proxy</b>] [<b>--libproxy</b>] [<b>--key-password-from-fsid</b>] [<b>-q,--quiet</b>] [<b>-Q,--queue-len</b> <i>len</i>] [<b>-s,--script</b> <i>vpnc-script</i>] [<b>-S,--script-tun</b>] [<b>-u,--user</b> <i>name</i>] [<b>-V,--version</b>] [<b>-v,--verbose</b>] [<b>-x,--xmlconfig</b> <i>config</i>] [<b>--authgroup</b> <i>group</i>] [<b>--authenticate</b>] [<b>--cookieonly</b>] [<b>--printcookie</b>] [<b>--cafile</b> <i>file</i>] [<b>--disable-ipv6</b>] [<b>--dtls-ciphers</b> <i>list</i>] [<b>--dtls12-ciphers</b> <i>list</i>] [<b>--dtls-local-port</b> <i>port</i>] [<b>--dump-http-traffic</b>] [<b>--no-system-trust</b>] [<b>--pfs</b>] [<b>--no-dtls</b>] [<b>--no-http-keepalive</b>] [<b>--tcp-keepalive</b> <i>interval</i>] [<b>--no-passwd</b>] [<b>--no-xmlpost</b>] [<b>--non-inter</b>] [<b>--passwd-on-stdin</b>] [<b>--protocol</b> <i>proto</i>] [<b>--token-mode</b> <i>mode</i>] [<b>--token-secret</b> <i>{secret[<i>,counter</i>]|@<i>file</i>}</i>] [<b>--reconnect-timeout</b> <i>seconds</i>] [<b>--resolve</b> <i>host:ip</i>] [<b>--sni</b> <i>host</i>] [<b>--servercert</b> <i>sha1</i>] [<b>--useragent</b> <i>string</i>] [<b>--version-string</b> <i>string</i>] [<b>--local-hostname</b> <i>string</i>] [<b>--os</b> <i>string</i>] <b>[--server] [https://]<i>host</i><b>[:</b><i>port</i><b>][/</b><i>group</i><b>]</b></b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The program <b>openconnect</b> connects to VPN servers which use standard TLS/SSL, DTLS, and ESP protocols for data transport.</p>
<p>It was originally written to support Cisco &quot;AnyConnect&quot; VPN servers, and has since been extended with experimental support for Juniper Network Connect (<b>--protocol=nc</b>), Pulse/Ivanti Connect Secure VPN servers (<b>--protocol=pulse</b>), Palo Alto Networks GlobalProtect VPN servers (<b>--protocol=gp</b>), F5 Big-IP VPN servers (<b>--protocol=f5</b>), Fortinet Fortigate VPN servers (<b>--protocol=fortinet</b>), and Array Networks SSL VPN servers (<b>--protocol=array</b>).</p>
<p>The connection happens in two phases. First there is a simple HTTPS connection over which the user authenticates somehow - by using a certificate, or password or SecurID, etc. Having authenticated, the user is rewarded with an authentication cookie which can be used to make the real VPN connection.</p>
<p>The second phase uses that cookie to connect to a tunnel via HTTPS, and data packets can be passed over the resulting connection. When possible, a UDP tunnel is also configured: AnyConnect uses DTLS, while Juniper and GlobalProtect use UDP-encapsulated ESP. The UDP tunnel may be disabled with <b>--no-dtls</b>, but is preferred when correctly supported by the server and network for performance reasons. (TCP performs poorly and unreliably over TCP-based tunnels; see <a href="https://web.archive.org/web/20230228035749/https://sites.inka.de/~W1011/devel/tcp-tcp.html">tcp-tcp.html</a>.)</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--config=CONFIGFILE</b></dt> 
<dd>Read further options from <i>CONFIGFILE</i> before continuing to process options from the command line. The file should contain long-format options as would be accepted on the command line, but without the two leading -- dashes. Empty lines, or lines where the first non-space character is a # character, are ignored. <p>Any option except the <b>config</b> option may be specified in the file.</p> </dd> 
<dt><b>-b,--background</b></dt> 
<dd>Continue in background after startup</dd> 
<dt><b>--pid-file=PIDFILE</b></dt> 
<dd>Save the pid to <i>PIDFILE</i> when backgrounding</dd> 
<dt><b>-c,--certificate=CERT [,--mca-certificate=CERT]</b></dt> 
<dd>Use SSL client certificate <i>CERT</i> which may be either a file name or, if OpenConnect has been built with an appropriate version of GnuTLS, a PKCS#11 URL. <p>The <b>--mca-certificate</b> option sets the secondary certificate for multi-certificate authentication (according to Cisco's terminology, the SSL client certificate is called the &quot;machine&quot; certificate, and the second certificate is called the &quot;user&quot; certificate).</p> </dd> 
<dt><b>-e,--cert-expire-warning=DAYS</b></dt> 
<dd>Give a warning when SSL client certificate has <i>DAYS</i> left before expiry</dd> 
<dt><b>-k,--sslkey=KEY [,--mca-key=KEY]</b></dt> 
<dd>Use SSL private key <i>KEY</i> which may be either a file name or, if OpenConnect has been built with an appropriate version of GnuTLS, a PKCS#11 URL. <p>The <b>--mca-key</b> option sets the private key for the secondary certificate (see <b>--mca-certificate</b>).</p> </dd> 
<dt><b>-C,--cookie=COOKIE</b></dt> 
<dd>Use authentication cookie <i>COOKIE</i>.</dd> 
<dt><b>--cookie-on-stdin</b></dt> 
<dd>Read cookie from standard input.</dd> 
<dt><b>-d,--deflate</b></dt> 
<dd>Enable all compression, including stateful modes. By default, only stateless compression algorithms are enabled.</dd> 
<dt><b>-D,--no-deflate</b></dt> 
<dd>Disable all compression.</dd> 
<dt><b>--compression=MODE</b></dt> 
<dd>Set compression mode, where <i>MODE</i> is one of <i>stateless</i>, <i>none</i>, or <i>all</i>. <p>By default, only stateless compression algorithms which do not maintain state from one packet to the next (and which can be used on UDP transports) are enabled. By setting the mode to <i>all</i> stateful algorithms (currently only zlib deflate) can be enabled. Or all compression can be disabled by setting the mode to <i>none</i>.</p> </dd> 
<dt><b>--force-dpd=INTERVAL</b></dt> 
<dd>Use <i>INTERVAL</i> as Dead Peer Detection interval (in seconds). This will cause the client to use DPD at the specified interval even if the server hasn't requested it, or at a different interval from the one requested by the server. <p>DPD mechanisms vary by protocol and by transport (TLS or DTLS/ESP), but are all functionally similar: they enable either the VPN client or the VPN server to transmit a signal to the peer, requesting an immediate reply which can be used to confirm that the link between the two peers is still working.</p> </dd> 
<dt><b>-g,--usergroup=GROUP</b></dt> 
<dd>Set the URL path of the initial HTTPS connection to the server. <p>With some protocols, this path may function as a login group or realm, hence the naming of this option. For example, the following invocations of OpenConnect are equivalent:</p> <pre><b>openconnect --usergroup=loginPath vpn.server.com</b>
<b>openconnect https://vpn.server.com/loginPath</b></pre>  </dd> 
<dt><b>-F,--form-entry=FORM:OPTION[=VALUE]</b></dt> 
<dd>Provide authentication form input, where <i>FORM</i> and <i>OPTION</i> are the identifiers from the form and the specific input field, and <i>VALUE</i> is the string to be filled in automatically. For example, the standard username field (also handled by the <b>--user</b> option) could also be provided with this option thus: <b>--form-entry</b> <i>main:username=joebloggs</i>. <p>If <i>VALUE</i> is not specified, this option will cause a hidden form field to be treated as a standard text-input field.</p> <p>This option should <i>not</i> be used to enter passwords. <b>--passwd-on-stdin</b> should be used for that purpose. Not only will this option expose the password value via the OpenConnect process's command line, but unlike <b>--passwd-on-stdin</b> this option will not recognize the case of an incorrect password, and stop trying to re-enter it repeatedly.</p> </dd> 
<dt><b>-h,--help</b></dt> 
<dd>Display help text</dd> 
<dt><b>--http-auth=METHODS</b></dt> 
<dd>Use only the specified methods for HTTP authentication to a server. By default, only <i>Negotiate</i>, <i>NTLM</i> and <i>Digest</i> authentication are enabled. <i>Basic</i> authentication is also supported but because it is insecure it must be explicitly enabled. The argument is a comma-separated list of methods to be enabled. Note that the order does not matter: OpenConnect will use <i>Negotiate</i>, <i>NTLM</i>, <i>Digest</i> and <i>Basic</i> authentication in that order, if each is enabled, regardless of the order specified in the <i>METHODS</i> string.</dd> 
<dt><b>--external-browser=BROWSER</b></dt> 
<dd>Set <i>BROWSER</i> as the executable used by OpenConnect to handle the authentication process with gateways that support the <b>single-sign-on-external-browser</b> authentication method.</dd> 
<dt><b>-i,--interface=IFNAME</b></dt> 
<dd>Use <i>IFNAME</i> for tunnel interface</dd> 
<dt><b>-l,--syslog</b></dt> 
<dd>After tunnel is brought up, use syslog for further progress messages</dd> 
<dt><b>--timestamp</b></dt> 
<dd>Prepend a timestamp to each progress message</dd> 
<dt><b>--passtos</b></dt> 
<dd>Copy TOS / TCLASS of payload packet into DTLS and ESP packets. This is not set by default because it may leak information about the payload (for example, by differentiating voice/video traffic).</dd> 
<dt><b>-U,--setuid=USER</b></dt> 
<dd>Drop privileges after connecting, to become user <i>USER</i></dd> 
<dt><b>--csd-user=USER</b></dt> 
<dd>Drop privileges during execution of trojan binary or script (CSD, TNCC, or HIP).</dd> 
<dt><b>--csd-wrapper=SCRIPT</b></dt> 
<dd>Run <i>SCRIPT</i> instead of the trojan binary or script.</dd> 
<dt><b>--force-trojan=INTERVAL</b></dt> 
<dd>Use <i>INTERVAL</i> as interval (in seconds) for repeat execution of Trojan binary or script, overriding default and/or server-set interval.</dd> 
<dt><b>-m,--mtu=MTU</b></dt> 
<dd>Request <i>MTU</i> from server as the MTU of the tunnel.</dd> 
<dt><b>--base-mtu=MTU</b></dt> 
<dd>Indicate <i>MTU</i> as the path MTU between client and server on the unencrypted network. Newer servers will automatically calculate the MTU to be used on the tunnel from this value.</dd> 
<dt><b>-p,--key-password=PASS [,--mca-key-password=PASS]</b></dt> 
<dd>Provide passphrase for certificate file, or SRK (System Root Key) PIN for TPM <p><b>--mca-key-password</b> provides the passphrase for the secondary certificate (see <b>--mca-certificate</b>).</p> </dd> 
<dt><b>-P,--proxy=PROXYURL</b></dt> 
<dd>Use HTTP or SOCKS proxy for connection. A username and password can be provided in the given URL, and will be used for authentication. If authentication is required but no credentials are given, GSSAPI and automatic NTLM authentication using Samba's ntlm_auth helper tool may be attempted.</dd> 
<dt><b>--proxy-auth=METHODS</b></dt> 
<dd>Use only the specified methods for HTTP authentication to a proxy. By default, only Negotiate, NTLM and Digest authentication are enabled. Basic authentication is also supported but because it is insecure it must be explicitly enabled. The argument is a comma-separated list of methods to be enabled. Note that the order does not matter: OpenConnect will use Negotiate, NTLM, Digest and Basic authentication in that order, if each is enabled, regardless of the order specified in the METHODS string.</dd> 
<dt><b>--no-proxy</b></dt> 
<dd>Disable use of proxy</dd> 
<dt><b>--libproxy</b></dt> 
<dd>Use libproxy to configure proxy automatically (when built with libproxy support)</dd> 
<dt><b>--key-password-from-fsid</b></dt> 
<dd>Passphrase for certificate file is automatically generated from the <i>fsid</i> of the file system on which it is stored. The <i>fsid</i> is obtained from the <b><a href="/docs/linux/man/2-statvfs/">statvfs</a></b>(2) or <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2) system call, depending on the operating system. On a Linux or similar system with GNU coreutils, the <i>fsid</i> used by this option should be equal to the output of the command: <pre>stat --file-system --printf=%i\\n $CERTIFICATE
    </pre> It is not the same as the 128-bit UUID of the file system.</dd> 
<dt><b>-q,--quiet</b></dt> 
<dd>Less output</dd> 
<dt><b>-Q,--queue-len=LEN</b></dt> 
<dd>Set packet queue limit to <i>LEN</i> packets. The default is 32. A high value may allow better overall bandwidth but at a cost of latency. If you run Voice over IP or other interactive traffic over the VPN, you don't want those packets to be queued behind thousands of other large packets which are part of a bulk transfer. <p>This option sets the maximum inbound and outbound packet queue sizes in OpenConnect itself, which control how many packets will be sent and received in a single batch, as well as affecting other buffering such as the socket send buffer (SO_SNDBUF) for network connections and the OS tunnel device.</p> <p>Ultimately, the right size for a queue is &quot;just enough packets that it never quite gets empty before more are pushed to it&quot;. Any higher than that is simply introducing bufferbloat and additional latency with no benefit. With the default of 32, we are able to saturate a single Gigabit Ethernet from modest hardware, which is more than enough for most VPN users.</p> <p>If OpenConnect is built with vhost-net support, it will only be used if the queue length is set to 16 or more. This is because vhost-net introduces a small amount of additional latency, but improves total bandwidth quite considerably for those operating at high traffic rates. Thus it makes sense to use it when the user has indicated a preference for bandwidth over latency, by increasing the queue size.</p>  </dd> 
<dt><b>-s,--script=SCRIPT</b></dt> 
<dd>Invoke <i>SCRIPT</i> to configure the network after connection. Without this, routing and name service are unlikely to work correctly. The script is expected to be compatible with the <b>vpnc-script</b> which is shipped with the &quot;vpnc&quot; VPN client. See <i>https://www.infradead.org/openconnect/vpnc-script.html</i> for more information. This version of OpenConnect is configured to use <b>/usr/share/vpnc-scripts/vpnc-script</b> by default. <p>On Windows, a relative directory for the default script will be handled as starting from the directory that the openconnect executable is running from, rather than the current directory. The script will be invoked with the command-based script host <b>cscript.exe</b>.</p> </dd> 
<dt><b>-S,--script-tun</b></dt> 
<dd>Pass traffic to 'script' program over a UNIX socket, instead of to a kernel tun/tap device. This allows the VPN IP traffic to be handled entirely in userspace, for example by a program which uses lwIP to provide SOCKS access into the VPN.</dd> 
<dt><b>--server=[https://]<i>HOST</i><b>[:</b><i>PORT</i><b>][/</b><i>PATH</i><b>]</b></b></dt> 
<dd>Define the VPN server as a simple <i>HOST</i> or as an URL containing the <i>HOST</i> and optionally the <i>PORT</i> number and the <i>PATH</i>; with some protocols, the path may function as a login group or realm, and it may equivalently be specified with <b>--usergroup</b>. <p>As an alternative, define the VPN server as non-option command line argument.</p> </dd> 
<dt><b>-u,--user=NAME</b></dt> 
<dd>Set login username to <i>NAME</i></dd> 
<dt><b>-V,--version</b></dt> 
<dd>Report version number</dd> 
<dt><b>-v,--verbose</b></dt> 
<dd>More output (may be specified multiple times for additional output)</dd> 
<dt><b>-x,--xmlconfig=CONFIG</b></dt> 
<dd>XML config file</dd> 
<dt><b>--authgroup=GROUP</b></dt> 
<dd>Select GROUP from authentication dropdown or list entry. <p>Many VPNs require a selection from a dropdown or list during the authentication process. This selection may be known as <b>authgroup</b> (on Cisco VPNs), <b>realm</b> (Juniper, Pulse, Fortinet), <b>domain</b> (F5), and <b>gateway</b> (GlobalProtect). This option attempts to automatically fill the appropriate protocol-specific field with the desired value.</p> </dd> 
<dt><b>--authenticate</b></dt> 
<dd>Authenticate to the VPN, output the information needed to make the connection in a form which can be used to set shell environment variables, and then exit. <p>When invoked with this option, OpenConnect will not actually create the VPN connection or configure a tunnel interface, but if successful will print something like the following to stdout:</p> <pre><b>COOKIE='3311180634@13561856@1339425499@B315A0E29D16C6FD92EE...'</b>
<b>HOST='10.0.0.1'</b>
<b>CONNECT_URL='https://vpnserver.example.com'</b>
<b>FINGERPRINT='469bb424ec8835944d30bc77c77e8fc1d8e23a42'</b>
<b>RESOLVE='vpnserver.example.com:10.0.0.1'</b></pre> Thus, you can invoke openconnect as a non-privileged user <i>(with access to the user's PKCS#11 tokens, etc.)</i> for authentication, and then invoke openconnect separately to make the actual connection as root: <pre><b>eval `openconnect --authenticate https://vpnserver.example.com`;</b>
<b>[ -n [&quot;$COOKIE&quot;] ] &amp;&amp; echo [&quot;$COOKIE&quot;] |</b>
<b>  sudo openconnect --cookie-on-stdin $CONNECT_URL --servercert $FINGERPRINT --resolve $RESOLVE</b></pre> <p>Earlier versions of OpenConnect produced only the <b>HOST</b> variable (containing the numeric server address), and not the <b>CONNECT_URL</b> or <b>RESOLVE</b> variables. Subsequently, we discovered that servers behind proxies may not respond correctly unless the correct DNS name is present in the connection phase, and we added support for VPN protocols where the server URL's <i>path</i> component may be significant in the connection phase, prompting the addition of <b>CONNECT_URL</b> and <b>RESOLVE</b>, and the recommendation to use them as described above. If you are not certain that you are invoking a newer version of OpenConnect which outputs these variables, use the following command-line (compatible with most Bourne shell derivatives) which will work with either a newer or older version:</p> <pre><b>sudo openconnect --cookie-on-stdin ${CONNECT_URL:-$HOST} --servercert $FINGERPRINT ${RESOLVE:+--resolve=$RESOLVE}</b></pre> </dd> 
<dt><b>--cookieonly</b></dt> 
<dd>Fetch and print cookie only; don't connect (this is essentially a subset of <b>--authenticate</b>).</dd> 
<dt><b>--printcookie</b></dt> 
<dd>Print cookie to stdout before connecting (see <b>--authenticate</b> for the meaning of this cookie)</dd> 
<dt><b>--cafile=FILE</b></dt> 
<dd>Additional CA file for server verification. By default, this simply causes OpenConnect to trust additional root CA certificate(s) in addition to those trusted by the system. Use <b>--no-system-trust</b> to prevent OpenConnect from trusting the system default certificate authorities.</dd> 
<dt><b>--no-system-trust</b></dt> 
<dd>Do not trust the system default certificate authorities. If this option is given, only certificate authorities given with the <b>--cafile</b> option, if any, will be trusted automatically.</dd> 
<dt><b>--disable-ipv6</b></dt> 
<dd>Do not advertise IPv6 capability to server</dd> 
<dt><b>--dtls-ciphers=LIST</b></dt> 
<dd>Set OpenSSL ciphers to support for DTLS</dd> 
<dt><b>--dtls12-ciphers=LIST</b></dt> 
<dd>Set OpenSSL ciphers for Cisco's DTLS v1.2</dd> 
<dt><b>--dtls-local-port=PORT</b></dt> 
<dd>Use <i>PORT</i> as the local port for DTLS and UDP datagrams</dd> 
<dt><b>--dump-http-traffic</b></dt> 
<dd>Enable verbose output of all HTTP requests and the bodies of all responses received from the server.  </dd> 
<dt><b>--pfs</b></dt> 
<dd>Enforces Perfect Forward Secrecy (PFS). That ensures that if the server's long-term key is compromised, any session keys established before the compromise will be unaffected. If this option is provided and the server does not support PFS in the TLS channel the connection will fail. <p>PFS is available in Cisco ASA releases 9.1(2) and higher; a suitable cipher suite may need to be manually enabled by the administrator using the <b>ssl encryption</b> setting.</p>  </dd> 
<dt><b>--no-dtls</b></dt> 
<dd>Disable DTLS and ESP</dd> 
<dt><b>--tcp-keepalive[=<i>INTERVAL</i>]</b></dt> 
<dd>Enable TCP keepalive on the TLS connection. This prevents stateful firewalls from dropping the idle TCP session when traffic is being carried over DTLS/ESP. If <i>INTERVAL</i> is specified, it sets the keepalive idle time in seconds; otherwise the system default is used.</dd> 
<dt><b>--no-http-keepalive</b></dt> 
<dd>Version 8.2.2.5 of the Cisco ASA software has a bug where it will forget the client's SSL certificate when HTTP connections are being re-used for multiple requests. So far, this has only been seen on the initial connection, where the server gives an HTTP/1.0 redirect response with an explicit <b>Connection: Keep-Alive</b> directive. OpenConnect as of v2.22 has an unconditional workaround for this, which is never to obey that directive after an HTTP/1.0 response. <p>However, Cisco's support team has failed to give any competent response to the bug report and we don't know under what other circumstances their bug might manifest itself. So this option exists to disable ALL re-use of HTTP sessions and cause a new connection to be made for each request. If your server seems not to be recognizing your certificate, try this option. If it makes a difference, please report this information to the <b>openconnect-devel@lists.infradead.org</b> mailing list.</p> </dd> 
<dt><b>--no-passwd</b></dt> 
<dd>Never attempt password (or SecurID) authentication.</dd> 
<dt><b>--no-external-auth</b></dt> 
<dd>Prevent OpenConnect from advertising to the server that it supports any kind of authentication mode that requires an external browser. <p>Some servers will force the client to use such an authentication mode if the client advertises it, but fallback to a more &quot;scriptable&quot; authentication mode if the client doesn't appear to support it.</p> </dd> 
<dt><b>--no-xmlpost</b></dt> 
<dd>Do not attempt to post an XML authentication/configuration request to the server; use the old style GET method which was used by older clients and servers instead. <p>This option is a temporary safety net, to work around potential compatibility issues with the code which falls back to the old method automatically. It causes OpenConnect to behave more like older versions (4.08 and below) did. If you find that you need to use this option, then you have found a bug in OpenConnect. Please see https://www.infradead.org/openconnect/mail.html and report this to the developers.</p> </dd> 
<dt><b>--allow-insecure-crypto</b></dt> 
<dd>The ancient, broken 3DES and RC4 ciphers are insecure; we explicitly disable them by default. However, some still-in-use VPN servers can't do any better. <p>This option enables use of these insecure ciphers, as well as the use of SHA1 for server certificate validation.</p> </dd> 
<dt><b>--non-inter</b></dt> 
<dd>Do not expect user input; exit if it is required.</dd> 
<dt><b>--passwd-on-stdin</b></dt> 
<dd>Read password from standard input</dd> 
<dt><b>--protocol=PROTO</b></dt> 
<dd>Select VPN protocol <i>PROTO</i> to be used for the connection. Supported protocols are <i>anyconnect</i> for Cisco AnyConnect (the default), <i>nc</i> for experimental support for Juniper Network Connect (also supported by most Ivanti/Pulse Connect Secure servers), <i>pulse</i> for experimental support for Ivanti/Pulse Connect Secure, <i>gp</i> for experimental support for Palo Alto Networks GlobalProtect, <i>f5</i> for experimental support for F5 Big-IP, <i>fortinet</i> for experimental support for Fortinet Fortigate, and <i>array</i> for experimental support for Array Networks SSL VPN. <p>See <i>https://www.infradead.org/openconnect/protocols.html</i> for details on features and deficiencies of the individual protocols.</p> <p>OpenConnect does not yet support all of the authentication options used by Pulse, nor does it support Host Checker/TNCC with Pulse. If your Junos/Ivanti Pulse VPN is not yet supported with <b>--protocol=pulse</b>, then <b>--protocol=nc</b> may be a useful fallback option.</p> </dd> 
<dt><b>--token-mode=MODE</b></dt> 
<dd>Enable one-time password generation using the <i>MODE</i> algorithm. <b>--token-mode=rsa</b> will call libstoken to generate an RSA SecurID tokencode, <b>--token-mode=totp</b> will generate an RFC 6238 time-based password, and <b>--token-mode=hotp</b> will generate an RFC 4226 HMAC-based password. Yubikey tokens which generate OATH codes in hardware are supported with <b>--token-mode=yubioath</b>. <b>--token-mode=oidc</b> will use the provided OpenIDConnect token as an RFC 6750 bearer token.</dd> 
<dt><b>--token-secret={ SECRET[,COUNTER] | @FILENAME }</b></dt> 
<dd>The secret to use when generating one-time passwords/verification codes. Base 32-encoded TOTP/HOTP secrets can be used by specifying &quot;base32:&quot; at the beginning of the secret, and for HOTP secrets the token counter can be specified following a comma. <p>RSA SecurID secrets can be specified as an Android/iPhone URI or a raw numeric CTF string (with or without dashes).</p> <p>For Yubikey OATH the token secret specifies the name of the credential to be used. If not provided, the first OATH credential found on the device will be used.</p> <p>For OIDC the secret is the bearer token to be used.</p> <p><i>FILENAME</i>, if specified, can contain any of the above strings. Or, it can contain a SecurID XML (SDTID) seed.</p> <p>If this option is omitted, and --token-mode is &quot;rsa&quot;, libstoken will try to use the software token seed saved in <b>~/.stokenrc</b> by the &quot;stoken import&quot; command.</p> </dd> 
<dt><b>--reconnect-timeout=SECONDS</b></dt> 
<dd>After disconnection or Dead Peer Detection, keep trying to reconnect for <i>SECONDS</i>. The default is 300 seconds, which means that openconnect can recover a VPN connection after a temporary network outage lasting up to 300 seconds.</dd> 
<dt><b>--resolve=HOST:IP</b></dt> 
<dd>Automatically resolve the hostname <i>HOST</i> to <i>IP</i> instead of using the normal resolver to look it up.</dd> 
<dt><b>--sni=HOST</b></dt> 
<dd>When creating new TLS connections, always present the hostname <i>HOST</i> as the SNI (Server Name Indication) in place of the correct hostname, which will still be sent in the HTTP 'Host:' header, and expect the peer's certificate to match the SNI rather than the correct hostname. This may be useful for Domain Fronting, by which some filtered or censored Internet connections can be bypassed. <p>Note that sending different values for the SNI and 'Host:' header violates HTTP standards and is prevented by many cloud hosting providers.</p> </dd> 
<dt><b>--servercert=HASH</b></dt> 
<dd>Accept server's SSL certificate only if it matches the provided fingerprint. This option implies <b>--no-system-trust</b>, and may be specified multiple times in order to accept multiple possible fingerprints. <p>The allowed fingerprint types are <i>SHA1</i>, <i>SHA256</i>, and <i>PIN-SHA256</i>. They are distinguished by the 'sha1:', 'sha256:' and 'pin-sha256:' prefixes to the encoded hash. The first two are custom identifiers providing hex encoding of the peer's public key, while 'pin-sha256:' is the RFC7469 key PIN, which utilizes base64 encoding. To ease certain testing use-cases, a partial match of the hash will also be accepted, if it is at least 4 characters past the prefix.</p> </dd> 
<dt><b>--useragent=STRING</b></dt> 
<dd>Use <i>STRING</i> as 'User-Agent:' field value in HTTP header. <p>Some VPN servers may require specific values matching those sent by proprietary VPN clients in order to successfully authenticate or connect. For example, when connecting to a Cisco VPN server, --useragent 'AnyConnect Windows 4.10.06079' or --useragent 'Cisco AnyConnect VPN Agent for Windows 2.2.0133', or when connecting to a Pulse server, --useragent 'Pulse-Secure/9.1.11.6725'.</p> </dd> 
<dt><b>--version-string=STRING</b></dt> 
<dd>Use <i>STRING</i> as the software version reported to the head end. (e.g. --version-string '2.2.0133')</dd> 
<dt><b>--local-hostname=STRING</b></dt> 
<dd>Use <i>STRING</i> as 'X-CSTP-Hostname:' field value in HTTP header. For example --local-hostname 'mypc', will advertise the value 'mypc' as the suggested hostname to point to the provided IP address.</dd> 
<dt><b>--os=STRING</b></dt> 
<dd>OS type to report to gateway. Recognized values are: <b>linux</b>, <b>linux-64</b>, <b>win</b>, <b>mac-intel</b>, <b>android</b>, <b>apple-ios</b>. Reporting a different OS type may affect the dynamic access policy (DAP) applied to the VPN session. If the gateway requires CSD, it will also cause the corresponding CSD trojan binary to be downloaded, so you may need to use <b>--csd-wrapper</b> if this code is not executable on the local machine.</dd>
</dl> <h2>SIGNALS</h2>
<p>In the data phase of the connection, the following signals are handled:</p>
<dl> 
<dt><b>SIGINT / SIGTERM</b></dt> 
<dd>performs a clean shutdown by logging the session off, disconnecting from the gateway, and running the vpnc-script to restore the network configuration.</dd> 
<dt><b>SIGHUP</b></dt> 
<dd>disconnects from the gateway and runs the vpnc-script, but does not log the session off; this allows for reconnection later using <b>--cookie</b>.</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>writes progress message with detailed connection information and statistics.</dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>forces an immediate disconnection and reconnection; this can be used to quickly recover from LAN IP address changes.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>See <b>https://www.infradead.org/openconnect/contribute.html</b> for various features that we wish OpenConnect had, and <b>https://www.infradead.org/openconnect/protocols.html</b> for information on the quirks and limitations of the individual VPN protocols.</p> <h2>SEE ALSO</h2>
<p><b>ocserv</b>(8)</p>
 <h2>AUTHORS</h2>
<p>David Woodhouse &lt;dwmw2@infradead.org&gt;</p>
