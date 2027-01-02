---
title: "coap-server-mbedtls(5)"
name: "coap-server-mbedtls"
section: "5"
letter: "c"
url: "/docs/linux/man/5-coap-server-mbedtls/"
description: "coap-server, coap-server-gnutls, coap-server-mbedtls, coap-server-openssl, coap-server-notls – CoAP Server based on libcoap"
---

<p>coap-server, coap-server-gnutls, coap-server-mbedtls, coap-server-openssl, coap-server-notls – CoAP Server based on libcoap</p> <h2>SYNOPSIS</h2>
<p>coap-server [-a priority] [-b max_block_size] [-d max] [-e] [-f scheme://addr[:port] [-g group] [-l loss] [-p port] [-q tls_engine_conf_file] [-r] [-t] [-v num] [-w [port][,secure_port]] [-A address] [-E oscore_conf_file[,seq_file]] [-G group_if] [-L value] [-N] [-P scheme://addr[:port],[name1[,name2..]]] [-T max_token_size] [-U type] [-V num] [-X size] [[-h hint] [-i match_identity_file] [-k key] [-s match_psk_sni_file] [-u user] [-2]] [[-c certfile] [-j keyfile] [-n] [-C cafile] [-J pkcs11_pin] [-M rpk_file] [-R trust_casfile] [-S match_pki_sni_file]]</p><p>For coap-server versions that use libcoap compiled for different (D)TLS libraries, coap-server-notls, coap-server-gnutls, coap-server-openssl, coap-server-mbedtls or coap-server-tinydtls may be available. Otherwise, coap-server uses the default libcoap (D)TLS support.</p><h2>DESCRIPTION</h2>
<p><b>coap-server</b> is an example server for the 'Constrained Application Protocol` (RFC 7252).</p> <h2>OPTIONS - GENERAL</h2>
<p><b>-a</b> priority</p>
<p>Send logging output to syslog at <i>priority</i> (0-7) level.</p>
<p><b>-b</b> max_block_size</p>
<p>Maximum block size server supports (16, 32, 64, 128, 256, 512 or 1024) in bytes.</p>
<p><b>-d</b> max</p>
<p>Enable support for creation of dynamic resources when doing a PUT up to a limit of <i>max</i>. If <i>max</i> is reached, a 4.06 code is returned until one of the dynamic resources has been deleted.</p>
<p><b>-e</b></p>
<p>Echo back the data sent with a PUT.</p>
<p><b>-f</b> scheme://address[:port]</p>
<p>Act as a reverse proxy where scheme, address, optional port define how to connect to the internal server. Scheme is one of coap, coaps, coap+tcp, coaps+tcp, coap+ws, and coaps+ws. http(s) is not currently supported. This option can be repeated to provide multiple internal servers that are round-robin load balanced.</p>
<p><b>-g</b> group</p>
<p>Join specified multicast <i>group</i> on start up. <b>Note:</b> DTLS over multicast is not currently supported.</p>
<p><b>-l</b> list</p>
<p>Fail to send some datagrams specified by a comma separated list of numbers or number ranges (debugging only).</p>
<p><b>-l</b> loss%</p>
<p>Randomly failed to send datagrams with the specified probability - 100% all datagrams, 0% no datagrams (debugging only).</p>
<p><b>-p</b> port</p>
<p>The <i>port</i> on the given address will be listening for incoming connections. If (D)TLS is supported, then <i>port</i> + 1 will also be listened on for (D)TLS connections. The default port is 5683 if not given any other value.</p>
<p><b>-q</b> tls_engine_conf_file</p>
<p><i>tls_engine_conf_file</i> contains TLS ENGINE configuration. Only OpenSSL is currently supported. See <b>coap-tls-engine-conf</b>(5) for definitions.</p>
<p><b>-r</b></p>
<p>Enable multicast per resource support. If enabled, only <i>/</i>, <i>/async</i> and <i>/.well-known/core</i> are enabled for multicast requests support, otherwise all resources are enabled.</p>
<p><b>-t</b></p>
<p>Track resource’s observe values so observe subscriptions can be maintained over a server restart. Note: Use <i>kill SIGUSR2 &lt;pid&gt;</i> for controlled shutdown.</p>
<p><b>-v</b> num</p>
<p>The verbosity level to use (default 4, maximum is 8) for general CoAP logging.</p>
<p><b>-w</b> [port][,secure_port]</p>
<p>Enable WebSockets support support on port (WS) and/or secure_port (WSS), comma separated.</p>
<p><b>-A</b> address</p>
<p>The local address of the interface which the server has to listen on.</p>
<p><b>-E</b> oscore_conf_file[,seq_file]</p>
<p><i>oscore_conf_file</i> contains OSCORE configuration. See <b>coap-oscore-conf</b>(5) for definitions. Optional <i>seq_file</i> (which is created if needed) is used to save the current transmit sequence number, so on server restart sequence numbers continue to increase and are not reset to prevent anti-replay mechanisms being triggered.</p>
<p><b>-G</b> group_if</p>
<p>Use this interface for listening for the multicast group. This can be different from the implied interface if the <b>-A</b> option is used.</p>
<p><b>-L</b> value</p>
<p>Sum of one or more COAP_BLOCK_* flag values for different block handling methods. Default is 1 (COAP_BLOCK_USE_LIBCOAP).</p> <pre>COAP_BLOCK_USE_LIBCOAP         1
COAP_BLOCK_SINGLE_BODY         2
COAP_BLOCK_TRY_Q_BLOCK         4
COAP_BLOCK_STLESS_BLOCK2      64
COAP_BLOCK_NOT_RANDOM_BLOCK1 128</pre> <p><b>-N</b></p>
<p>Send NON-confirmable message for &quot;observe&quot; responses. If option <b>-N</b> is not specified, a confirmable response will be sent. Even if set, every fifth response will still be sent as a confirmable response (RFC 7641 requirement).</p>
<p><b>-P</b> scheme://address[:port],[name1[,name2[,name3..]]]</p>
<p>Scheme, address, optional port of how to connect to the next proxy server and zero or more names (comma separated) that this proxy server is known by. The , (comma) is required. If there is no name1 or if the hostname of the incoming proxy request matches one of these names, then this server is considered to be the final endpoint. If scheme://address[:port] is not defined before the leading , (comma) of the first name, then the ongoing connection will be a direct connection. Scheme is one of coap, coaps, coap+tcp, coaps+tcp, coap+ws, and coaps+ws. http and https not currently supported. This option can be repeated to provide multiple upstream servers that are round-robin load balanced.</p>
<p><b>-T</b> max_token_size</p>
<p>Set the maximum token length (8-65804).</p>
<p><b>-U</b> type</p>
<p>Treat address defined by <b>-A</b> as a Unix socket address. Type is <i>coap</i> (using datagram), <i>coap+tcp</i> (using stream), <i>coaps</i> (DTLS using datagram) or <i>coaps+tcp</i> (TLS using stream).</p>
<p><b>-V</b> num</p>
<p>The verbosity level to use (default 3, maximum is 7) for (D)TLS library logging.</p>
<p><b>-X</b> size</p>
<p>Maximum message size to use for TCP based connections (default is 8388864). Maximum value of 2^32 -1.</p> <h2>OPTIONS - PSK</h2>
<p>(If supported by underlying (D)TLS library)</p>
<p><b>-h</b> hint</p>
<p>Identity Hint to send. Default is <b>CoAP</b>. Zero length is no hint.</p>
<p><b>-i</b> match_identiity_file</p>
<p>This is a file that contains one or more lines of Identity Hints and (user) Identities to match for a different new Pre-Shared Key (PSK) (comma separated) to be used. E.g., per line</p><p>hint_to_match,identity_to_match,use_key</p>
<p>A line that starts with # is treated as a comment.</p>
<p>Note: <b>-k</b> still needs to be defined for the default case.</p>
<p>Note: A match using the <b>-s</b> option may mean that the current Identity Hint is different to that defined by <b>-h</b>.</p> <p><b>-k</b> key</p>
<p>Pre-shared key to use for inbound connections. This cannot be empty if defined.</p><p>If the key begins with 0x, then the hex text (two [0-9a-f] per byte) is converted to binary data.</p>
<p>Note: if <b>-c cafile</b> is defined, you need to define <b>-k key</b> as well to have the server support both PSK and PKI.</p> <p><b>-s</b> match_psk_sni_file</p>
<p>This is a file that contains one or more lines of received Subject Name Identifier (SNI) to match to use a different Identity Hint and associated Pre-Shared Key (PSK) (comma separated) instead of the <b>-h hint</b> and <b>-k key</b> options. E.g., per line</p><p>sni_to_match,use_hint,with_key</p>
<p>Note: <b>-k key</b> still needs to be defined for the default case if there is not a match.</p>
<p>Note: The associated Pre-Shared Key will get updated if there is also a <b>-i</b> match. The update checking order is <b>-s</b> followed by <b>-i</b>.</p> <p><b>-u</b> user</p>
<p>User identity for pre-shared key mode (only used if option <b>-P</b> is set).</p>
<p><b>-2</b></p>
<p>Use EC-JPAKE negotiation (if supported).</p> <h2>OPTIONS - PKI</h2>
<p>(If supported by underlying (D)TLS library)</p>
<p><b>Note:</b> If any one of <b>certfile</b>, <b>keyfile</b> or <b>cafile</b> is in PKCS11 URI naming format (pkcs11: prefix), then any remaining non PKCS11 URI file definitions have to be in DER, not PEM, format. Otherwise all of <b>certfile</b>, <b>keyfile</b> or <b>cafile</b> are in PEM format.</p>
<p><b>-c</b> certfile</p>
<p>PEM file or PKCS11 URI for the certificate. The private key can also be in the PEM file, or has the same PKCS11 URI. If not, the private key is defined by <b>-j keyfile</b>.</p><p>Note: if <b>-k key</b> is defined, you need to define <b>-c certfile</b> as well to have the server support both PSK and PKI.</p> <p><b>-j</b> keyfile</p>
<p>PEM file or PKCS11 URI for the private key for the certificate in <b>-c certfile</b> if the parameter is different from certfile in <b>-c certfile</b>.</p>
<p><b>-n</b></p>
<p>Disable remote peer certificate checking. This gives clients the ability to use PKI, but without any defined certificates.</p>
<p><b>-C</b> cafile</p>
<p>PEM file or PKCS11 URI that contains a list of one or more CAs that are to be passed to the client for the client to determine what client certificate to use. Normally, this list of CAs would be the root CA and any intermediate CAs. Ideally the server certificate should be signed by the same CA so that mutual authentication can take place. The contents of <b>cafile</b> are added to the trusted store of root CAs. Using the <b>-C</b> or <b>-R</b> options will trigger the validation of the client certificate unless overridden by the <b>-n</b> option.</p>
<p><b>-J</b> pkcs11_pin</p>
<p>The user pin to unlock access to the PKCS11 token.</p>
<p><b>-M</b></p>
<p>Raw Public Key (RPK) PEM file or PKCS11 URI that contains both PUBLIC KEY and PRIVATE KEY or just EC PRIVATE KEY. (GnuTLS and TinyDTLS(PEM) support only). <b>-C cafile</b> or <b>-R trust_casfile</b> are not required.</p>
<p><b>-R</b> trust_casfile</p>
<p>PEM file containing the set of trusted root CAs that are to be used to validate the client certificate. Alternatively, this can point to a directory containing a set of CA PEM files. The <b>-C cafile</b> CA does not have to be in this list and is trusted for the validation. Using <b>-R trust_casfile</b> disables common CA mutual authentication which can only be done by using <b>-C cafile</b>. Using the <b>-C</b> or <b>-R</b> options will trigger the validation of the client certificate unless overridden by the <b>-n</b> option.</p>
<p><b>-S</b> match_pki_sni_file</p>
<p>This option denotes a file that contains one or more lines of Subject Name Identifier (SNI) to match for new certificate File and new CA File (comma separated) to be used. E.g., entry per line</p><p>sni_to_match,new_cert_file,new_ca_file</p>
<p>A line that starts with # is treated as a comment.</p>
<p>Note: <b>-c certfile</b> and <b>-C cafile</b> still needs to be defined for the default case</p> <h2>EXAMPLES</h2>
<p>•Example</p>
 <pre>coap-server -A ::1</pre> <p>Let the server listen on localhost (port <i>5683</i>) for UDP/TCP.</p>

<p>•Example</p>
 <pre>coap-server -A ::1 -k mysecretKey -h myhint</pre> <p>Let the server listen on localhost (port <i>5683</i> for UDP/TCP and port <i>5684</i> for DTLS/TLS) with the server set up for PSK authentication if the client uses coaps:// or coaps+tcp://.</p>

<p>•Example</p>
 <pre>coap-server -A ::1 -k mysecretKey -h myhint -p 13011</pre> <p>The same, except the UDP/TCP listening port is <i>13011</i> and the DTLS/TLS listening port is <i>13012</i> (and not the default ports <i>5683</i> and <i>5684</i>).</p>

<p>•Example</p>
 <pre>coap-server -A 2001:db8:81a8:0:6ef0:dead:feed:beef -v 5</pre> <p>The listening address is set to <i>2001:db8:81a8:0:6ef0:dead:feed:beef</i> and the verbosity level is set to <i>5</i>.</p>

<p>•Example</p>
 <pre>coap-server -A 2001:db8:81a8:0:6ef0:dead:feed:beef -g FF02::FD</pre> <p>Set listening address to <i>2001:db8:81a8:0:6ef0:dead:feed:beef</i> and join the All CoAP Nodes multicast group <i>FF02::FD</i>.</p>

<p>•Example</p>
 <pre>coap-server -P, -A ::1</pre> <p>Let the server listen on localhost (port <i>5683</i>) for UDP/TCP, as well as accept any CoAP proxy requests and directly respond to them.</p>

<p>•Example</p>
 <pre>coap-server -P coap://upstream-proxy, -A ::1</pre> <p>Let the server listen on localhost (port <i>5683</i>) for UDP/TCP, and then open an upstream coap session to <i>upstream-proxy</i> for proxying onwards the CoAP client’s request.</p> <h2>FILES</h2>
<p>There are no configuration files.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; configuration error; document processing failure; unexpected error)</p> <h2>SEE ALSO</h2>
<p><b>coap-client</b>(5) and <b>coap-oscore-conf</b>(5)</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
