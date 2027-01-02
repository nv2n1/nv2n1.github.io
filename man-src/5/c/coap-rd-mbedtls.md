---
title: "coap-rd-mbedtls(5)"
name: "coap-rd-mbedtls"
section: "5"
letter: "c"
url: "/docs/linux/man/5-coap-rd-mbedtls/"
description: "coap-rd, coap-rd-gnutls, coap-rd-mbedtls, coap-rd-openssl, coap-rd-notls – CoAP Resource Directory based on libcoap"
---

<p>coap-rd, coap-rd-gnutls, coap-rd-mbedtls, coap-rd-openssl, coap-rd-notls – CoAP Resource Directory based on libcoap</p> <h2>SYNOPSIS</h2>
<p>coap-rd [-g group] [-p port] [-v num] [-w [port][,secure_port]] [-A address] [-G group_if] [-T max_token_size] [-V num] [[-h hint] [-k key]] [[-c certfile] [-n] [-C cafile] [-R trusted_casfile]]</p><p>For coap-rd versions that use libcoap compiled for different (D)TLS libraries, coap-rd-notls, coap-rd-gnutls, coap-rd-openssl, coap-rd-mbedtls or coap-rd-tinydtls may be available. Otherwise, coap-rd uses the default libcoap (D)TLS support.</p><h2>DESCRIPTION</h2>
<p><b>coap-rd</b> is a simple CoAP Resource Directory server that can handle resource registrations using the protocol CoAP (RFC 7252).</p> <h2>OPTIONS</h2>
<p><b>-g</b> group</p>
<p>Join specified multicast <i>group</i> on startup. <b>Note:</b> DTLS over multicast is not currently supported.</p>
<p><b>-p</b> port</p>
<p>The <i>port</i> on the given address will be listening for incoming connections. If (D)TLS is supported, then <i>port</i> + 1 will also be listened on for (D)TLS connections. The default port is 5683 if not given any other value.</p>
<p><b>-v</b> num</p>
<p>The verbosity level to use (default 4, maximum is 8) for general CoAP logging.</p>
<p><b>-w</b> [port][,secure_port]</p>
<p>Enable WebSockets support support on port (WS) and/or secure_port (WSS), comma separated.</p>
<p><b>-A</b> address</p>
<p>The local address of the interface which the server has to listen on.</p>
<p><b>-G</b> group_if</p>
<p>Use this interface for listening for the multicast group. This can be different from the implied interface if the <b>-A</b> option is used.</p>
<p><b>-T</b> max_token_size</p>
<p>Set the maximum token length (8-65804).</p>
<p><b>-V</b> num</p>
<p>The verbosity level to use (default 3, maximum is 7) for (D)TLS library logging.</p> <h2>OPTIONS - PSK</h2>
<p>(If supported by underlying (D)TLS library)</p>
<p><b>-h</b> hint</p>
<p>Identity Hint to send. Default is <b>CoAP</b>. Zero length is no hint.</p>
<p><b>-k</b> key</p>
<p>Pre-shared key to use for inbound connections. This cannot be empty if defined. <b>Note:</b> if <b>-c cafile</b> is defined, you need to define <b>-k key</b> as well to have the server support both PSK and PKI.</p> <h2>OPTIONS - PKI</h2>
<p>(If supported by underlying (D)TLS library)</p>
<p><b>-c</b> certfile</p>
<p>Use the specified PEM file which contains the CERTIFICATE and PRIVATE KEY information. Note: if <b>-k key</b> is defined, you need to define <b>-c certfile</b> as well to have the server support both PSK and PKI.</p>
<p><b>-n</b></p>
<p>Disable remote peer certificate checking. This gives clients the ability to use PKI, but without any defined certificates.</p>
<p><b>-C</b> cafile</p>
<p>PEM file that contains a list of one or more CAs that are to be passed to the client for the client to determine what client certificate to use. Normally, this list of CAs would be the root CA and and any intermediate CAs. Ideally the server certificate should be signed by the same CA so that mutual authentication can take place. The contents of <b>cafile</b> are added to the trusted store of root CAs. Using the <b>-C</b> or <b>-R</b> options will will trigger the validation of the client certificate unless overridden by the <b>-n</b> option.</p>
<p><b>-R</b> trust_casfile</p>
<p>PEM file containing the set of trusted root CAs that are to be used to validate the client certificate. Alternatively, this can point to a directory containing a set of CA PEM files. The <b>-C cafile</b> CA does not have to be in this list and is trusted for the validation. Using <b>-R trust_casfile</b> disables common CA mutual authentication which can only be done by using <b>-C cafile</b>. Using the <b>-C</b> or <b>-R</b> options will will trigger the validation of the server certificate unless overridden by the <b>-n</b> option.</p> <h2>EXAMPLES</h2>
<p>•Example</p>
 <pre>coap-rd -A ::1</pre> <p>Let the server listen on localhost (port 5683).</p>

<p>•Example</p>
 <pre>coap-rd -A ::1 -k mysecretKey -h myhint</pre> <p>Let the server listen on localhost (port <i>5683</i> and <i>5684</i>) with the server set up for PSK authentication.</p>

<p>•Example</p>
 <pre>coap-rd -A ::1 -p 13011</pre> <p>Quite the same, except listening port is <i>13011</i> (and not the default port 5683).</p>

<p>•Example</p>
 <pre>coap-rd -A 2001:db8:81a8:0:6ef0:dead:feed:beef  -v 5</pre> <p>The listening address is set to <i>2001:db8:81a8:0:6ef0:dead:feed:beef</i> and the verbosity level is set to <i>5</i>.</p>

<p>•Example</p>
 <pre>coap-rd -A 2001:db8:81a8:0:6ef0:dead:feed:beef  -g FF02::FD</pre> <p>Set listening address to <i>2001:db8:81a8:0:6ef0:dead:feed:beef</i> and join the All CoAP Nodes multicast group <i>FF02::FD</i>.</p> <h2>FILES</h2>
<p>There are no configuration files.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; configuration error; document processing failure; unexpected error)</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
