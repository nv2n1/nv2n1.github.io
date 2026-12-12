---
title: "strongswan_pki-req(1)"
name: "strongswan_pki-req"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strongswan_pki-req/"
description: "pki –req – Create a PKCS#10 certificate request"
---

<p>pki &#8211;req &#8211; Create a PKCS#10 certificate request</p>
<h2>Synopsis</h2>
<p>[<code>--in</code> <i>file</i>|<i></i><code>--keyid</code> <i>hex</i>] [ <code>--type </code><i>type</i> ] <code>--dn~</code><i>distinguished-name</i> [ <code>--san </code><i>subjectAltName</i> ] [ <code>--password </code><i>password</i> ] [ <code>--digest </code><i>digest</i> ] [ <code>--outform </code><i>encoding</i> ] [ <code>--debug </code><i>level</i> ] <code>--options~</code><i>file</i> <code>-h</code> | <code>--help</code></p>
<h2>Description</h2>
<p>This sub-command of <code><a href="/docs/linux/man/1-pki/">pki</a></code>(1) is used to create a PKCS#10 certificate request.</p>
<h2>Options</h2>
<dl COMPACT>
<dt><code>-h, --help</code></dt>
<dd>Print usage information with a summary of the available options.</dd>
<dt><code>-v, --debug </code><i>level</i></dt>
<dd>Set debug level, default: 1.</dd>
<dt><code>-+, --options </code><i>file</i></dt>
<dd>Read command line options from <i>file</i>.</dd>
<dt><code>-i, --in </code><i>file</i></dt>
<dd>Private key input file. If not given the key is read from <i>STDIN</i>.</dd>
<dt><code>-x, --keyid </code><i>hex</i></dt>
<dd>Smartcard or TPM private key object handle in hex format with an optional 0x prefix.</dd>
<dt><code>-t, --type </code><i>type</i></dt>
<dd>Type of the input key. Either <i>priv</i>, <i>rsa</i>, <i>ecdsa</i> or <i>bliss</i>, defaults to <i>priv</i>.</dd>
<dt><code>-d, --dn </code><i>distinguished-name</i></dt>
<dd>Subject distinguished name (DN). Required.</dd>
<dt><code>-a, --san </code><i>subjectAltName</i></dt>
<dd>subjectAltName extension to include in request. Can be used multiple times.</dd>
<dt><code>-p, --password </code><i>password</i></dt>
<dd>The challengePassword to include in the certificate request.</dd>
<dt><code>-g, --digest </code><i>digest</i></dt>
<dd>Digest to use for signature creation. One of <i>md5</i>, <i>sha1</i>, <i>sha224</i>, <i>sha256</i>, <i>sha384</i>, or <i>sha512</i>. The default is determined based on the type and size of the signature key.</dd>
<dt><code>-f, --outform </code><i>encoding</i></dt>
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd></dl>
<h2>Examples</h2>
<p>Generate a certificate request for an RSA key, with a subjectAltName extension: </p>
<p>&nbsp;&nbsp;pki &#8211;req &#8211;in key.der &#8211;dn&nbsp;&quot;C=CH, O=strongSwan, CN=moon&quot;&nbsp;\<br/>
&nbsp;&#8211;san moon [at] strongswan.org&nbsp;&gt;&nbsp;req.der </p>
<p> Generate a certificate request for an ECDSA key and a different digest: </p>
<p>&nbsp;&nbsp;pki &#8211;req &#8211;in key.der &#8211;type ecdsa &#8211;digest sha256&nbsp;\<br/>
&#8211;dn&nbsp;&quot;C=CH, O=strongSwan, CN=carol&quot;&nbsp;&nbsp;&gt;&nbsp;req.der </p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/1-pki/">pki</a></code>(1)</p>
