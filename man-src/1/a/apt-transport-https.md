---

title: "apt-transport-https(1)"
name: "apt-transport-https"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apt-transport-https/"
description: "apt-transport-https – APT transport for downloading via the HTTP Secure protocol (HTTPS)"
---

<p>apt-transport-https – APT transport for downloading via the HTTP Secure protocol (HTTPS)</p> <h2>DESCRIPTION</h2>
<p>This APT transport allows the use of repositories accessed via the HTTP Secure protocol (HTTPS), also referred to as HTTP over TLS. It is available by default since apt 1.5 and was available before that in the package apt-transport-https. Note that a transport is never called directly by a user but used by APT tools based on user configuration.</p>
<p>HTTP is by itself an unencrypted transport protocol (compare <b><a href="/docs/linux/man/1-apt-transport-http/">apt-transport-http</a></b>(1)), which, as indicated by the appended S, is wrapped in an encrypted layer known as Transport Layer Security (TLS) to provide end-to-end encryption. A sufficiently capable attacker can still observe the communication partners and deeper analysis of the encrypted communication might still reveal important details. An overview over available alternative transport methods is given in <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5).</p> <h2>OPTIONS</h2>
<p>The HTTPS protocol is based on the HTTP protocol, so all options supported by <b><a href="/docs/linux/man/1-apt-transport-http/">apt-transport-http</a></b>(1) are also available via Acquire::https and will default to the same values specified for Acquire::http. This manpage will only document the options <i>unique to https</i>.</p> <h3>Server credentials</h3>
<p>By default all certificates trusted by the system (see ca-certificates package) are used for the verification of the server certificate. An alternative certificate authority (CA) can be configured with the Acquire::https::CAInfo option and its host-specific option Acquire::https::<i>host</i>::CAInfo. The CAInfo option specifies a file made up of CA certificates (in PEM format) concatenated together to create the chain which APT should use to verify the path from your self-signed root certificate. If the remote server provides the whole chain during the exchange, the file need only contain the root certificate. Otherwise, the whole chain is required. If you need to support multiple authorities, the only way is to concatenate everything.</p>
<p>A custom certificate revocation list (CRL) can be configured with the options Acquire::https::CRLFile and Acquire::https::<i>host</i>::CRLFile. As with the previous option, a file in PEM format needs to be specified.</p> <h3>Disabling security</h3>
<p>During server authentication, if certificate verification fails for some reason (expired, revoked, man in the middle, etc.), the connection fails. This is obviously what you want in all cases and what the default value (true) of the option Acquire::https::Verify-Peer and its host-specific variant provides. If you know <i>exactly</i> what you are doing, setting this option to &quot;false&quot; allows you to skip peer certificate verification and make the exchange succeed. Again, this option is for debugging or testing purposes only as it removes all security provided by the use of HTTPS.</p>
<p>Similarly the option Acquire::https::Verify-Host and its host-specific variant can be used to deactivate a security feature: The certificate provided by the server includes the identity of the server which should match the DNS name used to access it. By default, as requested by RFC 2818, the name of the mirror is checked against the identity found in the certificate. This default behavior is safe and should not be changed, but if you know that the server you are using has a DNS name which does not match the identity in its certificate, you can set the option to &quot;false&quot;, which will prevent the comparison from being performed.</p> <h3>Client authentication</h3>
<p>Besides supporting password-based authentication (see <b><a href="/docs/linux/man/5-apt_auth-conf/">apt_auth.conf</a></b>(5)) HTTPS also supports authentication based on client certificates via Acquire::https::SSLCert and Acquire::https::SSLKey. These should be set respectively to the filename of the X.509 client certificate and the associated (unencrypted) private key, both in PEM format. In practice the use of the host-specific variants of both options is highly recommended.</p> <h2>EXAMPLES</h2> <pre>Acquire::https {
	Proxy::example.org &quot;DIRECT&quot;;
	Proxy &quot;socks5h://apt:pass@127.0.0.1:9050&quot;;
	Proxy-Auto-Detect &quot;/usr/local/bin/apt-https-proxy-auto-detect&quot;;
	No-Cache &quot;true&quot;;
	Max-Age &quot;3600&quot;;
	No-Store &quot;true&quot;;
	Timeout &quot;10&quot;;
	Dl-Limit &quot;42&quot;;
	Pipeline-Depth &quot;0&quot;;
	AllowRedirect &quot;false&quot;;
	User-Agent &quot;My APT-HTTPS&quot;;
	SendAccept &quot;false&quot;;
	CAInfo &quot;/path/to/ca/certs.pem&quot;;
	CRLFile &quot;/path/to/all/crl.pem&quot;;
	Verify-Peer &quot;true&quot;;
	broken.example.org::Verify-Host &quot;false&quot;;
	example.org::SSLCert &quot;/path/to/client/cert.pem&quot;;
	example.org::SSLKey &quot;/path/to/client/key.pem&quot;
};</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-apt-transport-http/">apt-transport-http</a></b>(1) <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) <b><a href="/docs/linux/man/5-apt_auth-conf/">apt_auth.conf</a></b>(5) <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5)</p> <h2>BUGS</h2>
<p><b>APT bug page</b>[1]. If you wish to report a bug in APT, please see /usr/share/doc/debian/bug-reporting.txt or the <b>reportbug</b>(1) command.</p> <h2>AUTHOR</h2>
<p><b>APT team</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>APT bug page</dd>
</dl>
<p>https://bugs.debian.org/src:apt</p>
