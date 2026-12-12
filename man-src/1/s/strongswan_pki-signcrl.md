---
title: "strongswan_pki-signcrl(1)"
name: "strongswan_pki-signcrl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strongswan_pki-signcrl/"
description: "pki –signcrl – Issue a Certificate Revocation List (CRL) using a CA certificate and key"
---

<p>pki &#8211;signcrl &#8211; Issue a Certificate Revocation List (CRL) using a CA certificate and key</p>
<h2>Synopsis</h2>
<p><code>--cakey~</code><i>file</i><code>|--cakeyid~</code><i>hex</i> <code>--cacert~</code><i>file</i> [ <code>--lifetime </code><i>days</i> ] [ <code>--this-update </code><i>datetime</i> ] [ <code>--next-update </code><i>datetime</i> ] [ <code>--lastcrl </code><i>crl</i> ] [ <code>--basecrl </code><i>crl</i> ] [ <code>--crluri </code><i>uri</i> ] [ <code>--digest </code><i>digest</i> ] [ [<code>--reason&nbsp;</code><i>reason</i>]&nbsp;[<code>--date&nbsp;</code><i>ts</i>]&nbsp;<code>--cert&nbsp;</code><i>file</i><code>|--serial&nbsp;</code><i>hex</i> ] [ <code>--outform </code><i>encoding</i> ] [ <code>--debug </code><i>level</i> ] <code>--options~</code><i>file</i> <code>-h</code> | <code>--help</code></p>
<h2>Description</h2>
<p>This sub-command of <code><a href="/docs/linux/man/1-pki/">pki</a></code>(1) is used to issue a Certificate Revocation List (CRL) using a CA certificate and private key.</p>
<h2>Options</h2>
<dl COMPACT>
<dt><code>-h, --help</code></dt>
<dd>Print usage information with a summary of the available options.</dd>
<dt><code>-v, --debug </code><i>level</i></dt>
<dd>Set debug level, default: 1.</dd>
<dt><code>-+, --options </code><i>file</i></dt>
<dd>Read command line options from <i>file</i>.</dd>
<dt><code>-k, --cakey </code><i>file</i></dt>
<dd>CA private key file. Either this or <code>--cakeyid</code> is required.</dd>
<dt><code>-x, --cakeyid </code><i>hex</i></dt>
<dd>Smartcard or TPM CA private key object handle in hex format with an optional 0x prefix. Either this or <code>--cakey</code> is required.</dd>
<dt><code>-c, --cacert </code><i>file</i></dt>
<dd>CA certificate file. Required.</dd>
<dt><code>-l, --lifetime </code><i>days</i></dt>
<dd>Days until the CRL gets a nextUpdate, default: 15. Ignored if both an absolute start and end time are given.</dd>
<dt><code>-F, --this-update </code><i>datetime</i></dt>
<dd>Absolute time when the validity of the CRL begins. The datetime format is defined by the <code>--dateform</code> option.</dd>
<dt><code>-T, --next-update </code><i>datetime</i></dt>
<dd>Absolute time when the validity of the CRL end. The datetime format is defined by the <code>--dateform</code> option.</dd>
<dt><code>-D, --dateform </code><i>form</i></dt>
<dd><a href="/docs/linux/man/3-strptime/">strptime</a>(3) format for the <code>--this-update</code> and <code>--next-update</code> options, default: <code>%d.%m.%y %T</code></dd>
<dt><code>-a, --lastcrl </code><i>crl</i></dt>
<dd>CRL of lastUpdate to copy revocations from.</dd>
<dt><code>-b, --basecrl </code><i>crl</i></dt>
<dd>Base CRL to create a delta CRL for.</dd>
<dt><code>-u, --crluri </code><i>uri</i></dt>
<dd>Freshest delta CRL URI to include in CRL. Can be used multiple times.</dd>
<dt><code>-g, --digest </code><i>digest</i></dt>
<dd>Digest to use for signature creation. One of <i>md5</i>, <i>sha1</i>, <i>sha224</i>, <i>sha256</i>, <i>sha384</i>, or <i>sha512</i>. The default is determined based on the type and size of the signature key.</dd>
<dt><code>-f, --outform </code><i>encoding</i></dt>
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd></dl>
<h3>Revoked Certificates</h3>
<p>Multiple revoked certificates can be added to the CRL by either providing the certificate file or the respective serial number directly. A reason and a timestamp can be configured for each revocation (they have to be given before each certificate/serial on the command line).</p>
<dl COMPACT>
<dt><code>-r, --reason </code><i>reason</i></dt>
<dd>The reason why the certificate was revoked. One of <i>key-compromise</i>, <i>ca-compromise</i>, <i>affiliation-changed</i>, <i>superseded</i>, <i>cessation-of-operation</i>, or <i>certificate-hold</i>.</dd>
<dt><code>-d, --date </code><i>ts</i></dt>
<dd>Revocation date as Unix timestamp. Defaults to the current time.</dd>
<dt><code>-z, --cert </code><i>file</i></dt>
<dd>Certificate file to revoke.</dd>
<dt><code>-s, --serial </code><i>hex</i></dt>
<dd>Hexadecimal encoded serial number of the certificate to revoke.</dd></dl>
<h2>Examples</h2>
<p>Revoke a certificate: </p>
<p>&nbsp;&nbsp;pki &#8211;signcrl &#8211;cacert ca_cert.der &#8211;cakey ca_key.der&nbsp;\<br/>
&#8211;reason superseded &#8211;cert cert.der&nbsp;&gt;&nbsp;crl.der </p>
<p> Update an existing CRL with two new revocations, using the certificate&#8217;s serial number, but no reason: </p>
<p>&nbsp;&nbsp;pki &#8211;signcrl &#8211;cacert ca_cert.der &#8211;cakey ca_key.der&nbsp;\<br/>
&#8211;lastcrl old_crl.der &#8211;serial 0123 &#8211;serial 0345&nbsp;&gt;&nbsp;crl.der </p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/1-pki/">pki</a></code>(1)</p>
