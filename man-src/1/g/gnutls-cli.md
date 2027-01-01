---
title: "gnutls-cli(1)"
name: "gnutls-cli"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnutls-cli/"
description: "gnutls-cli – GnuTLS client"
---

<p><b>gnutls-cli</b> - GnuTLS client</p> <h2>SYNOPSIS</h2>
<p>gnutls-cli [-flags] [-flag [value]] [--option-name[[=| ]value]] [hostname]</p><p>Operands and options may be intermixed. They will be reordered.</p><h2>DESCRIPTION</h2>
<p>Simple client program to set up a TLS connection to some other computer. It sets up a TLS connection and forwards data from the standard input to the secured socket and vice versa. Note that this program is only meant for testing and diagnostic purposes. For more practical use-cases, consider using alternatives like GNU Wget.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>num</i>, <b>--debug</b>=<i>num</i></dt> 
<dd>Enable debugging. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 9999</pre> <p>Specifies the debug level.</p> </dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>More verbose output.  </dd> 
<dt><b>--tofu</b>, <b>--no-tofu</b></dt> 
<dd>Enable trust on first use authentication. The <i>no-tofu</i> form will disable the option. <p>This option will, in addition to certificate authentication, perform authentication based on previously seen public keys, a model similar to SSH authentication. Note that when tofu is specified (PKI) and DANE authentication will become advisory to assist the public key acceptance process.</p> </dd> 
<dt><b>--strict-tofu</b>, <b>--no-strict-tofu</b></dt> 
<dd>Fail to connect if a certificate is unknown or a known certificate has changed. The <i>no-strict-tofu</i> form will disable the option. <p>This option will perform authentication as with option --tofu; however, no questions shall be asked whatsoever, neither to accept an unknown certificate nor a changed one.</p> </dd> 
<dt><b>--dane</b>, <b>--no-dane</b></dt> 
<dd>Enable DANE certificate verification (DNSSEC). The <i>no-dane</i> form will disable the option. <p>This option will, in addition to certificate authentication using the trusted CAs, verify the server certificates using on the DANE information available via DNSSEC.</p> </dd> 
<dt><b>--local-dns</b>, <b>--no-local-dns</b></dt> 
<dd>Use the local DNS server for DNSSEC resolving. The <i>no-local-dns</i> form will disable the option. <p>This option will use the local DNS server for DNSSEC. This is disabled by default due to many servers not allowing DNSSEC.</p> </dd> 
<dt><b>--ca-verification</b>, <b>--no-ca-verification</b></dt> 
<dd>Enable CA certificate verification. The <i>no-ca-verification</i> form will disable the option. This option is enabled by default. <p>This option can be used to enable or disable CA certificate verification. It is to be used with the --dane or --tofu options.</p> </dd> 
<dt><b>--ocsp</b>, <b>--no-ocsp</b></dt> 
<dd>Enable OCSP certificate verification. The <i>no-ocsp</i> form will disable the option. <p>This option will enable verification of the peer's certificate using ocsp</p> </dd> 
<dt><b>-r</b>, <b>--resume</b></dt> 
<dd>Establish a session and resume. <p>Connect, establish a session, reconnect and resume.</p> </dd> 
<dt><b>--earlydata</b>=<i>str</i></dt> 
<dd>Send early data on resumption from the specified file.  </dd> 
<dt><b>-e</b>, <b>--rehandshake</b></dt> 
<dd>Establish a session and rehandshake. <p>Connect, establish a session and rehandshake immediately.</p> </dd> 
<dt><b>--sni-hostname</b>=<i>str</i></dt> 
<dd>Server's hostname for server name indication extension. <p>Set explicitly the server name used in the TLS server name indication extension. That is useful when testing with servers setup on different DNS name than the intended. If not specified, the provided hostname is used. Even with this option server certificate verification still uses the hostname passed on the main commandline. Use --verify-hostname to change this.</p> </dd> 
<dt><b>--verify-hostname</b>=<i>str</i></dt> 
<dd>Server's hostname to use for validation. <p>Set explicitly the server name to be used when validating the server's certificate.</p> </dd> 
<dt><b>-s</b>, <b>--starttls</b></dt> 
<dd>Connect, establish a plain session and start TLS. <p>The TLS session will be initiated when EOF or a SIGALRM is received.</p> </dd> 
<dt><b>--app-proto</b></dt> 
<dd>This is an alias for the <i>--starttls-proto</i> option.</dd> 
<dt><b>--starttls-proto</b>=<i>str</i></dt> 
<dd>The application protocol to be used to obtain the server's certificate (https, ftp, smtp, imap, ldap, xmpp, lmtp, pop3, nntp, sieve, postgres). This option must not appear in combination with any of the following options: starttls. <p>Specify the application layer protocol for STARTTLS. If the protocol is supported, gnutls-cli will proceed to the TLS negotiation.</p> </dd> 
<dt><b>--starttls-name</b>=<i>str</i></dt> 
<dd>The hostname presented to the application protocol for STARTTLS (for smtp, xmpp, lmtp). This option must not appear in combination with any of the following options: starttls. This option must appear in combination with the following options: starttls-proto. <p>Specify the hostname presented to the application protocol for STARTTLS.</p> </dd> 
<dt><b>-u</b>, <b>--udp</b></dt> 
<dd>Use DTLS (datagram TLS) over UDP.  </dd> 
<dt><b>--mtu</b>=<i>num</i></dt> 
<dd>Set MTU for datagram TLS. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 17000</pre>  </dd> 
<dt><b>--crlf</b></dt> 
<dd>Send CR LF instead of LF.  </dd> 
<dt><b>--fastopen</b></dt> 
<dd>Enable TCP Fast Open.  </dd> 
<dt><b>--x509fmtder</b></dt> 
<dd>Use DER format for certificates to read from.  </dd> 
<dt><b>--print-cert</b></dt> 
<dd>Print peer's certificate in PEM format.  </dd> 
<dt><b>--save-cert</b>=<i>str</i></dt> 
<dd>Save the peer's certificate chain in the specified file in PEM format.  </dd> 
<dt><b>--save-ocsp</b>=<i>str</i></dt> 
<dd>Save the peer's OCSP status response in the provided file. This option must not appear in combination with any of the following options: save-ocsp-multi.  </dd> 
<dt><b>--save-ocsp-multi</b>=<i>str</i></dt> 
<dd>Save all OCSP responses provided by the peer in this file. This option must not appear in combination with any of the following options: save-ocsp. <p>The file will contain a list of PEM encoded OCSP status responses if any were provided by the peer, starting with the one for the peer's server certificate.</p> </dd> 
<dt><b>--save-server-trace</b>=<i>str</i></dt> 
<dd>Save the server-side TLS message trace in the provided file.  </dd> 
<dt><b>--save-client-trace</b>=<i>str</i></dt> 
<dd>Save the client-side TLS message trace in the provided file.  </dd> 
<dt><b>--dh-bits</b>=<i>num</i></dt> 
<dd>The minimum number of bits allowed for DH. This option takes an integer number as its argument. <p>This option sets the minimum number of bits allowed for a Diffie-Hellman key exchange. You may want to lower the default value if the peer sends a weak prime and you get an connection error with unacceptable prime.</p> </dd> 
<dt><b>--priority</b>=<i>str</i></dt> 
<dd>Priorities string. <p>TLS algorithms and protocols to enable. You can use predefined sets of ciphersuites such as PERFORMANCE, NORMAL, PFS, SECURE128, SECURE256. The default is NORMAL.</p> <p>Check the GnuTLS manual on section “Priority strings” for more information on the allowed keywords</p> </dd> 
<dt><b>--x509cafile</b>=<i>str</i></dt> 
<dd>Certificate file or PKCS #11 URL to use.  </dd> 
<dt><b>--x509crlfile</b>=<i>file</i></dt> 
<dd>CRL file to use.  </dd> 
<dt><b>--x509keyfile</b>=<i>str</i></dt> 
<dd>X.509 key file or PKCS #11 URL to use.  </dd> 
<dt><b>--x509certfile</b>=<i>str</i></dt> 
<dd>X.509 Certificate file or PKCS #11 URL to use. This option must appear in combination with the following options: x509keyfile.  </dd> 
<dt><b>--rawpkkeyfile</b>=<i>str</i></dt> 
<dd>Private key file (PKCS #8 or PKCS #12) or PKCS #11 URL to use. <p>In order to instruct the application to negotiate raw public keys one must enable the respective certificate types via the priority strings (i.e. CTYPE-CLI-* and CTYPE-SRV-* flags).</p> <p>Check the GnuTLS manual on section “Priority strings” for more information on how to set certificate types.</p> </dd> 
<dt><b>--rawpkfile</b>=<i>str</i></dt> 
<dd>Raw public-key file to use. This option must appear in combination with the following options: rawpkkeyfile. <p>In order to instruct the application to negotiate raw public keys one must enable the respective certificate types via the priority strings (i.e. CTYPE-CLI-* and CTYPE-SRV-* flags).</p> <p>Check the GnuTLS manual on section “Priority strings” for more information on how to set certificate types.</p> </dd> 
<dt><b>--srpusername</b>=<i>str</i></dt> 
<dd>SRP username to use.  </dd> 
<dt><b>--srppasswd</b>=<i>str</i></dt> 
<dd>SRP password to use.  </dd> 
<dt><b>--pskusername</b>=<i>str</i></dt> 
<dd>PSK username to use.  </dd> 
<dt><b>--pskkey</b>=<i>str</i></dt> 
<dd>PSK key (in hex) to use.  </dd> 
<dt><b>-p</b> <i>str</i>, <b>--port</b>=<i>str</i></dt> 
<dd>The port or service to connect to.  </dd> 
<dt><b>--insecure</b></dt> 
<dd>Don't abort program if server certificate can't be validated.  </dd> 
<dt><b>--verify-allow-broken</b></dt> 
<dd>Allow broken algorithms, such as MD5 for certificate verification.  </dd> 
<dt><b>--ranges</b></dt> 
<dd>Use length-hiding padding to prevent traffic analysis. <p>When possible (e.g., when using CBC ciphersuites), use length-hiding padding to prevent traffic analysis.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--benchmark-ciphers</b></dt> 
<dd>Benchmark individual ciphers. <p>By default the benchmarked ciphers will utilize any capabilities of the local CPU to improve performance. To test against the raw software implementation set the environment variable GNUTLS_CPUID_OVERRIDE to 0x1.</p> </dd> 
<dt><b>--benchmark-tls-kx</b></dt> 
<dd>Benchmark TLS key exchange methods.  </dd> 
<dt><b>--benchmark-tls-ciphers</b></dt> 
<dd>Benchmark TLS ciphers. <p>By default the benchmarked ciphers will utilize any capabilities of the local CPU to improve performance. To test against the raw software implementation set the environment variable GNUTLS_CPUID_OVERRIDE to 0x1.</p> </dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Print a list of the supported algorithms and modes. This option must not appear in combination with any of the following options: port. <p>Print a list of the supported algorithms and modes. If a priority string is given then only the enabled ciphersuites are shown.</p> </dd> 
<dt><b>--priority-list</b></dt> 
<dd>Print a list of the supported priority strings. <p>Print a list of the supported priority strings. The ciphersuites corresponding to each priority string can be examined using -l -p.</p> </dd> 
<dt><b>--noticket</b></dt> 
<dd>Don't allow session tickets. <p>Disable the request of receiving of session tickets under TLS1.2 or earlier</p> </dd> 
<dt><b>--srtp-profiles</b>=<i>str</i></dt> 
<dd>Offer SRTP profiles.  </dd> 
<dt><b>--alpn</b>=<i>str</i></dt> 
<dd>Application layer protocol. This option may appear an unlimited number of times. <p>This option will set and enable the Application Layer Protocol Negotiation (ALPN) in the TLS protocol.</p> </dd> 
<dt><b>--compress-cert</b>=<i>str</i></dt> 
<dd>Compress certificate. This option may appear an unlimited number of times. <p>This option sets a supported compression method for certificate compression.</p> </dd> 
<dt><b>-b</b>, <b>--heartbeat</b></dt> 
<dd>Activate heartbeat support.  </dd> 
<dt><b>--recordsize</b>=<i>num</i></dt> 
<dd>The maximum record size to advertise. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 4096</pre>  </dd> 
<dt><b>--disable-sni</b></dt> 
<dd>Do not send a Server Name Indication (SNI).  </dd> 
<dt><b>--disable-extensions</b></dt> 
<dd>Disable all the TLS extensions. <p>This option disables all TLS extensions. Deprecated option. Use the priority string.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--single-key-share</b></dt> 
<dd>Send a single key share under TLS1.3. <p>This option switches the default mode of sending multiple key shares, to send a single one (the top one).</p> </dd> 
<dt><b>--post-handshake-auth</b></dt> 
<dd>Enable post-handshake authentication under TLS1.3. <p>This option enables post-handshake authentication when under TLS1.3.</p> </dd> 
<dt><b>--inline-commands</b></dt> 
<dd>Inline commands of the form ^&lt;cmd&gt;^. <p>Enable inline commands of the form ^&lt;cmd&gt;^. The inline commands are expected to be in a line by themselves. The available commands are: resume, rekey1 (local rekey), rekey (rekey on both peers) and renegotiate.</p> </dd> 
<dt><b>--inline-commands-prefix</b>=<i>str</i></dt> 
<dd>Change the default delimiter for inline commands. <p>Change the default delimiter (^) used for inline commands. The delimiter is expected to be a single US-ASCII character (octets 0 - 127). This option is only relevant if inline commands are enabled via the inline-commands option</p> </dd> 
<dt><b>--provider</b>=<i>file</i></dt> 
<dd>Specify the PKCS #11 provider library. <p>This will override the default options in /etc/gnutls/pkcs11.conf</p> </dd> 
<dt><b>--fips140-mode</b></dt> 
<dd>Reports the status of the FIPS140-2 mode in gnutls library.  </dd> 
<dt><b>--list-config</b></dt> 
<dd>Reports the configuration of the library.  </dd> 
<dt><b>--logfile</b>=<i>str</i></dt> 
<dd>Redirect informational messages to a specific file. <p>Redirect informational messages to a specific file. The file may be /dev/null also to make the gnutls client quiet to use it in piped server connections where only the server communication may appear on stdout.</p> </dd> 
<dt><b>--keymatexport</b>=<i>str</i></dt> 
<dd>Label used for exporting keying material.  </dd> 
<dt><b>--keymatexportsize</b>=<i>num</i></dt> 
<dd>Size of the exported keying material. This option takes an integer number as its argument.  </dd> 
<dt><b>--waitresumption</b></dt> 
<dd>Block waiting for the resumption data under TLS1.3. <p>This option makes the client to block waiting for the resumption data under TLS1.3. The option has effect only when --resume is provided.</p> </dd> 
<dt><b>--ca-auto-retrieve</b>, <b>--no-ca-auto-retrieve</b></dt> 
<dd>Enable automatic retrieval of missing CA certificates. The <i>no-ca-auto-retrieve</i> form will disable the option. <p>This option enables the client to automatically retrieve the missing intermediate CA certificates in the certificate chain, based on the Authority Information Access (AIA) extension.</p> </dd> 
<dt><b>--attime</b>=<i>timestamp</i></dt> 
<dd>Perform validation at the timestamp instead of the system time. <p>timestamp is an instance in time encoded as Unix time or in a human <br/> readable timestring such as &quot;29 Feb 2004&quot;, &quot;2004-02-29&quot;. Full documentation available at &lt;https://www.gnu.org/software/coreutils/manual/html_node/Date-input-formats.html&gt; or locally via info '(coreutils) date invocation'.</p> </dd> 
<dt><b>-v</b> <i>arg</i>, <b>--version</b>=<i>arg</i></dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.   </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>Connecting using PSK authentication</b> <br/> To connect to a server using PSK authentication, you need to enable the choice of PSK by using a cipher priority parameter such as in the example below. <br/> <br/>
</p>
<pre>$ ./gnutls-cli -p 5556 localhost --pskusername psk_identity     --pskkey 88f3824b3e5659f52d00e959bacab954b6540344     --priority NORMAL:-KX-ALL:+ECDHE-PSK:+DHE-PSK:+PSK
Resolving 'localhost'...
Connecting to '127.0.0.1:5556'...
- PSK authentication.
- Version: TLS1.1
- Key Exchange: PSK
- Cipher: AES-128-CBC
- MAC: SHA1
- Compression: NULL
- Handshake was completed
    
- Simple Client Mode:
</pre>
<p>By keeping the --pskusername parameter and removing the --pskkey parameter, it will query only for the password during the handshake.</p>
<p><b>Connecting using raw public-key authentication</b> <br/> To connect to a server using raw public-key authentication, you need to enable the option to negotiate raw public-keys via the priority strings such as in the example below. <br/> <br/>
</p>
<pre>$ ./gnutls-cli -p 5556 localhost --priority NORMAL:-CTYPE-CLI-ALL:+CTYPE-CLI-RAWPK     --rawpkkeyfile cli.key.pem     --rawpkfile cli.rawpk.pem
Processed 1 client raw public key pair...
Resolving 'localhost'...
Connecting to '127.0.0.1:5556'...
- Successfully sent 1 certificate(s) to server.
- Server has requested a certificate.
- Certificate type: X.509
- Got a certificate list of 1 certificates.
- Certificate[0] info:
 - skipped
- Description: (TLS1.3-Raw Public Key-X.509)-(ECDHE-SECP256R1)-(RSA-PSS-RSAE-SHA256)-(AES-256-GCM)
- Options:
- Handshake was completed
    
- Simple Client Mode:
</pre>
<p><b>Connecting to STARTTLS services</b></p>
<p>You could also use the client to connect to services with starttls capability. <br/> <br/>
</p>
<pre>$ gnutls-cli --starttls-proto smtp --port 25 localhost
</pre>
<p><b>Listing ciphersuites in a priority string</b> <br/> To list the ciphersuites in a priority string: <br/> <br/>
</p>
<pre>$ ./gnutls-cli --priority SECURE192 -l
Cipher suites for SECURE192
TLS_ECDHE_ECDSA_AES_256_CBC_SHA384         0xc0, 0x24	TLS1.2
TLS_ECDHE_ECDSA_AES_256_GCM_SHA384         0xc0, 0x2e	TLS1.2
TLS_ECDHE_RSA_AES_256_GCM_SHA384           0xc0, 0x30	TLS1.2
TLS_DHE_RSA_AES_256_CBC_SHA256             0x00, 0x6b	TLS1.2
TLS_DHE_DSS_AES_256_CBC_SHA256             0x00, 0x6a	TLS1.2
TLS_RSA_AES_256_CBC_SHA256                 0x00, 0x3d	TLS1.2

Certificate types: CTYPE-X.509
Protocols: VERS-TLS1.2, VERS-TLS1.1, VERS-TLS1.0, VERS-SSL3.0, VERS-DTLS1.0
Compression: COMP-NULL
Elliptic curves: CURVE-SECP384R1, CURVE-SECP521R1
PK-signatures: SIGN-RSA-SHA384, SIGN-ECDSA-SHA384, SIGN-RSA-SHA512, SIGN-ECDSA-SHA512
</pre>
<p><b>Connecting using a PKCS #11 token</b> <br/> To connect to a server using a certificate and a private key present in a PKCS #11 token you need to substitute the PKCS 11 URLs in the x509certfile and x509keyfile parameters.</p>
<p>Those can be found using &quot;p11tool --list-tokens&quot; and then listing all the objects in the needed token, and using the appropriate. <br/> <br/>
</p>
<pre>$ p11tool --list-tokens

Token 0:
	URL: pkcs11:model=PKCS15;manufacturer=MyMan;serial=1234;token=Test
	Label: Test
	Manufacturer: EnterSafe
	Model: PKCS15
	Serial: 1234

$ p11tool --login --list-certs &quot;pkcs11:model=PKCS15;manufacturer=MyMan;serial=1234;token=Test&quot;

Object 0:
	URL: pkcs11:model=PKCS15;manufacturer=MyMan;serial=1234;token=Test;object=client;type=cert
	Type: X.509 Certificate
	Label: client
	ID: 2a:97:0d:58:d1:51:3c:23:07:ae:4e:0d:72:26:03:7d:99:06:02:6a

$ MYCERT=&quot;pkcs11:model=PKCS15;manufacturer=MyMan;serial=1234;token=Test;object=client;type=cert&quot;
$ MYKEY=&quot;pkcs11:model=PKCS15;manufacturer=MyMan;serial=1234;token=Test;object=client;type=private&quot;
$ export MYCERT MYKEY

$ gnutls-cli www.example.com --x509keyfile $MYKEY --x509certfile $MYCERT
</pre><p>Notice that the private key only differs from the certificate in the type.</p><h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnutls-cli-debug(1), gnutls-serv(1)</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020-2023 Free Software Foundation, and others all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later</p> <h2>BUGS</h2>
<p>Please send bug reports to: bugs@gnutls.org</p>
