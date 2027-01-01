---
title: "pki---req(1)"
name: "pki---req"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---req/"
description: "pki --req – Create a PKCS#10 certificate request"
---

<p>pki --req – Create a PKCS#10 certificate request</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --req</code></td> <td>[<b>--in</b> <i>file</i>|<i><b>--keyid</b></i> <i>hex</i>] [<b>--type</b> <i>type</i>] <b>--dn </b><i>distinguished-name</i> [<b>--san</b> <i>subjectAltName</i>] [<b>--profile</b> <i>profile</i>] [<b>--flag</b> <i>flag</i>] [<b>--password</b> <i>password</i>] [<b>--digest</b> <i>digest</i>] [<b>--rsa-padding</b> <i>padding</i>] [<b>--outform</b> <i>encoding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --req</code></td> <td>[<b>--in</b> <i>file</i>|<i><b>--keyid</b></i> <i>hex</i>] [<b>--type</b> <i>type</i>] <b>--oldreq </b><i>file</i> [<b>--password</b> <i>password</i>] [<b>--digest</b> <i>digest</i>] [<b>--rsa-padding</b> <i>padding</i>] [<b>--outform</b> <i>encoding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --req</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --req</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) is used to create a PKCS#10 certificate request.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-i, --in </b><i>file</i></dt> 
<dd>Private key input file. If not given the key is read from <i>STDIN</i>.</dd> 
<dt><b>-x, --keyid </b><i>hex</i></dt> 
<dd>Smartcard or TPM private key object handle in hex format with an optional 0x prefix.</dd> 
<dt><b>-t, --type </b><i>type</i></dt> 
<dd>Type of the input key. Either <i>priv</i>, <i>rsa</i> or <i>ecdsa</i>, defaults to <i>priv</i>.</dd> 
<dt><b>-d, --dn </b><i>distinguished-name</i></dt> 
<dd>Subject distinguished name (DN). Required if the <b>--dn</b> option is not set.</dd> 
<dt><b>-a, --san </b><i>subjectAltName</i></dt> 
<dd>subjectAltName extension to include in request. Can be used multiple times.</dd> 
<dt><b>-P, --profile </b><i>profile</i></dt> 
<dd>Certificate profile name to be included in the certificate request. Can be any UTF8 string. Supported e.g. by <b>openxpki</b> (with profiles <i>pc-client</i>, <i>tls-server</i>, etc.) or <b>pki --issue</b> (with profiles <i>server</i>, <i>client</i>, <i>dual</i>, or <i>ocsp</i>) that are translated into corresponding Extended Key Usage (EKU) flags in the generated X.509 certificate.</dd> 
<dt><b>-e, --flag </b><i>flag</i></dt> 
<dd>Add extendedKeyUsage flag. One of <i>serverAuth</i>, <i>clientAuth</i>, <i>ocspSigning</i> or <i>msSmartcardLogon</i>. Can be used multiple times. Adds an X.509v3 EKU extension containing these flags to the certificate request.</dd> 
<dt><b>-p, --password </b><i>password</i></dt> 
<dd>The challengePassword to include in the certificate request.</dd> 
<dt><b>-o, --oldreq </b><i>file</i></dt> 
<dd>Old certificate request to be used as a template. Required if the <b>--dn</b> option is not set. The public key in the old certificate request is replaced and a fresh signature is generated using the new private key. Optionally a new challengePassword may be set using the <b>--password</b> option.</dd> 
<dt><b>-g, --digest </b><i>digest</i></dt> 
<dd>Digest to use for signature creation. One of <i>sha1</i>, <i>sha224</i>, <i>sha256</i>, <i>sha384</i>, <i>sha512</i>, <i>sha3_224</i>, <i>sha3_256</i>, <i>sha3_384</i>, or <i>sha3_512</i>. The default is determined based on the type and size of the signature key.</dd> 
<dt><b>-R, --rsa-padding </b><i>padding</i></dt> 
<dd>Padding to use for RSA signatures. Either <i>pkcs1</i> or <i>pss</i>, defaults to <i>pkcs1</i>.</dd> 
<dt><b>-f, --outform </b><i>encoding</i></dt> 
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Generate a certificate request for an RSA key, with a subjectAltName extension and a TLS-server profile:</p>

<pre>  pki --req --in key.der --dn &quot;C=CH, O=strongSwan, CN=moon&quot; \
      --san moon@strongswan.org --profile server &gt; req.der
</pre>
<p>Generate a certificate request for a renewed key based on an existing template</p>

<pre>  pki --req --in myNewKey.der --oldreq myReq.der &gt; myNewReq.der
</pre>
<p>Generate a certificate request for an ECDSA key and a different digest:</p>

<pre>  pki --req --in key.der --type ecdsa --digest sha256 \
      --dn &quot;C=CH, O=strongSwan, CN=carol&quot;  &gt; req.der
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
