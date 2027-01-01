---
title: "pki---issue(1)"
name: "pki---issue"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---issue/"
description: "pki --issue – Issue a certificate using a CA certificate and key"
---

<p>pki --issue – Issue a certificate using a CA certificate and key</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --issue</code></td> <td>[<b>--in</b> <i>file</i>] [<b>--type</b> <i>type</i>] <b>--cakey </b><i>file</i><b>|--cakeyid </b><i>hex</i> <b>--cacert </b><i>file</i> [<b>--dn</b> <i>subject-dn</i>] [<b>--san</b> <i>subjectAltName</i>] [<b>--lifetime</b> <i>days</i>] [<b>--not-before</b> <i>datetime</i>] [<b>--not-after</b> <i>datetime</i>] [<b>--serial</b> <i>hex</i>] [<b>--flag</b> <i>flag</i>] [<b>--digest</b> <i>digest</i>] [<b>--rsa-padding</b> <i>padding</i>] [<b>--ca</b>] [<b>--crl</b> <i>uri [<b>--crlissuer </b><i>issuer</i>]</i>] [<b>--ocsp</b> <i>uri</i>] [<b>--pathlen</b> <i>len</i>] [<b>--addrblock</b> <i>block</i>] [<b>--nc-permitted</b> <i>name</i>] [<b>--nc-excluded</b> <i>name</i>] [<b>--critical</b> <i>oid</i>] [<b>--policy-mapping</b> <i>mapping</i>] [<b>--policy-explicit</b> <i>len</i>] [<b>--policy-inhibit</b> <i>len</i>] [<b>--policy-any</b> <i>len</i>] [<b>--cert-policy</b> <i>oid [<b>--cps-uri </b><i>uri</i>] [<b>--user-notice </b><i>text</i>]</i>] [<b>--outform</b> <i>encoding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --issue</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --issue</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) is used to issue a certificate using a CA certificate and private key.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-i, --in </b><i>file</i></dt> 
<dd>Public key or PKCS#10 certificate request file to issue. If not given the key/request is read from <i>STDIN</i>.</dd> 
<dt><b>-t, --type </b><i>type</i></dt> 
<dd>Type of the input. One of <i>pub</i> (public key), <i>priv</i> (private key), <i>rsa</i> (RSA private key), <i>ecdsa</i> (ECDSA private key), <i>ed25519</i> (Ed25519 private key), <i>ed448</i> (Ed448 private key) or <i>pkcs10</i> (PKCS#10 certificate request), defaults to <i>pub</i>.</dd> 
<dt><b>-k, --cakey </b><i>file</i></dt> 
<dd>CA private key file. Either this or <b>--cakeyid</b> is required.</dd> 
<dt><b>-x, --cakeyid </b><i>hex</i></dt> 
<dd>Smartcard or TPM CA private key object handle in hex format with an optional 0x prefix. Either this or <b>--cakey</b> is required.</dd> 
<dt><b>-c, --cacert </b><i>file</i></dt> 
<dd>CA certificate file. Required.</dd> 
<dt><b>-d, --dn </b><i>subject-dn</i></dt> 
<dd>Subject distinguished name (DN) of the issued certificate.</dd> 
<dt><b>-a, --san </b><i>subjectAltName</i></dt> 
<dd>subjectAltName extension to include in certificate. Can be used multiple times.</dd> 
<dt><b>-l, --lifetime </b><i>days</i></dt> 
<dd>Days the certificate is valid, default: 1095. Ignored if both an absolute start and end time are given.</dd> 
<dt><b>-F, --not-before </b><i>datetime</i></dt> 
<dd>Absolute time when the validity of the certificate begins. The datetime format is defined by the <b>--dateform</b> option.</dd> 
<dt><b>-T, --not-after </b><i>datetime</i></dt> 
<dd>Absolute time when the validity of the certificate ends. The datetime format is defined by the <b>--dateform</b> option.</dd> 
<dt><b>-D, --dateform </b><i>form</i></dt> 
<dd><a href="/docs/linux/man/3-strptime/">strptime</a>(3) format for the <b>--not-before</b> and <b>--not-after</b> options, default: <b>%d.%m.%y %T</b></dd> 
<dt><b>-s, --serial </b><i>hex</i></dt> 
<dd>Serial number in hex. It is randomly allocated by default.</dd> 
<dt><b>-e, --flag </b><i>flag</i></dt> 
<dd>Add extendedKeyUsage flag. One of <i>serverAuth</i>, <i>clientAuth</i>, <i>crlSign</i>, <i>ocspSigning</i> or <i>msSmartcardLogon</i>. Can be used multiple times. Without modifiers, this overrides flags from PKCS#10 certificate requests. Prefixing a flag with <i>+</i> adds it to the set of flags read from the request, prefixing it with <i>-</i> removes it from that set.</dd> 
<dt><b>-g, --digest </b><i>digest</i></dt> 
<dd>Digest to use for signature creation. One of <i>md5</i>, <i>sha1</i>, <i>sha224</i>, <i>sha256</i>, <i>sha384</i>, or <i>sha512</i>. The default is determined based on the type and size of the signature key.</dd> 
<dt><b>-R, --rsa-padding </b><i>padding</i></dt> 
<dd>Padding to use for RSA signatures. Either <i>pkcs1</i> or <i>pss</i>, defaults to <i>pkcs1</i>.</dd> 
<dt><b>-f, --outform </b><i>encoding</i></dt> 
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd> 
<dt><b>-b, --ca</b></dt> 
<dd>Include CA basicConstraint extension in certificate.</dd> 
<dt><b>-u, --crl </b><i>uri</i></dt> 
<dd>CRL distribution point URI to include in certificate. Can be used multiple times.</dd> 
<dt><b>-I, --crlissuer </b><i>issuer</i></dt> 
<dd>Optional CRL issuer for the CRL at the preceding distribution point.</dd> 
<dt><b>-o, --ocsp </b><i>uri</i></dt> 
<dd>OCSP AuthorityInfoAccess URI to include in certificate. Can be used multiple times.</dd> 
<dt><b>-p, --pathlen </b><i>len</i></dt> 
<dd>Set path length constraint.</dd> 
<dt><b>-B, --addrblock </b><i>block</i></dt> 
<dd>RFC 3779 address block to include in certificate. <i>block</i> is either a CIDR subnet (such as <i>10.0.0.0/8</i>) or an arbitrary address range (<i>192.168.1.7-192.168.1.13</i>). Can be repeated to include multiple blocks. Please note that the supplied blocks are included in the certificate as is, so for standards compliance, multiple blocks must be supplied in correct order and adjacent blocks must be combined. Refer to RFC 3779 for details.</dd> 
<dt><b>-n, --nc-permitted </b><i>name</i></dt> 
<dd>Add permitted NameConstraint extension to certificate. For DNS or email constraints, the identity type is not always detectable by the given name. Use the <b>dns:</b> or <b>email:</b> prefix to force a constraint type.</dd> 
<dt><b>-N, --nc-excluded </b><i>name</i></dt> 
<dd>Add excluded NameConstraint extension to certificate. For DNS or email constraints, the identity type is not always detectable by the given name. Use the <b>dns:</b> or <b>email:</b> prefix to force a constraint type.</dd> 
<dt><b>-X, --critical </b><i>oid</i></dt> 
<dd>Add a critical extension with the given OID.</dd> 
<dt><b>-M, --policy-mapping </b><i>issuer-oid:subject-oid</i></dt> 
<dd>Add policyMapping from issuer to subject OID.</dd> 
<dt><b>-E, --policy-explicit </b><i>len</i></dt> 
<dd>Add requireExplicitPolicy constraint.</dd> 
<dt><b>-H, --policy-inhibit </b><i>len</i></dt> 
<dd>Add inhibitPolicyMapping constraint.</dd> 
<dt><b>-A, --policy-any </b><i>len</i></dt> 
<dd>Add inhibitAnyPolicy constraint.</dd>
</dl> <h3>Certificate Policy</h3>
<p>Multiple certificatePolicy extensions can be added. Each with the following information:</p>
<dl> 
<dt><b>-P, --cert-policy </b><i>oid</i></dt> 
<dd>OID to include in certificatePolicy extension. Required.</dd> 
<dt><b>-C, --cps-uri </b><i>uri</i></dt> 
<dd>Certification Practice statement URI for certificatePolicy.</dd> 
<dt><b>-U, --user-notice </b><i>text</i></dt> 
<dd>User notice for certificatePolicy.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To save repetitive typing, command line options can be stored in files. Lets assume <i>pki.opt</i> contains the following contents:</p>

<pre>  --cacert ca_cert.der --cakey ca_key.der --digest sha256
  --flag serverAuth --lifetime 1460 --type pkcs10
</pre>
<p>Then the following command can be used to issue a certificate based on a given PKCS#10 certificate request and the options above:</p>

<pre>  pki --issue --options pki.opt --in req.der &gt; cert.der
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
