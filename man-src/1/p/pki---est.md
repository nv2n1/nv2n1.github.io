---
title: "pki---est(1)"
name: "pki---est"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---est/"
description: "pki --est – Enroll an X.509 certificate with an EST server"
---

<p>pki --est – Enroll an X.509 certificate with an EST server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --est</code></td> <td><b>---url </b><i>url</i> [<b>--label</b> <i>label</i>] [<b>--in</b> <i>file</i>] <b>--cacert </b><i>file</i> [<b>--cert</b> <i>file</i>|<i><b>--certid</b></i> <i>hex </i><b>--key</b> <i>file</i>|<i><b>--keyid</b></i> <i>hex</i>] [<b>--userpass</b> <i>username:password</i>] [<b>--interval</b> <i>time</i>] [<b>--maxpolltime</b> <i>time</i>] [<b>--outform</b> <i>encoding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --est</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --est</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) sends a PKCS#10 certificate request via HTTPS to a server using the Enrollment over Secure Transport (EST) Protocol (RFC 7030). After successful authorization which with manual authentication requires periodic polling by the enrollment client, the EST server returns an X.509 certificate signed by the CA.</p>
<p>Before the expiry of the current certificate, a new client certificate based on a fresh private key can be requested, using the old certificate and the old key for automatic TLS client authentication with the EST server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-u, --url </b><i>url</i></dt> 
<dd>URL of the EST server.</dd> 
<dt><b>-l, --label </b><i>label</i></dt> 
<dd>Label in the EST server path.</dd> 
<dt><b>-i, --in </b><i>file</i></dt> 
<dd>PKCS#10 certificate request. If not given, the certificate request is read from <i>STDIN</i>.</dd> 
<dt><b>-C, --cacert </b><i>file</i></dt> 
<dd>CA certificate in the trust chain used for EST TLS server signature verification or in the trust chain to verify the client certificate issued by the CA. Can be used multiple times.</dd> 
<dt><b>-c, --cert </b><i>file</i></dt> 
<dd>Client certificate to be renewed.</dd> 
<dt><b>-X, --certid </b><i>hex</i></dt> 
<dd>Smartcard or TPM 2.0 client certificate object handle.</dd> 
<dt><b>-k, --key </b><i>file</i></dt> 
<dd>Client private key to be replaced.</dd> 
<dt><b>-x, --keyid </b><i>hex</i></dt> 
<dd>Smartcard or TPM 2.0 client private key object handle.</dd> 
<dt><b>-p, --userpass </b><i>username:password</i></dt> 
<dd>Optional username:password that may be used for HTTP basic authentication.</dd> 
<dt><b>-t, --interval </b><i>time</i></dt> 
<dd>Poll interval in seconds, defaults to <i>60s</i>. This value might get overridden by the <b>retry-after</b> header in the HTTP 202 reply from the EST server.</dd> 
<dt><b>-m, --maxpolltime </b><i>time</i></dt> 
<dd>Maximum poll time in seconds, defaults to <i>0</i> which means unlimited polling.</dd> 
<dt><b>-f, --outform </b><i>encoding</i></dt> 
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To save some typing work the following command line options are stored in a <i>est.opt</i> file:</p>

<pre>--url https://pki.strongswan.org:8443
--cacert tlsca.crt
--cacert tlsca-1.crt
--cacert myca.crt
--cacert myca-1.crt
</pre>
<p><b>NOTE:</b> For a successful HTTPS connection, trust must be established into the EST server certificate. The TLS trust chain including the root CA certificate and optionally intermediate CA certificates must be given using multiple <b>--cacert</b> options.</p>
<p>The <b>--cacert</b> option must also be used to be able to verify the received client certificate issued by the CA. This second trust chain might be identical to the TLS trust chain (if the EST server is using a TLS server certificate issued by its own CA) or might be totally different, e.g. if a Let's Encrypt EST server certificate is used.</p>
<p>With the following command, an X.509 certificate signed by the intermediate CA is requested from an EST server based on a PKCS#10 certificate request:</p>

<pre>pki --options est.opt --in moonReq.der &gt; moonCert.der
negotiated TLS 1.3 using suite TLS_AES_256_GCM_SHA384
received TLS server certificate 'C=CH, O=strongSwan Project, CN=pki.strongswan.org'
  using certificate &quot;C=CH, O=strongSwan Project, CN=pki.strongswan.org&quot;
  using trusted intermediate ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
  EST request pending, polling indefinitely every 300 seconds
  going to sleep for 300 seconds
  ...
Issued certificate &quot;C=CH, O=strongSwan Project, CN=moon.strongswan.org&quot;
  serial: 1a:ff:de:66:d9:38:ea:d5:b6:da
  using certificate &quot;C=CH, O=strongSwan Project, CN=moon.strongswan.org&quot;
  using trusted intermediate ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
Issued certificate is trusted, valid from Aug 22 15:19:43 2022 until Aug 22 15:19:43 2023 (currently valid)
</pre>
<p>This certificate can be renewed some time before it expires with the command:</p>

<pre>pki --options est.opt --in moonReqNew.der --cert moonCert.der --key moonKey.der &gt; moonCertNew.der
negotiated TLS 1.3 using suite TLS_AES_256_GCM_SHA384
received TLS server certificate 'C=CH, O=strongSwan Project, CN=pki.strongswan.org'
  using certificate &quot;C=CH, O=strongSwan Project, CN=pki.strongswan.org&quot;
  using trusted intermediate ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
sending TLS client certificate 'C=CH, O=strongSwan Project, CN=moon.strongswan.org'
sending TLS intermediate certificate 'C=CH, O=strongSwan Project, CN=strongSwan Issuing CA'
Issued certificate &quot;C=CH, O=strongSwan Project, CN=moon.strongswan.org&quot;
  serial: 1b:ff:ad:dc:2f:50:c4:cb:a1:44
  using certificate &quot;C=CH, O=strongSwan Project, CN=moon.strongswan.org&quot;
  using trusted intermediate ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
Issued certificate is trusted, valid from Jul 20 12:21:00 2023 until Jul 20 12:21:00 2024 (currently valid)
</pre>
<p>If the private key and the certificate of the client is stored in a TPM 2.0, the renewal can be done with the following options:</p>

<pre>pki --options est.opt --in moonReqNew.der --certid 0x01800004 --keyid 0x81010004 &gt; moonCertNew.der
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
