---
title: "pki---print(1)"
name: "pki---print"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---print/"
description: "pki --print – Print a credential (key, certificate etc.) in human readable form"
---

<p>pki --print – Print a credential (key, certificate etc.) in human readable form</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --print</code></td> <td>[<b>--in</b> <i>file</i>|<i><b>--keyid</b></i> <i>hex</i>] [<b>--type</b> <i>type</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --print</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --print</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) prints credentials (keys, certificates etc.) in human readable form.</p> <h2>OPTIONS</h2>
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
<dd>Smartcard or TPM private key or certificate object handle in hex format with an optional 0x prefix.</dd> 
<dt><b>-t, --type </b><i>type</i></dt> 
<dd>Type of input. One of <i>x509</i> (X.509 certificate), <i>crl</i> (Certificate Revocation List, CRL), <i>ac</i> (Attribute Certificate), <i>pub</i> (public key), <i>priv</i> (private key), <i>rsa</i> (RSA private key), <i>ecdsa</i> (ECDSA private key), <i>ed25519</i> (Ed25519 private key), <i>ed448</i> (Ed448 private key), <i>ocsp-req</i> (OCSP request), <i>ocsp-rsp</i> (OCSP response), defaults to <i>x509</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
