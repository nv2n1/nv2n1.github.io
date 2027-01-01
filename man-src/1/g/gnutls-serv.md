---
title: "gnutls-serv(1)"
name: "gnutls-serv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnutls-serv/"
description: "gnutls-serv – GnuTLS server"
---

<p><b>gnutls-serv</b> - GnuTLS server</p> <h2>SYNOPSIS</h2>
<p>gnutls-serv [-flags] [-flag [value]] [--option-name[[=| ]value]]</p><p>All arguments must be options.</p><h2>DESCRIPTION</h2>
<p>Server program that listens to incoming TLS connections. Note that this program is only meant for testing and diagnostic purposes.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>num</i>, <b>--debug</b>=<i>num</i></dt> 
<dd>Enable debugging. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 9999</pre> <p>Specifies the debug level.</p> </dd> 
<dt><b>--sni-hostname</b>=<i>str</i></dt> 
<dd>Server's hostname for server name extension. <p>Server name of type host_name that the server will recognise as its own. If the server receives client hello with different name, it will send a warning-level unrecognized_name alert.</p> </dd> 
<dt><b>--sni-hostname-fatal</b></dt> 
<dd>Send fatal alert on sni-hostname mismatch.  </dd> 
<dt><b>--alpn</b>=<i>str</i></dt> 
<dd>Specify ALPN protocol to be enabled by the server. This option may appear an unlimited number of times. <p>Specify the (textual) ALPN protocol for the server to use.</p> </dd> 
<dt><b>--alpn-fatal</b></dt> 
<dd>Send fatal alert on non-matching ALPN name.  </dd> 
<dt><b>--noticket</b></dt> 
<dd>Don't accept session tickets.  </dd> 
<dt><b>--earlydata</b></dt> 
<dd>Accept early data.  </dd> 
<dt><b>--maxearlydata</b>=<i>num</i></dt> 
<dd>The maximum early data size to accept. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 1 through 2147483648</pre>  </dd> 
<dt><b>--nocookie</b></dt> 
<dd>Don't require cookie on DTLS sessions.  </dd> 
<dt><b>-g</b>, <b>--generate</b></dt> 
<dd>Generate Diffie-Hellman parameters.  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress some messages.  </dd> 
<dt><b>--nodb</b></dt> 
<dd>Do not use a resumption database.  </dd> 
<dt><b>--http</b></dt> 
<dd>Act as an HTTP server.  </dd> 
<dt><b>--echo</b></dt> 
<dd>Act as an Echo server.  </dd> 
<dt><b>--crlf</b></dt> 
<dd>Do not replace CRLF by LF in Echo server mode.  </dd> 
<dt><b>-u</b>, <b>--udp</b></dt> 
<dd>Use DTLS (datagram TLS) over UDP.  </dd> 
<dt><b>--mtu</b>=<i>num</i></dt> 
<dd>Set MTU for datagram TLS. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 17000</pre>  </dd> 
<dt><b>--srtp-profiles</b>=<i>str</i></dt> 
<dd>Offer SRTP profiles.  </dd> 
<dt><b>-a</b>, <b>--disable-client-cert</b></dt> 
<dd>Do not request a client certificate. This option must not appear in combination with any of the following options: require-client-cert.  </dd> 
<dt><b>-r</b>, <b>--require-client-cert</b></dt> 
<dd>Require a client certificate. <p>This option before 3.6.0 used to imply --verify-client-cert. Since 3.6.0 it will no longer verify the certificate by default.</p> </dd> 
<dt><b>--verify-client-cert</b></dt> 
<dd>If a client certificate is sent then verify it. <p>Do not require, but if a client certificate is sent then verify it and close the connection if invalid.</p> </dd> 
<dt><b>--compress-cert</b>=<i>str</i></dt> 
<dd>Compress certificate. This option may appear an unlimited number of times. <p>This option sets a supported compression method for certificate compression.</p> </dd> 
<dt><b>-b</b>, <b>--heartbeat</b></dt> 
<dd>Activate heartbeat support. <p>Regularly ping client via heartbeat extension messages</p> </dd> 
<dt><b>--x509fmtder</b></dt> 
<dd>Use DER format for certificates to read from.  </dd> 
<dt><b>--priority</b>=<i>str</i></dt> 
<dd>Priorities string. <p>TLS algorithms and protocols to enable. You can use predefined sets of ciphersuites such as PERFORMANCE, NORMAL, SECURE128, SECURE256. The default is NORMAL.</p> <p>Check the GnuTLS manual on section “Priority strings” for more information on allowed keywords</p> </dd> 
<dt><b>--dhparams</b>=<i>file</i></dt> 
<dd>DH params file to use.  </dd> 
<dt><b>--x509cafile</b>=<i>str</i></dt> 
<dd>Certificate file or PKCS #11 URL to use.  </dd> 
<dt><b>--x509crlfile</b>=<i>file</i></dt> 
<dd>CRL file to use.  </dd> 
<dt><b>--pgpkeyfile</b>=<i>file</i></dt> 
<dd>PGP Key file to use.  <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--x509keyfile</b>=<i>str</i></dt> 
<dd>X.509 key file or PKCS #11 URL to use. This option may appear an unlimited number of times. <p>Specify the private key file or URI to use; it must correspond to the certificate specified in --x509certfile. Multiple keys and certificates can be specified with this option and in that case each occurrence of keyfile must be followed by the corresponding x509certfile or vice-versa.</p> </dd> 
<dt><b>--x509certfile</b>=<i>str</i></dt> 
<dd>X.509 Certificate file or PKCS #11 URL to use. This option may appear an unlimited number of times. <p>Specify the certificate file or URI to use; it must correspond to the key specified in --x509keyfile. Multiple keys and certificates can be specified with this option and in that case each occurrence of keyfile must be followed by the corresponding x509certfile or vice-versa.</p> </dd> 
<dt><b>--x509dsakeyfile</b></dt> 
<dd>This is an alias for the <i>--x509keyfile</i> option. <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--x509dsacertfile</b></dt> 
<dd>This is an alias for the <i>--x509certfile</i> option. <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--x509ecckeyfile</b></dt> 
<dd>This is an alias for the <i>--x509keyfile</i> option. <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--x509ecccertfile</b></dt> 
<dd>This is an alias for the <i>--x509certfile</i> option. <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--rawpkkeyfile</b>=<i>str</i></dt> 
<dd>Private key file (PKCS #8 or PKCS #12) or PKCS #11 URL to use. This option may appear an unlimited number of times. <p>Specify the private key file or URI to use; it must correspond to the raw public-key specified in --rawpkfile. Multiple key pairs can be specified with this option and in that case each occurrence of keyfile must be followed by the corresponding rawpkfile or vice-versa.</p> <p>In order to instruct the application to negotiate raw public keys one must enable the respective certificate types via the priority strings (i.e. CTYPE-CLI-* and CTYPE-SRV-* flags).</p> <p>Check the GnuTLS manual on section “Priority strings” for more information on how to set certificate types.</p> </dd> 
<dt><b>--rawpkfile</b>=<i>str</i></dt> 
<dd>Raw public-key file to use. This option may appear an unlimited number of times. This option must appear in combination with the following options: rawpkkeyfile. <p>Specify the raw public-key file to use; it must correspond to the private key specified in --rawpkkeyfile. Multiple key pairs can be specified with this option and in that case each occurrence of keyfile must be followed by the corresponding rawpkfile or vice-versa.</p> <p>In order to instruct the application to negotiate raw public keys one must enable the respective certificate types via the priority strings (i.e. CTYPE-CLI-* and CTYPE-SRV-* flags).</p> <p>Check the GnuTLS manual on section “Priority strings” for more information on how to set certificate types.</p> </dd> 
<dt><b>--srppasswd</b>=<i>file</i></dt> 
<dd>SRP password file to use.  </dd> 
<dt><b>--srppasswdconf</b>=<i>file</i></dt> 
<dd>SRP password configuration file to use.  </dd> 
<dt><b>--pskpasswd</b>=<i>file</i></dt> 
<dd>PSK password file to use.  </dd> 
<dt><b>--pskhint</b>=<i>str</i></dt> 
<dd>PSK identity hint to use.  </dd> 
<dt><b>--ocsp-response</b>=<i>str</i></dt> 
<dd>The OCSP response to send to client. This option may appear an unlimited number of times. <p>If the client requested an OCSP response, return data from this file to the client.</p> </dd> 
<dt><b>--ignore-ocsp-response-errors</b></dt> 
<dd>Ignore any errors when setting the OCSP response. <p>That option instructs gnutls to not attempt to match the provided OCSP responses with the certificates.</p> </dd> 
<dt><b>-p</b> <i>num</i>, <b>--port</b>=<i>num</i></dt> 
<dd>The port to connect to. This option takes an integer number as its argument.  </dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Print a list of the supported algorithms and modes. <p>Print a list of the supported algorithms and modes. If a priority string is given then only the enabled ciphersuites are shown.</p> </dd> 
<dt><b>--provider</b>=<i>file</i></dt> 
<dd>Specify the PKCS #11 provider library. <p>This will override the default options in /etc/gnutls/pkcs11.conf</p> </dd> 
<dt><b>--keymatexport</b>=<i>str</i></dt> 
<dd>Label used for exporting keying material.  </dd> 
<dt><b>--keymatexportsize</b>=<i>num</i></dt> 
<dd>Size of the exported keying material. This option takes an integer number as its argument.  </dd> 
<dt><b>--recordsize</b>=<i>num</i></dt> 
<dd>The maximum record size to advertise. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 16384</pre>  </dd> 
<dt><b>--httpdata</b>=<i>file</i></dt> 
<dd>The data used as HTTP response.  </dd> 
<dt><b>--timeout</b>=<i>num</i></dt> 
<dd>The timeout period for server. This option takes an integer number as its argument.  </dd> 
<dt><b>--attime</b>=<i>timestamp</i></dt> 
<dd>Perform validation at the timestamp instead of the system time. <p>timestamp is an instance in time encoded as Unix time or in a human <br/> readable timestring such as &quot;29 Feb 2004&quot;, &quot;2004-02-29&quot;. Full documentation available at &lt;https://www.gnu.org/software/coreutils/manual/html_node/Date-input-formats.html&gt; or locally via info '(coreutils) date invocation'.</p> </dd> 
<dt><b>-v</b> <i>arg</i>, <b>--version</b>=<i>arg</i></dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Running your own TLS server based on GnuTLS can be useful when debugging clients and/or GnuTLS itself. This section describes how to use <b>gnutls-serv</b> as a simple HTTPS server.</p>
<p>The most basic server can be started as:</p>

<pre>gnutls-serv --http --priority &quot;NORMAL:+ANON-ECDH:+ANON-DH&quot;
</pre>
<p>It will only support anonymous ciphersuites, which many TLS clients refuse to use.</p>
<p>The next step is to add support for X.509. First we generate a CA:</p>

<pre>$ certtool --generate-privkey &gt; x509-ca-key.pem
$ echo 'cn = GnuTLS test CA' &gt; ca.tmpl
$ echo 'ca' &gt;&gt; ca.tmpl
$ echo 'cert_signing_key' &gt;&gt; ca.tmpl
$ certtool --generate-self-signed --load-privkey x509-ca-key.pem   --template ca.tmpl --outfile x509-ca.pem
</pre>
<p>Then generate a server certificate. Remember to change the dns_name value to the name of your server host, or skip that command to avoid the field.</p>

<pre>$ certtool --generate-privkey &gt; x509-server-key.pem
$ echo 'organization = GnuTLS test server' &gt; server.tmpl
$ echo 'cn = test.gnutls.org' &gt;&gt; server.tmpl
$ echo 'tls_www_server' &gt;&gt; server.tmpl
$ echo 'encryption_key' &gt;&gt; server.tmpl
$ echo 'signing_key' &gt;&gt; server.tmpl
$ echo 'dns_name = test.gnutls.org' &gt;&gt; server.tmpl
$ certtool --generate-certificate --load-privkey x509-server-key.pem   --load-ca-certificate x509-ca.pem --load-ca-privkey x509-ca-key.pem   --template server.tmpl --outfile x509-server.pem
</pre>
<p>For use in the client, you may want to generate a client certificate as well.</p>

<pre>$ certtool --generate-privkey &gt; x509-client-key.pem
$ echo 'cn = GnuTLS test client' &gt; client.tmpl
$ echo 'tls_www_client' &gt;&gt; client.tmpl
$ echo 'encryption_key' &gt;&gt; client.tmpl
$ echo 'signing_key' &gt;&gt; client.tmpl
$ certtool --generate-certificate --load-privkey x509-client-key.pem   --load-ca-certificate x509-ca.pem --load-ca-privkey x509-ca-key.pem   --template client.tmpl --outfile x509-client.pem
</pre>
<p>To be able to import the client key/certificate into some applications, you will need to convert them into a PKCS#12 structure. This also encrypts the security sensitive key with a password.</p>

<pre>$ certtool --to-p12 --load-ca-certificate x509-ca.pem   --load-privkey x509-client-key.pem --load-certificate x509-client.pem   --outder --outfile x509-client.p12
</pre>
<p>For icing, we'll create a proxy certificate for the client too.</p>

<pre>$ certtool --generate-privkey &gt; x509-proxy-key.pem
$ echo 'cn = GnuTLS test client proxy' &gt; proxy.tmpl
$ certtool --generate-proxy --load-privkey x509-proxy-key.pem   --load-ca-certificate x509-client.pem --load-ca-privkey x509-client-key.pem   --load-certificate x509-client.pem --template proxy.tmpl   --outfile x509-proxy.pem
</pre>
<p>Then start the server again:</p>

<pre>$ gnutls-serv --http             --x509cafile x509-ca.pem             --x509keyfile x509-server-key.pem             --x509certfile x509-server.pem
</pre>
<p>Try connecting to the server using your web browser. Note that the server listens to port 5556 by default.</p>
<p>While you are at it, to allow connections using ECDSA, you can also create a ECDSA key and certificate for the server. These credentials will be used in the final example below.</p>

<pre>$ certtool --generate-privkey --ecdsa &gt; x509-server-key-ecc.pem
$ certtool --generate-certificate --load-privkey x509-server-key-ecc.pem   --load-ca-certificate x509-ca.pem --load-ca-privkey x509-ca-key.pem   --template server.tmpl --outfile x509-server-ecc.pem
</pre>

<p>The next step is to add support for SRP authentication. This requires an SRP password file created with <b>srptool</b>. To start the server with SRP support:</p>

<pre>gnutls-serv --http --priority NORMAL:+SRP-RSA:+SRP             --srppasswdconf srp-tpasswd.conf             --srppasswd srp-passwd.txt
</pre>
<p>Let's also start a server with support for PSK. This would require a password file created with <b>psktool</b>.</p>

<pre>gnutls-serv --http --priority NORMAL:+ECDHE-PSK:+PSK             --pskpasswd psk-passwd.txt
</pre>
<p>If you want a server with support for raw public-keys we can also add these credentials. Note however that there is no identity information linked to these keys as is the case with regular x509 certificates. Authentication must be done via different means. Also we need to explicitly enable raw public-key certificates via the priority strings.</p>

<pre>gnutls-serv --http --priority NORMAL:+CTYPE-CLI-RAWPK:+CTYPE-SRV-RAWPK             --rawpkfile srv.rawpk.pem             --rawpkkeyfile srv.key.pem
</pre>

<p>Finally, we start the server with all the earlier parameters and you get this command:</p>

<pre>gnutls-serv --http --priority NORMAL:+PSK:+SRP:+CTYPE-CLI-RAWPK:+CTYPE-SRV-RAWPK             --x509cafile x509-ca.pem             --x509keyfile x509-server-key.pem             --x509certfile x509-server.pem             --x509keyfile x509-server-key-ecc.pem             --x509certfile x509-server-ecc.pem             --srppasswdconf srp-tpasswd.conf             --srppasswd srp-passwd.txt             --pskpasswd psk-passwd.txt             --rawpkfile srv.rawpk.pem             --rawpkkeyfile srv.key.pem
</pre> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnutls-cli-debug(1), gnutls-cli(1)</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020-2023 Free Software Foundation, and others all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later</p> <h2>BUGS</h2>
<p>Please send bug reports to: bugs@gnutls.org</p>
