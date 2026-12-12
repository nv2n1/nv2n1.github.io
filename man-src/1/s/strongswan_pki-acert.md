---
title: "strongswan_pki-acert(1)"
name: "strongswan_pki-acert"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strongswan_pki-acert/"
description: "pki –acert – Issue an attribute certificate"
---

<p>pki &#8211;acert &#8211; Issue an attribute certificate</p>
<h2>Synopsis</h2>
<p>[ <code>--in </code><i>file</i> ] [ <code>--group </code><i>membership</i> ] <code>--issuerkey~</code><i>file</i><code>|--issuerkeyid~</code><i>hex</i> <code>--issuercert~</code><i>file</i> [ <code>--lifetime </code><i>hours</i> ] [ <code>--not-before </code><i>datetime</i> ] [ <code>--not-after </code><i>datetime</i> ] [ <code>--serial </code><i>hex</i> ] [ <code>--digest </code><i>digest</i> ] [ <code>--outform </code><i>encoding</i> ] [ <code>--debug </code><i>level</i> ] <code>--options~</code><i>file</i> <code>-h</code> | <code>--help</code></p>
<h2>Description</h2>
<p>This sub-command of <code><a href="/docs/linux/man/1-pki/">pki</a></code>(1) is used to issue an attribute certificate using an issuer certificate with its private key and the holder certificate.</p>
<h2>Options</h2>
<dl COMPACT>
<dt><code>-h, --help</code></dt>
<dd>Print usage information with a summary of the available options.</dd>
<dt><code>-v, --debug </code><i>level</i></dt>
<dd>Set debug level, default: 1.</dd>
<dt><code>-+, --options </code><i>file</i></dt>
<dd>Read command line options from <i>file</i>.</dd>
<dt><code>-i, --in </code><i>file</i></dt>
<dd>Holder certificate to issue an attribute certificate for. If not given the certificate is read from <i>STDIN</i>.</dd>
<dt><code>-m, --group </code><i>membership</i></dt>
<dd>Group membership the attribute certificate shall certify. The specified group is included as a string. To include multiple groups, the option can be repeated.</dd>
<dt><code>-k, --issuerkey </code><i>file</i></dt>
<dd>Issuer private key file. Either this or <code>--issuerkeyid</code> is required.</dd>
<dt><code>-x, --issuerkeyid </code><i>hex</i></dt>
<dd>Smartcard or TPM issuer private key object handle in hex format with an optional h0x prefix. Either this or <code>--issuerkey</code> is required.</dd>
<dt><code>-c, --issuercert </code><i>file</i></dt>
<dd>Issuer certificate file. Required.</dd>
<dt><code>-l, --lifetime </code><i>hours</i></dt>
<dd>Hours the attribute certificate is valid, default: 24. Ignored if both an absolute start and end time are given.</dd>
<dt><code>-F, --not-before </code><i>datetime</i></dt>
<dd>Absolute time when the validity of the AC begins. The datetime format is defined by the <code>--dateform</code> option.</dd>
<dt><code>-T, --not-after </code><i>datetime</i></dt>
<dd>Absolute time when the validity of the AC ends. The datetime format is defined by the <code>--dateform</code> option.</dd>
<dt><code>-D, --dateform </code><i>form</i></dt>
<dd><a href="/docs/linux/man/3-strptime/">strptime</a>(3) format for the <code>--not-before</code> and <code>--not-after</code> options, default: <code>%d.%m.%y %T</code></dd>
<dt><code>-s, --serial </code><i>hex</i></dt>
<dd>Serial number in hex. It is randomly allocated by default.</dd>
<dt><code>-g, --digest </code><i>digest</i></dt>
<dd>Digest to use for signature creation. One of <i>md5</i>, <i>sha1</i>, <i>sha224</i>, <i>sha256</i>, <i>sha384</i>, or <i>sha512</i>. The default is determined based on the type and size of the signature key.</dd>
<dt><code>-f, --outform </code><i>encoding</i></dt>
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd></dl>
<h2>Examples</h2>
<p>To save repetitive typing, command line options can be stored in files. Lets assume <i>acert.opt</i> contains the following contents: </p>
<p>&nbsp;&nbsp;&#8211;issuercert aacert.der &#8211;issuerkey aakey.der &#8211;digest sha256 &#8211;lifetime 4 </p>
<p> Then the following command can be used to issue an attribute certificate based on a holder certificate and the options above: </p>
<p>&nbsp;&nbsp;pki &#8211;acert &#8211;options acert.opt &#8211;in holder.der &#8211;group sales &#8211;group finance -f pem </p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/1-pki/">pki</a></code>(1)</p>
