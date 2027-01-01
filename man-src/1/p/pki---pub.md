---
title: "pki---pub(1)"
name: "pki---pub"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---pub/"
description: "pki --pub – Extract a public key from a private key or certificate"
---

<p>pki --pub – Extract a public key from a private key or certificate</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --pub</code></td> <td>[<b>--in</b> <i>file</i>|<i><b>--keyid</b></i> <i>hex</i>] [<b>--type</b> <i>type</i>] [<b>--outform</b> <i>encoding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --pub</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --pub</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) extracts public keys from a private keys and certificates.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-i, --in </b><i>file</i></dt> 
<dd>Input file. If not given the input is read from <i>STDIN</i>.</dd> 
<dt><b>-x, --keyid </b><i>hex</i></dt> 
<dd>Smartcard or TPM private key object handle in hex format with an optional 0x prefix.</dd> 
<dt><b>-t, --type </b><i>type</i></dt> 
<dd>Type of input. One of <i>priv</i> (private key), <i>rsa</i> (RSA private key), <i>ecdsa</i> (ECDSA private key), <i>pub</i> (public key), <i>pkcs10</i> (PKCS#10 certificate request), or <i>x509</i> (X.509 certificate), defaults to <i>priv</i>.</dd> 
<dt><b>-f, --outform </b><i>encoding</i></dt> 
<dd>Encoding of the extracted public key. One of <i>der</i> (ASN.1 DER), <i>pem</i> (Base64 PEM), <i>dnskey</i> (RFC 3110 DNS key), or <i>sshkey</i> (RFC 4253 SSH key), defaults to <i>der</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Extract the public key from an RSA private key:</p>

<pre>  pki --pub --in key.der &gt; pub.der
</pre>
<p>Extract the public key from an X.509 certificate:</p>

<pre>  pki --pub --in cert.der --type x509 &gt; pub.der
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
