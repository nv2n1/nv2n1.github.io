---
title: "pki---acert(1)"
name: "pki---acert"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---acert/"
description: "pki --acert – Issue an attribute certificate"
---

<p>pki --acert – Issue an attribute certificate</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --acert</code></td> <td>[<b>--in</b> <i>file</i>] [<b>--group</b> <i>membership</i>] <b>--issuerkey </b><i>file</i><b>|--issuerkeyid </b><i>hex</i> <b>--issuercert </b><i>file</i> [<b>--lifetime</b> <i>hours</i>] [<b>--not-before</b> <i>datetime</i>] [<b>--not-after</b> <i>datetime</i>] [<b>--serial</b> <i>hex</i>] [<b>--digest</b> <i>digest</i>] [<b>--rsa-padding</b> <i>padding</i>] [<b>--outform</b> <i>encoding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --acert</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --acert</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) is used to issue an attribute certificate using an issuer certificate with its private key and the holder certificate.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-i, --in </b><i>file</i></dt> 
<dd>Holder certificate to issue an attribute certificate for. If not given the certificate is read from <i>STDIN</i>.</dd> 
<dt><b>-m, --group </b><i>membership</i></dt> 
<dd>Group membership the attribute certificate shall certify. The specified group is included as a string. To include multiple groups, the option can be repeated.</dd> 
<dt><b>-k, --issuerkey </b><i>file</i></dt> 
<dd>Issuer private key file. Either this or <b>--issuerkeyid</b> is required.</dd> 
<dt><b>-x, --issuerkeyid </b><i>hex</i></dt> 
<dd>Smartcard or TPM issuer private key object handle in hex format with an optional h0x prefix. Either this or <b>--issuerkey</b> is required.</dd> 
<dt><b>-c, --issuercert </b><i>file</i></dt> 
<dd>Issuer certificate file. Required.</dd> 
<dt><b>-l, --lifetime </b><i>hours</i></dt> 
<dd>Hours the attribute certificate is valid, default: 24. Ignored if both an absolute start and end time are given.</dd> 
<dt><b>-F, --not-before </b><i>datetime</i></dt> 
<dd>Absolute time when the validity of the AC begins. The datetime format is defined by the <b>--dateform</b> option.</dd> 
<dt><b>-T, --not-after </b><i>datetime</i></dt> 
<dd>Absolute time when the validity of the AC ends. The datetime format is defined by the <b>--dateform</b> option.</dd> 
<dt><b>-D, --dateform </b><i>form</i></dt> 
<dd><a href="/docs/linux/man/3-strptime/">strptime</a>(3) format for the <b>--not-before</b> and <b>--not-after</b> options, default: <b>%d.%m.%y %T</b></dd> 
<dt><b>-s, --serial </b><i>hex</i></dt> 
<dd>Serial number in hex. It is randomly allocated by default.</dd> 
<dt><b>-g, --digest </b><i>digest</i></dt> 
<dd>Digest to use for signature creation. One of <i>md5</i>, <i>sha1</i>, <i>sha224</i>, <i>sha256</i>, <i>sha384</i>, or <i>sha512</i>. The default is determined based on the type and size of the signature key.</dd> 
<dt><b>-R, --rsa-padding </b><i>padding</i></dt> 
<dd>Padding to use for RSA signatures. Either <i>pkcs1</i> or <i>pss</i>, defaults to <i>pkcs1</i>.</dd> 
<dt><b>-f, --outform </b><i>encoding</i></dt> 
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To save repetitive typing, command line options can be stored in files. Lets assume <i>acert.opt</i> contains the following contents:</p>

<pre>  --issuercert aacert.der --issuerkey aakey.der --digest sha256 --lifetime 4
</pre>
<p>Then the following command can be used to issue an attribute certificate based on a holder certificate and the options above:</p>

<pre>  pki --acert --options acert.opt --in holder.der --group sales --group finance -f pem
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
