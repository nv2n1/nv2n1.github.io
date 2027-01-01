---
title: "pki---signcrl(1)"
name: "pki---signcrl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---signcrl/"
description: "pki --signcrl – Issue a Certificate Revocation List (CRL) using a CA certificate and key"
---

<p>pki --signcrl – Issue a Certificate Revocation List (CRL) using a CA certificate and key</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --signcrl</code></td> <td><b>--cakey </b><i>file</i><b>|--cakeyid </b><i>hex</i> <b>--cacert </b><i>file</i> [<b>--lifetime</b> <i>days</i>] [<b>--this-update</b> <i>datetime</i>] [<b>--next-update</b> <i>datetime</i>] [<b>--lastcrl</b> <i>crl</i>] [<b>--basecrl</b> <i>crl</i>] [<b>--crluri</b> <i>uri</i>] [<b>--digest</b> <i>digest</i>] [<b>--rsa-padding</b> <i>padding</i>] [<b>[<b>--reason </b><i>reason</i>] [<b>--date </b><i>ts</i>] <b>--cert </b><i>file</i><b>|--serial </b><i>hex</i></b>] [<b>--critical</b> <i>oid</i>] [<b>--outform</b> <i>encoding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --signcrl</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --signcrl</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) is used to issue a Certificate Revocation List (CRL) using a CA certificate and private key.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-k, --cakey </b><i>file</i></dt> 
<dd>CA private key file. Either this or <b>--cakeyid</b> is required.</dd> 
<dt><b>-x, --cakeyid </b><i>hex</i></dt> 
<dd>Smartcard or TPM CA private key object handle in hex format with an optional 0x prefix. Either this or <b>--cakey</b> is required.</dd> 
<dt><b>-c, --cacert </b><i>file</i></dt> 
<dd>CA certificate file. Required.</dd> 
<dt><b>-l, --lifetime </b><i>days</i></dt> 
<dd>Days until the CRL gets a nextUpdate, default: 15. Ignored if both an absolute start and end time are given.</dd> 
<dt><b>-F, --this-update </b><i>datetime</i></dt> 
<dd>Absolute time when the validity of the CRL begins. The datetime format is defined by the <b>--dateform</b> option.</dd> 
<dt><b>-T, --next-update </b><i>datetime</i></dt> 
<dd>Absolute time when the validity of the CRL end. The datetime format is defined by the <b>--dateform</b> option.</dd> 
<dt><b>-D, --dateform </b><i>form</i></dt> 
<dd><a href="/docs/linux/man/3-strptime/">strptime</a>(3) format for the <b>--this-update</b> and <b>--next-update</b> options, default: <b>%d.%m.%y %T</b></dd> 
<dt><b>-a, --lastcrl </b><i>crl</i></dt> 
<dd>CRL of lastUpdate to copy revocations from.</dd> 
<dt><b>-b, --basecrl </b><i>crl</i></dt> 
<dd>Base CRL to create a delta CRL for.</dd> 
<dt><b>-u, --crluri </b><i>uri</i></dt> 
<dd>Freshest delta CRL URI to include in CRL. Can be used multiple times.</dd> 
<dt><b>-g, --digest </b><i>digest</i></dt> 
<dd>Digest to use for signature creation. One of <i>md5</i>, <i>sha1</i>, <i>sha224</i>, <i>sha256</i>, <i>sha384</i>, or <i>sha512</i>. The default is determined based on the type and size of the signature key.</dd> 
<dt><b>-R, --rsa-padding </b><i>padding</i></dt> 
<dd>Padding to use for RSA signatures. Either <i>pkcs1</i> or <i>pss</i>, defaults to <i>pkcs1</i>.</dd> 
<dt><b>-X, --critical </b><i>oid</i></dt> 
<dd>Add a critical extension with the given OID.</dd> 
<dt><b>-f, --outform </b><i>encoding</i></dt> 
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd>
</dl> <h3>Revoked Certificates</h3>
<p>Multiple revoked certificates can be added to the CRL by either providing the certificate file or the respective serial number directly. A reason and a timestamp can be configured for each revocation (they have to be given before each certificate/serial on the command line).</p>
<dl> 
<dt><b>-r, --reason </b><i>reason</i></dt> 
<dd>The reason why the certificate was revoked. One of <i>key-compromise</i>, <i>ca-compromise</i>, <i>affiliation-changed</i>, <i>superseded</i>, <i>cessation-of-operation</i>, or <i>certificate-hold</i>.</dd> 
<dt><b>-d, --date </b><i>ts</i></dt> 
<dd>Revocation date as Unix timestamp. Defaults to the current time.</dd> 
<dt><b>-z, --cert </b><i>file</i></dt> 
<dd>Certificate file to revoke.</dd> 
<dt><b>-s, --serial </b><i>hex</i></dt> 
<dd>Hexadecimal encoded serial number of the certificate to revoke.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Revoke a certificate:</p>

<pre>  pki --signcrl --cacert ca_cert.der --cakey ca_key.der \
      --reason superseded --cert cert.der &gt; crl.der
</pre>
<p>Update an existing CRL with two new revocations, using the certificate's serial number, but no reason:</p>

<pre>  pki --signcrl --cacert ca_cert.der --cakey ca_key.der \
      --lastcrl old_crl.der --serial 0123 --serial 0345 &gt; crl.der
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
