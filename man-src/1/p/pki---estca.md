---
title: "pki---estca(1)"
name: "pki---estca"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---estca/"
description: "pki --estca – Get CA certificate[s] from an EST server"
---

<p>pki --estca – Get CA certificate[s] from an EST server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --estca</code></td> <td><b>--url </b><i>url</i> [<b>--label</b> <i>label</i>] <b>--cacert </b><i>file</i> [<b>--caout</b> <i>file</i>] [<b>--outform</b> <i>encoding</i>] [<b>--force</b>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --estca</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --estca</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) gets CA certificates via https from an EST server using the <i>/cacerts</i> operation of the Enrollment over Secure Transport protocol (RFC 7030).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-u, --url </b><i>url</i></dt> 
<dd>URL of the SCEP server.</dd> 
<dt><b>-l, --label </b><i>label</i></dt> 
<dd>Label in the EST server path.</dd> 
<dt><b>-C, --cacert </b><i>file</i></dt> 
<dd>CA certificate in the trust chain used for EST TLS server signature verification. Can be used multiple times.</dd> 
<dt><b>-c, --caout </b><i>file</i></dt> 
<dd>If present, path where the fetched root CA certificate file is stored to. If several CA certificates are downloaded, then the value of <b>--caout</b> is used as a template to derive unique filenames (*-1, *-2, etc.) for the intermediate or sub CA certificates. If a file suffix is missing, then depending on the value of <b>--outform</b> either .<i>der</i> (the default) or .<i>pem</i> is automatically appended. If the <b>--caout</b> option is missing and <b>--outform</b> is set to <i>pem</i> then a PEM-encoded CA certificate bundle is written to <i>stdout</i>.</dd> 
<dt><b>-f, --outform </b><i>encoding</i></dt> 
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd> 
<dt><b>-F, --force</b></dt> 
<dd>Force overwrite of existing files.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To save some typing work the following command line options are stored in a <i>est.opt</i> file:</p>

<pre>--url https://pki.strongswan.org:8443
--cacert tlsca.crt
--cacert tlsca-1.crt
</pre>
<p><b>NOTE:</b> For a successful HTTPS connection, trust must be established into the EST server certificate. The TLS trust chain including the root CA certificate and optionally intermediate CA certificates must be given using multiple <b>--cacert</b> options.</p>
<p>An EST server sends a root CA and an intermediate CA certificate:</p>

<pre>pki --estca --options est.opt --caout myca.crt
negotiated TLS 1.3 using suite TLS_AES_256_GCM_SHA384
received TLS server certificate 'C=CH, O=strongSwan Project, CN=pki.strongswan.org'
  using certificate &quot;C=CH, O=strongSwan Project, CN=pki.strongswan.org&quot;
  using trusted intermediate ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
Root CA cert &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  serial: 65:31:00:ca:79:da:16:6b:aa:ac:89:e2:a8:f9:49:c3:10:ab:64:54
  SHA256: 96:70:50:51:cd:b9:e7:94:6b:04:f6:15:45:80:fc:90:85:01:71:2a:f6:4f:d1:1b:2d:a1:7e:eb:bf:dd:be:86
  SHA1  : 8e:f3:78:b0:34:a6:c1:6a:7b:c6:f5:91:eb:e5:46:9b:0d:0a:a7:ba (jvN4sDSmwWp7xvWR6+VGmw0Kp7o)
Root CA equals trusted TLS Root CA
Root CA cert is trusted, valid until Aug 12 15:51:34 2032, 'myca.crt'
Sub CA cert &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  serial: 74:f9:7e:72:7d:b8:fd:f2:c6:e5:1b:fa:37:f9:cb:87:bf:9c:ea:e2
  SHA256: a3:5b:4b:12:d5:8f:68:7b:05:11:08:27:f5:42:62:b8:b5:01:1b:19:37:9c:28:78:5d:37:08:69:6a:8c:07:bf
  SHA1  : 8c:e6:67:67:c2:23:89:7b:d0:bc:b1:50:d2:1c:bc:8d:8d:69:15:11 (jOZnZ8IjiXvQvLFQ0hy8jY1pFRE)
  using certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 0
Sub CA cert is trusted, valid until Aug 12 15:51:34 2027, 'myca-1.crt'
</pre>
<p><b>NOTE:</b> The trustworthiness of the root CA certificate is either verified automatically if the Root CA certificate of the TLS trust chain is the same as that of the Issuing CA. Otherwise trust has to be established manually by verifying the SHA256 or SHA1 fingerprint of the DER-encoded certificate that is e.g. listed on the official PKI website or by some other means.</p>
<p>The stored certificate files in DER format can be overwritten by PEM-encoded versions with:</p>

<pre>pki --estca --options est.opt --caout myca.crt --outform pem --force
</pre>
<p>A CA certificate bundle in PEM format is written to <i>stdout</i>:</p>

<pre>pki --estca --options est.opt --outform pem &gt; cacerts.pem
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
