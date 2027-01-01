---
title: "pki---pkcs7(1)"
name: "pki---pkcs7"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---pkcs7/"
description: "pki --pkcs7 – Provides PKCS#7 wrap/unwrap functions"
---

<p>pki --pkcs7 – Provides PKCS#7 wrap/unwrap functions</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --pkcs7</code></td> <td><b>--sign</b>|<b>--verify</b>|<b>--encrypt</b>|<b>--decrypt</b>|<b>--show</b> [<b>--in</b> <i>file</i>] [<b>--cert</b> <i>file</i>] [<b>--key</b> <i>file</i>] [<b>--digest</b> <i>digest</i>] [<b>--rsa-padding</b> <i>padding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --pkcs7</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --pkcs7</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) provides functions to wrap/unwrap PKCS#7 containers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-s, --sign</b></dt> 
<dd>Create PKCS#7 signed-data.</dd> 
<dt><b>-u, --verify</b></dt> 
<dd>Verify PKCS#7 signed-data.</dd> 
<dt><b>-e, --encrypt</b></dt> 
<dd>Create PKCS#7 enveloped-data.</dd> 
<dt><b>-e, --decrypt</b></dt> 
<dd>Decrypt PKCS#7 enveloped-data.</dd> 
<dt><b>-p, --show</b></dt> 
<dd>Show information about PKCS#7 container, list certificates.</dd> 
<dt><b>-i, --in </b><i>file</i></dt> 
<dd>PKCS#7 input file. If not given the input is read from <i>STDIN</i>.</dd> 
<dt><b>-k, --key </b><i>file</i></dt> 
<dd>Private key used for <b>--sign</b> and <b>--decrypt.</b></dd> 
<dt><b>-c, --cert </b><i>file</i></dt> 
<dd>Certificate for <b>--sign</b>, <b>--verify</b> and <b>--encrypt.</b> Can be used multiple times.</dd> 
<dt><b>-g, --digest </b><i>digest</i></dt> 
<dd>Digest to use for signature creation. One of <i>md5</i>, <i>sha1</i>, <i>sha224</i>, <i>sha256</i>, <i>sha384</i>, or <i>sha512</i>. The default is determined based on the type and size of the signature key.</dd> 
<dt><b>-R, --rsa-padding </b><i>padding</i></dt> 
<dd>Padding to use for RSA signatures. Either <i>pkcs1</i> or <i>pss</i>, defaults to <i>pkcs1</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
