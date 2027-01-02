---
title: "coap-client-openssl(5)"
name: "coap-client-openssl"
section: "5"
letter: "c"
url: "/docs/linux/man/5-coap-client-openssl/"
description: "coap-client, coap-client-gnutls, coap-client-mbedtls, coap-client-openssl, coap-client-notls – CoAP Client based on libcoap"
---

<p>coap-client, coap-client-gnutls, coap-client-mbedtls, coap-client-openssl, coap-client-notls – CoAP Client based on libcoap</p> <h2>SYNOPSIS</h2>
<p>coap-client [-a addr] [-b [num,]size] [-e text] [-f file] [-l loss] [-m method] [-o file] [-p port] [-q tls_engine_conf_file] [-r] [-s duration] [-t type] [-v num] [-w] [-A type] [-B seconds] [-E oscore_conf_file[,seq_file]] [-G count] [-H hoplimit] [-K interval] [-L value] [-N] [-O num,text] [-P scheme://addr[:port]] [-T token] [-U] [-V num] [-X size] [-d value] [[-h match_hint_file] [-k key] [-u user] [-2]] [[-c certfile] [-j keyfile] [-n] [-C cafile] [-J pkcs11_pin] [-M rpk_file] [-R trust_casfile]] URI</p><p>For coap-client versions that use libcoap compiled for different (D)TLS libraries, coap-client-notls, coap-client-gnutls, coap-client-openssl, coap-client-mbedtls or coap-client-tinydtls may be available. Otherwise, coap-client uses the default libcoap (D)TLS support.</p><h2>DESCRIPTION</h2>
<p><b>coap-client</b> is a CoAP client to communicate with 6LoWPAN devices via the protocol CoAP (RFC 7252) using the URI given as argument on the command line. The URI must have the scheme <i>coap</i>, <i>coap+tcp</i>, <i>coaps</i> or <i>coaps+tcp</i>.</p>
<p><i>coaps</i> and <i>coaps+tcp</i> are only supported when coap-client is built with support for secure (D)TLS communication.</p>
<p>If <i>coaps</i> or <i>coaps+tcp</i> is being used, provided the CoAP server supports PKI and is configured with a certificate and private key, the coap-client does not need to have a Pre-Shared Key (-k) or certificate (-c) configured.</p>
<p>The URI’s host part may be a DNS name, a literal IP address or a Unix domain name. For Unix domain names, %2F is used as the / separator to differentiate between the host and patch definitions. For IPv6 address references, angle brackets are required (c.f. EXAMPLES) to delimit the host portion of the URI.</p> <h2>OPTIONS - GENERAL</h2>
<p><b>-a</b> addr</p>
<p>The local address of the interface that has to be used.</p><p>Note: Do not use this option if the interface is likely to be transient - i.e. it is a tunnel interface that may come and go, as this is likely to cause &quot;No such device&quot; errors on transmission.</p> <p><b>-b</b> [num,]size</p>
<p>The block size to be used in GET/PUT/POST requests (value must be 16, 32, 64, 128, 256, 512 or 1024). If <i>num</i> is present, the request chain will start at block <i>num</i>. When the server includes a Block2 option in its response to a GET request, coap-client will automatically retrieve the subsequent block from the server until there are no more outstanding blocks for the requested content.</p>
<p><b>-e</b> text</p>
<p>Include text as payload (use percent-encoding for non-ASCII characters).</p>
<p><b>-f</b> file</p>
<p>File to send with PUT/POST (use <i>-</i> for STDIN).</p>
<p><b>-l</b> list</p>
<p>Fail to send some datagrams specified by a comma separated list of numbers or number ranges (debugging only).</p>
<p><b>-l</b> loss%</p>
<p>Randomly failed to send datagrams with the specified probability - 100% all datagrams, 0% no datagrams (debugging only).</p>
<p><b>-m</b> method</p>
<p>The request method for action (get|put|post|delete), default is <i>get</i>. (Note that the string passed to <b>-m</b> is compared case-insensitive.)</p>
<p><b>-o</b> file</p>
<p>A filename to store data retrieved with GET.</p>
<p><b>-p</b> port</p>
<p>The port to send from.</p>
<p><b>-q</b> tls_engine_conf_file</p>
<p><i>tls_engine_conf_file</i> contains TLS ENGINE configuration. Only OpenSSL is currently supported. See <b>coap-tls-engine-conf</b>(5) for definitions.</p>
<p><b>-r</b></p>
<p>Use reliable protocol (TCP or TLS).</p>
<p><b>-s</b> duration</p>
<p>Subscribe to / observe the resource specified by URI for the given <i>duration</i> in seconds.</p>
<p><b>-t</b> type</p>
<p>Content format for given resource for PUT/POST. <i>type</i> must be either a numeric value reflecting a valid CoAP content format or a string describing a registered format. The following registered content format descriptors are supported, with alternative shortcuts given in parentheses:</p> <pre>text/plain (plain)
application/link-format (link, link-format)
application/xml (xml)
application/octet-stream (binary, octet-stream)
application/exi (exi)
application/json (json)
application/cbor (cbor)</pre> <p><b>-v</b> num</p>
<p>The verbosity level to use (default 4, maximum is 8) for general CoAP logging.</p>
<p><b>-w</b></p>
<p>Append a newline to received data.</p>
<p><b>-A</b> type</p>
<p>Accepted media type. <i>type</i> must be either a numeric value reflecting a valid CoAP content format or a string that specifies a registered format as described for option <b>-t</b>.</p>
<p><b>-B</b> seconds</p>
<p>Break operation after waiting given seconds (default is 90).</p>
<p><b>-E</b> oscore_conf_file[,seq_file]</p>
<p><i>oscore_conf_file</i> contains OSCORE configuration. See <b>coap-oscore-conf</b>(5) for definitions. Optional <i>seq_file</i> (which is created if needed) is used to save the current transmit sequence number, so on client restart sequence numbers continue to increase and are not reset to prevent anti-replay mechanisms being triggered.</p>
<p><b>-G</b> count</p>
<p>Repeat the Request <i>count</i> times with a second delay between each one. Must have a value between 1 and 255 inclusive. Default is <i>1</i>.</p>
<p><b>-H</b> hoplimit</p>
<p>Set the Hop Limit count to hoplimit for proxies. Must have a value between 1 and 255 inclusive. Default is <i>16</i>.</p>
<p><b>-K</b> interval</p>
<p>Send a ping after interval seconds of inactivity. If not specified (or 0), keep-alive is disabled (default).</p>
<p><b>-L</b> value</p>
<p>Sum of one or more COAP_BLOCK_* flag values for different block handling methods. Default is 1 (COAP_BLOCK_USE_LIBCOAP).</p> <pre>COAP_BLOCK_USE_LIBCOAP         1
COAP_BLOCK_SINGLE_BODY         2
COAP_BLOCK_TRY_Q_BLOCK         4
COAP_BLOCK_USE_M_Q_BLOCK       8
COAP_BLOCK_NO_PREEMPTIVE_RTAG 16
COAP_BLOCK_STLESS_FETCH       32</pre> <p><b>-N</b></p>
<p>Send NON-confirmable message. If option <b>-N</b> is not specified, a confirmable message will be sent.</p>
<p><b>-O</b> num,text</p>
<p>Add option <i>num</i> with contents of <i>text</i> to the request. If the text begins with 0x, then the hex text (two [0-9a-f] per byte) is converted to binary data.</p>
<p><b>-P</b> scheme://addr[:port]</p>
<p>Scheme, address and optional port to define how to connect to a CoAP proxy (automatically adds Proxy-Uri option to request) to forward the request to. Scheme is one of coap, coaps, coap+tcp, coaps+tcp, coap+ws, and coaps+ws.</p>
<p><b>-T</b> token</p>
<p>Define the initial starting <i>token</i> for the request (up to 24 characters).</p>
<p><b>-U</b></p>
<p>Never include Uri-Host or Uri-Port options.</p>
<p><b>-V</b> num</p>
<p>The verbosity level to use (default 3, maximum is 7) for (D)TLS library logging.</p>
<p><b>-X</b> size</p>
<p>Maximum message size to use for TCP based connections (default is 8388864). Maximum value of 2^32 -1.</p> <h2>OPTIONS - DTLS</h2>
<p>(If supported by underlying (D)TLS library)</p>
<p><b>-d</b> count</p>
<p>For DTLS, enable use of Connection-ID (RFC9176). If the count is not 0, then the client will changes its source port every count packets to test CID.</p> <h2>OPTIONS - PSK</h2>
<p>(If supported by underlying (D)TLS library)</p>
<p><b>-h</b> match_hint_file</p>
<p>This is a file that contains one or more lines of received Identity Hints to match to use different user identity and associated pre-shared key (PSK) (comma separated) instead of the <b>-k key</b> and <b>-u user</b> options. E.g., per line</p><p>hint_to_match,use_user,with_key</p>
<p>A line that starts with # is treated as a comment.</p>
<p>Note: <b>-k key</b> and <b>-u user</b> still need to be defined for the default case in case there is no match.</p> <p><b>-k</b> key</p>
<p>Pre-shared key for the specified user identity (<b>-u</b> option also required).</p><p>If the key begins with 0x, then the hex text (two [0-9a-f] per byte) is converted to binary data.</p> <p><b>-u</b> user</p>
<p>User identity to send for pre-shared key mode (<b>-k</b> option also required).</p>
<p><b>-2</b></p>
<p>Use EC-JPAKE negotiation (if supported).</p> <h2>OPTIONS - PKI</h2>
<p>(If supported by underlying (D)TLS library)</p>
<p><b>Note:</b> If any one of <b>certfile</b>, <b>keyfile</b> or <b>cafile</b> is in PKCS11 URI naming format (pkcs11: prefix), then any remaining non PKCS11 URI file definitions have to be in DER, not PEM, format. Otherwise all of <b>certfile</b>, <b>keyfile</b> or <b>cafile</b> are in PEM format.</p>
<p><b>-c</b> certfile</p>
<p>PEM file or PKCS11 URI for the certificate. The private key can also be in the PEM file, or has the same PKCS11 URI. If not, the private key is defined by <b>-j keyfile</b>.</p>
<p><b>-j</b> keyfile</p>
<p>PEM file or PKCS11 URI for the private key for the certificate in <b>-c certfile</b> if the parameter is different from certfile in <b>-c certfile</b>.</p>
<p><b>-n</b></p>
<p>Disable remote peer certificate checking.</p>
<p><b>-C</b> cafile</p>
<p>PEM file or PKCS11 URI for the CA certificate and any intermediate CAs that was used to sign the server certfile. Ideally the client certificate should be signed by the same CA so that mutual authentication can take place. The contents of cafile are added to the trusted store of root CAs. Using the <b>-C</b> or <b>-R</b> options will trigger the validation of the server certificate unless overridden by the <b>-n</b> option.</p>
<p><b>-J</b> pkcs11_pin</p>
<p>The user pin to unlock access to the PKCS11 token.</p>
<p><b>-M</b> rpk_file</p>
<p>Raw Public Key (RPK) PEM file or PKCS11 URI that contains both PUBLIC KEY and PRIVATE KEY or just EC PRIVATE KEY. (GnuTLS and TinyDTLS(PEM) support only). <b>-C cafile</b> or <b>-R trust_casfile</b> are not required.</p>
<p><b>-R</b> trust_casfile</p>
<p>PEM file containing the set of trusted root CAs that are to be used to validate the server certificate. Alternatively, this can point to a directory containing a set of CA PEM files. The <b>-C cafile</b> CA does not have to be in this list and is trusted for the validation. Using <b>-R trust_casfile</b> disables common CA mutual authentication which can only be done by using <b>-C cafile</b>. Using the <b>-C</b> or <b>-R</b> options will trigger the validation of the server certificate unless overridden by the <b>-n</b> option.</p> <h2>EXAMPLES</h2>
<p>•Example</p>
 <pre>coap-client coap://libcoap.net</pre> <p>Query the resource <i>/</i> from server <i>libcoap.net</i> (using the GET method).</p>

<p>•Example</p>
 <pre>coap-client -m get coap://[::1]/</pre> <p>Query the resource <i>/</i> on localhost using the <i>GET</i> method to get back the summary information.</p>

<p>•Example</p>
 <pre>coap-client -m get -P coap://upstream-proxy coap://[::1]/</pre> <p>Query the resource <i>/</i> on <i>upstream-proxy</i> using the <i>GET</i> method to get back the summary information.</p>

<p>•Example</p>
 <pre>coap-client -m get coap://%2Fsome%2Funix%2Fdomain%2Fpath/time</pre> <p>Query the resource <i>/time</i> on server listening on datagram Unix domain <i>/some/unix/domain/path</i> using the <i>GET</i> method to get back the current time. The %2F is the hex encoding for / and indicates which is the <i>host</i> definition separator and the simple / is for the path definition separator.</p>

<p>•Example</p>
 <pre>coap-client -m get coap://[::1]/.well-known/core</pre> <p>Query on the resource <i>.well-known/core</i> on localhost to get back a list of the known resources along with their attribute definitions.</p>

<p>•Example</p>
 <pre>echo -n &quot;mode=on&quot; | coap-client -m put \
coap://[2001:db8:c001:f00d:221:2eff:ff00:2704]:5683/actuators/leds?color=r -f-</pre> <p>Send text <i>mode=on</i> to resource <i>actuators/leds?color=r</i> on the endpoint with address <i>2001:db8:c001:f00d:221:2eff:ff00:2704</i> and port <i>5683</i>. Note that the port <i>5683</i> is the default port and isn’t actually required in this instance.</p>

<p>•Example</p>
 <pre>coap-client -m put coap://[fec0::3]/ck -T 3a -t binary -f to_upload</pre> <p>Put the contents of file <i>to_upload</i> with content type <i>binary</i> (i.e. application/octet-stream) into resource <i>ck</i> on <i>fec0::3</i> using a token of <i>3a</i> via the <i>PUT</i> method.</p> <h2>FILES</h2>
<p>There are no configuration files.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; configuration error; document processing failure; unexpected error)</p> <h2>SEE ALSO</h2>
<p><b>coap-server</b>(5) and <b>coap-oscore-conf</b>(5)</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
