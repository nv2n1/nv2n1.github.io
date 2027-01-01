---
title: "pt-tls-client(1)"
name: "pt-tls-client"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pt-tls-client/"
description: "pt-tls-client – Simple client using PT-TLS to collect integrity information"
---

<p>pt-tls-client – Simple client using PT-TLS to collect integrity information</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pt-tls-client</code></td> <td><b>--connect</b> <i>hostname</i>|<i>address</i> [<b>--port</b> <i>port</i>] [<b>--certid</b> <i>hex</i>|<b>--cert</b> <i>file</i>]+ [<b>--keyid</b> <i>hex</i>|<b>--key</b> <i>file</i>] [<b>--key-type</b> <b>rsa</b>|<b>ecdsa</b>] [<b>--client</b> <i>client-id</i>] [<b>--secret</b> <i>password</i>] [<b>--mutual</b>] [<b>--options</b> <i>filename</i>] [<b>--quiet</b>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pt-tls-client</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>pt-tls-client</b> is a simple client using the PT-TLS (RFC 6876) transport protocol to collect integrity measurements on the client platform. PT-TLS does an initial TLS handshake with certificate-based server authentication and optional certificate-based client authentication. Alternatively simple password-based SASL client authentication protected by TLS can be used.</p>
<p>Attribute requests and integrity measurements are exchanged via the PA-TNC (RFC 5792) message protocol between any number of Integrity Measurement Verifiers (IMVs) residing on the remote PT-TLS server and multiple Integrity Measurement Collectors (IMCs) loaded dynamically by the PT-TLS client according to a list defined by <i>/etc/tnc_config</i>. PA-TNC messages that contain one or several PA-TNC attributes are multiplexed into PB-TNC (RFC 5793) client or server data batches which in turn are transported via PT-TLS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints usage information and a short summary of the available commands.</dd> 
<dt><b>-c, --connect </b><i>hostname|<i>address</i></i></dt> 
<dd>Set the hostname or IP address of the PT-TLS server.</dd> 
<dt><b>-p, --port </b><i>port</i></dt> 
<dd>Set the port of the PT-TLS server, default: 271.</dd> 
<dt><b>-x, --cert </b><i>file</i></dt> 
<dd>Set the path to an X.509 certificate file. This option can be repeated to load multiple client and CA certificates.</dd> 
<dt><b>-X, --certid </b><i>hex</i></dt> 
<dd>Set the handle of the certificate stored in a smartcard or a TPM 2.0 Trusted Platform Module.</dd> 
<dt><b>-k, --key </b><i>file</i></dt> 
<dd>Set the path to the client's PKCS#1 or PKCS#8 private key file</dd> 
<dt><b>-t, --key-type </b><i>type</i></dt> 
<dd>Define the type of the private key if stored in PKCS#1 format. Can be omitted with PKCS#8 keys.</dd> 
<dt><b>-K, --keyid </b><i>hex</i></dt> 
<dd>Set the keyid of the private key stored in a smartcard or a TPM 2.0 Trusted Platform Module.</dd> 
<dt><b>-i, --client </b><i>client-id</i></dt> 
<dd>Set the username or client ID of the client required for password-based SASL authentication.</dd> 
<dt><b>-s, --secret </b><i>password</i></dt> 
<dd>Set the preshared secret or client password required for password-based SASL authentication.</dd> 
<dt><b>-q, --mutual</b></dt> 
<dd>Enable mutual attestation between PT-TLS client and PT-TLS server.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Disable debug output to stderr.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Connect to a PT-TLS server using certificate-based authentication, storing the private ECDSA key in a file:</p>

<pre>  pt-tls-client --connect pdp.example.com --cert ca.crt \
                --cert client.crt --key client.key --key-type ecdsa
</pre>
<p>Connect to a PT-TLS server using certificate-based authentication, storing the private key in a smartcard or a TPM 2.0 Trusted Platform Module:</p>

<pre>  pt-tls-client --connect pdp.example.com --cert ca.crt \
                --cert client.crt --keyid 0x81010002
</pre>
<p>Connect to a PT-TLS server listening on port 443, using SASL password-based authentication:</p>

<pre>  pt-tls-client --connect pdp.example.com --port 443 --cert ca.crt \
                --client jane --password p2Nl9trKlb
</pre> <h2>FILES</h2>
<dl> 
<dt>/etc/tnc_config</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a></b>(5)</p>
