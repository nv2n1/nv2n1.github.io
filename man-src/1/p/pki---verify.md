---
title: "pki---verify(1)"
name: "pki---verify"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---verify/"
description: "pki --verify – Verify a certificate using a CA certificate"
---

<p>pki --verify – Verify a certificate using a CA certificate</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --verify</code></td> <td>[<b>--in</b> <i>file</i>] [<b>--cacert</b> <i>file</i>] [<b>--crl</b> <i>file</i>] [<b>--debug</b> <i>level</i>] [<b>--online</b>]</td> </tr>
</table><table> <tr> <td><code>pki --verify</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --verify</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) verifies a certificate using an optional CA certificate.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-i, --in </b><i>file</i></dt> 
<dd>X.509 certificate to verify. If not given it is read from <i>STDIN</i>.</dd> 
<dt><b>-c, --cacert </b><i>file</i></dt> 
<dd>CA certificate to use for trustchain verification. If not given the certificate is assumed to be self-signed. May optionally be a path to a directory from which CA certificates are loaded. Can be used multiple times.</dd> 
<dt><b>-l, --crl </b><i>file</i></dt> 
<dd>Local CRL to use for trustchain verification. May optionally be a path to a directory from which CRLs are loaded. Can be used multiple times. Implies <b>-o</b>.</dd> 
<dt><b>-o, --online</b></dt> 
<dd>Enable online CRL/OCSP revocation checking.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 if the certificate was verified successfully, 1 if the certificate is untrusted, 2 if the certificate's lifetimes are invalid, and 3 if the certificate was verified successfully but the online revocation check indicated that it has been revoked.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
