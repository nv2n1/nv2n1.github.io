---
title: "strongswan_pki-self(1)"
name: "strongswan_pki-self"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strongswan_pki-self/"
description: "pki –self – Create a self-signed certificate"
---

<p>pki &#8211;self &#8211; Create a self-signed certificate</p>
<h2>Synopsis</h2>
<p>[<code>--in</code> <i>file</i>|<i></i><code>--keyid</code> <i>hex</i>] [ <code>--type </code><i>t</i> ] <code>--dn~</code><i>distinguished-name</i> [ <code>--san </code><i>subjectAltName</i> ] [ <code>--lifetime </code><i>days</i> ] [ <code>--not-before </code><i>datetime</i> ] [ <code>--not-after </code><i>datetime</i> ] [ <code>--serial </code><i>hex</i> ] [ <code>--flag </code><i>flag</i> ] [ <code>--digest </code><i>digest</i> ] [ <code>--ca</code> ] [ <code>--ocsp </code><i>uri</i> ] [ <code>--pathlen </code><i>len</i> ] [ <code>--addrblock </code><i>block</i> ] [ <code>--nc-permitted </code><i>name</i> ] [ <code>--nc-excluded </code><i>name</i> ] [ <code>--policy-mapping </code><i>mapping</i> ] [ <code>--policy-explicit </code><i>len</i> ] [ <code>--policy-inhibit </code><i>len</i> ] [ <code>--policy-any </code><i>len</i> ] [ <code>--cert-policy </code><i>oid&nbsp;</i>[<code>--cps-uri&nbsp;</code><i>uri</i>]&nbsp;[<code>--user-notice&nbsp;</code><i>text</i>] ] [ <code>--outform </code><i>encoding</i> ] [ <code>--debug </code><i>level</i> ] <code>--options~</code><i>file</i> <code>-h</code> | <code>--help</code></p>
<h2>Description</h2>
<p>This sub-command of <code><a href="/docs/linux/man/1-pki/">pki</a></code>(1) is used to create a self-signed certificate.</p>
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
<dd>Type of the input key. Either <i>priv</i>, <i>rsa</i>, <i>ecdsa</i>, <i>ed25519</i> or <i>bliss</i>, defaults to <i>priv</i>.</dd>
<dt><code>-d, --dn </code><i>distinguished-name</i></dt>
<dd>Subject and issuer distinguished name (DN). Required.</dd>
<dt><code>-a, --san </code><i>subjectAltName</i></dt>
<dd>subjectAltName extension to include in certificate. Can be used multiple times.</dd>
<dt><code>-l, --lifetime </code><i>days</i></dt>
<dd>Days the certificate is valid, default: 1095. Ignored if both an absolute start and end time are given.</dd>
<dt><code>-F, --not-before </code><i>datetime</i></dt>
<dd>Absolute time when the validity of the certificate begins. The datetime format is defined by the <code>--dateform</code> option.</dd>
<dt><code>-T, --not-after </code><i>datetime</i></dt>
<dd>Absolute time when the validity of the certificate ends. The datetime format is defined by the <code>--dateform</code> option.</dd>
<dt><code>-D, --dateform </code><i>form</i></dt>
<dd><a href="/docs/linux/man/3-strptime/">strptime</a>(3) format for the <code>--not-before</code> and <code>--not-after</code> options, default: <code>%d.%m.%y %T</code></dd>
<dt><code>-s, --serial </code><i>hex</i></dt>
<dd>Serial number in hex. It is randomly allocated by default.</dd>
<dt><code>-e, --flag </code><i>flag</i></dt>
<dd>Add extendedKeyUsage flag. One of <i>serverAuth</i>, <i>clientAuth</i>, <i>crlSign</i>, or <i>ocspSigning</i>. Can be used multiple times.</dd>
<dt><code>-g, --digest </code><i>digest</i></dt>
<dd>Digest to use for signature creation. One of <i>md5</i>, <i>sha1</i>, <i>sha224</i>, <i>sha256</i>, <i>sha384</i>, or <i>sha512</i>. The default is determined based on the type and size of the signature key.</dd>
<dt><code>-f, --outform </code><i>encoding</i></dt>
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd>
<dt><code>-b, --ca</code></dt>
<dd>Include CA basicConstraint extension in certificate.</dd>
<dt><code>-o, --ocsp </code><i>uri</i></dt>
<dd>OCSP AuthorityInfoAccess URI to include in certificate. Can be used multiple times.</dd>
<dt><code>-p, --pathlen </code><i>len</i></dt>
<dd>Set path length constraint.</dd>
<dt><code>-B, --addrblock </code><i>block</i></dt>
<dd>RFC 3779 address block to include in certificate. <i>block</i> is either a CIDR subnet (such as <i>10.0.0.0/8</i>) or an arbitrary address range (<i>192.168.1.7-192.168.1.13</i>). Can be repeated to include multiple blocks. Please note that the supplied blocks are included in the certificate as is, so for standards compliance, multiple blocks must be supplied in correct order and adjacent blocks must be combined. Refer to RFC 3779 for details.</dd>
<dt><code>-n, --nc-permitted </code><i>name</i></dt>
<dd>Add permitted NameConstraint extension to certificate. For DNS or email constraints, the identity type is not always detectable by the given name. Use the <code>dns:</code> or <code>email:</code> prefix to force a constraint type.</dd>
<dt><code>-N, --nc-excluded </code><i>name</i></dt>
<dd>Add excluded NameConstraint extension to certificate. For DNS or email constraints, the identity type is not always detectable by the given name. Use the <code>dns:</code> or <code>email:</code> prefix to force a constraint type.</dd>
<dt><code>-M, --policy-mapping </code><i>issuer-oid:subject-oid</i></dt>
<dd>Add policyMapping from issuer to subject OID.</dd>
<dt><code>-E, --policy-explicit </code><i>len</i></dt>
<dd>Add requireExplicitPolicy constraint.</dd>
<dt><code>-H, --policy-inhibit </code><i>len</i></dt>
<dd>Add inhibitPolicyMapping constraint.</dd>
<dt><code>-A, --policy-any </code><i>len</i></dt>
<dd>Add inhibitAnyPolicy constraint.</dd></dl>
<h3>Certificate Policy</h3>
<p>Multiple certificatePolicy extensions can be added. Each with the following information:</p>
<dl COMPACT>
<dt><code>-P, --cert-policy </code><i>oid</i></dt>
<dd>OID to include in certificatePolicy extension. Required.</dd>
<dt><code>-C, --cps-uri </code><i>uri</i></dt>
<dd>Certification Practice statement URI for certificatePolicy.</dd>
<dt><code>-U, --user-notice </code><i>text</i></dt>
<dd>User notice for certificatePolicy.</dd></dl>
<h2>Examples</h2>
<p>Generate a self-signed certificate using the given RSA key: </p>
<p>&nbsp;&nbsp;pki &#8211;self &#8211;in key.der &#8211;dn&nbsp;&quot;C=CH, O=strongSwan, CN=moon&quot;&nbsp;\<br/>
&#8211;san moon.strongswan.org&nbsp;&gt;&nbsp;cert.der</p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/1-pki/">pki</a></code>(1)</p>
