---
title: "pki---keyid(1)"
name: "pki---keyid"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---keyid/"
description: "pki --keyid – Calculate key identifiers of a key or certificate"
---

<p>pki --keyid – Calculate key identifiers of a key or certificate</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --keyid</code></td> <td>[<b>--in</b> <i>file</i>|<i><b>--keyid</b></i> <i>hex</i>] [<b>--type</b> <i>type</i>] [<b>--id</b> <i>id-type</i>] [<b>--format</b> <i>format</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --keyid</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --keyid</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) calculates key identifiers of private keys and certificates.</p> <h2>OPTIONS</h2>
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
<dd>Type of input. One of <i>priv</i> (private key), <i>rsa</i> (RSA private key), <i>ecdsa</i> (ECDSA private key), <i>pub</i> (public key), <i>pkcs10</i> (PKCS#10 certificate request), <i>x509</i> (X.509 certificate), defaults to <i>priv</i>.</dd> 
<dt><b>-I, --id </b><i>id-type</i></dt> 
<dd>Type of identifier. One of <i>all</i> (all identifiers), <i>spk</i> (SHA-1 hash of subjectPublicKey), <i>spki</i> (SHA-1 hash of subjectPublicKeyInfo), defaults to <i>all</i>.</dd> 
<dt><b>-f, --format </b><i>format</i></dt> 
<dd>Output format. One of <i>pretty</i> (user-readable output), <i>hex</i> (hexadecimal encoding), <i>base64</i> (Base64 encoding), <i>bin</i> (raw binary data), defaults to <i>pretty</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Calculate key identifiers of an RSA private key:</p>

<pre>  $ pki --keyid --in key.der
  subjkey (SHA-1 of subjectPublicKey):
               6a:9c:74:d1:f8:89:79:89:f6:5a:94:e9:89:f1...
  keyid (SHA-1 of subjectPublicKeyInfo):
               6e:55:dc:7e:9c:a5:58:d9:5b:e3:c7:13:14:e1...
</pre>
<p>Calculate key identifiers of an X.509 certificate:</p>

<pre>  $ pki --keyid --in cert.der --type x509
  subjkey (SHA-1 of subjectPublicKey):
               6a:9c:74:d1:f8:89:79:89:f6:5a:94:e9:89:f1...
  keyid (SHA-1 of subjectPublicKeyInfo):
               6e:55:dc:7e:9c:a5:58:d9:5b:e3:c7:13:14:e1...
</pre>
<p>Calculate keyid in simple hex encoding of an X.509 certificate:</p>

<pre>  $ pki --keyid --in cert.der --type x509 --id spki --format hex
  6e55dc7e9ca558d95be3c71314e1...
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
