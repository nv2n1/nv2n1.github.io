---
title: "pki---dn(1)"
name: "pki---dn"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---dn/"
description: "pki --dn – Extract the subject DN of an X.509 certificate"
---

<p>pki --dn – Extract the subject DN of an X.509 certificate</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --dn</code></td> <td>[<b>--in</b> <i>file</i>] [<b>--format</b> <i>format</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --dn</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --dn</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) extracts the ASN.1-encoded subject DistinguishedName (DN) of an X.509 certificate and exports it in different formats. This may be useful when strongSwan's identity parser is unable to produce the correct binary encoding from a string.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-i, --in </b><i>file</i></dt> 
<dd>Input file. If not given the input is read from <i>STDIN</i>.</dd> 
<dt><b>-t, --format </b><i>format</i></dt> 
<dd>Output format. One of <i>config</i> (strongSwan configuration compatible), <i>hex</i> (hexadecimal encoding, no prefix), <i>base64</i> (Base64 encoding, no prefix), <i>bin</i> (raw binary data), defaults to <i>config</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
