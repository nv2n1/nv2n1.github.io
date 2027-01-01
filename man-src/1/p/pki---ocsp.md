---
title: "pki---ocsp(1)"
name: "pki---ocsp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---ocsp/"
description: "pki --ocsp – OCSP request parser and OCSP responder."
---

<p>pki --ocsp – OCSP request parser and OCSP responder.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --ocsp</code></td> <td>[<b>--in</b> <i>file</i>] [<b>--cacert</b> <i>file</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --ocsp</code></td> <td><b>--respond</b> [<b>--in</b> <i>file</i>] <b>--cacert </b><i>file</i> [<b>--key</b> <i>file</i>|<i><b>--keyid</b></i> <i>hex</i><b>]</b> [<b>--cert</b> <i>file</i>|<i><b>--certid</b></i> <i>hex</i><b>]</b> [<b>--index</b> <i>file</i>] [<b>--lifetime</b> <i>minutes</i>] [<b>--digest</b> <i>digest</i>] [<b>--rsa-padding</b> <i>padding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --ocsp</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --ocsp</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) parses an <b>Online Certificate Status Protocol</b> (OCSP) request as defined by RFC 6960 and with the <b>--respond</b> option generates an OCSP response based on the OCSP request. The certificate status for this may be provided by plugins so if not using the <b>--index</b> option, this currently requires the <b>openxpki</b> and <b>mysql</b> plugins in order to directly access the internal <b>certificate</b> database of an <b>OpenXPKI</b> (https://openxpki.org) server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-i, --in </b><i>file</i></dt> 
<dd>OCSP request. If not given, the OCSP request is read from <i>STDIN</i>.</dd> 
<dt><b>-C, --cacert </b><i>file</i></dt> 
<dd>CA certificate corresponding to one of the issuer hashes contained in the OCSP request. If the OCSP request is signed, a CA certificate forming the trust chain. Can be used multiple times.</dd> 
<dt><b>-k, --key </b><i>file</i></dt> 
<dd>OCSP signer key. Can be used multiple times.</dd> 
<dt><b>-K, --keyid </b><i>hex</i></dt> 
<dd>Smartcard or TPM 2.0 OCSP signer key object handle. Can be used multiple times.</dd> 
<dt><b>-c, --cert </b><i>file</i></dt> 
<dd>OCSP signer certificate (if it is not a CA certificate). Can be used multiple times.</dd> 
<dt><b>-X, --certid </b><i>hex</i></dt> 
<dd>Smartcard or TPM 2.0 OCSP signer certificate object handle. Can be used multiple times.</dd> 
<dt><b>-x, --index </b><i>file</i></dt> 
<dd>OpenSSL-style index.txt providing information about the status of certificates issued by the CA certificate loaded immediately before. Can be used multiple times if the status for multiple CAs should be provided, just make sure to pass each index.txt file right after the corresponding CA certificate. <p>See below for a description of the structure of these files.</p> </dd> 
<dt><b>-l, --lifetime </b><i>minutes</i></dt> 
<dd>Validity in minutes of the OCSP response (if missing, nextUpdate is omitted).</dd> 
<dt><b>-g, --digest </b><i>digest</i></dt> 
<dd>Digest to use for signature creation. One of <i>md5</i>, <i>sha1</i>, <i>sha224</i>, <i>sha256</i>, <i>sha384</i>, or <i>sha512</i>, <i>sha3_224</i>, <i>sha3_256</i>, <i>sha3_384</i>, <i>sha3_512</i>. The default is determined based on the type and size of the OCSP signing key.</dd> 
<dt><b>-R, --rsa-padding </b><i>padding</i></dt> 
<dd>Padding to use for RSA signatures. Either <i>pkcs1</i> or <i>pss</i>, defaults to <i>pkcs1</i>.</dd>
</dl> <h2>INDEX.TXT DESCRIPTION</h2>
<p>Each line in an index.txt file consists of six columns that are separated by tab characters:</p>
<p>The first column denotes the certificate status, which can be either &quot;V&quot; (for valid), &quot;E&quot; (for expired, treated like valid), or &quot;R&quot; (for revoked).</p>
<p>The second column contains the certificate's expiration date and time in UTC in the format YYMMDDHHMMSSZ. This field is ignored by the command but must not be empty.</p>
<p>The third column is the revocation date and time in UTC in the format YYMMDDHHMMSSZ and an optional revocation reason that immediately follows it, separated by a comma. Valid reasons are &quot;keyCompromise&quot;, &quot;CACompromise&quot;, &quot;affiliationChanged&quot;, &quot;superseded&quot;, &quot;cessationOfOperation&quot;, &quot;certificateHold&quot;, and &quot;removeFromCRL&quot;, any other value or omitting a reason results in &quot;unspecified&quot;.</p>
<p>The fourth column contains the certificate's serial number in hexadecimal encoding.</p>
<p>The fifth and sixth columns are both ignored by the command, so they may be omitted completely. They can contain a path to the certificate (usually set to &quot;unknown&quot;) and the certificate's subject DN with slashes separating the RDNs.</p>
<p>Example index.txt:</p>

<pre>V    310930122422Z       03  unknown /C=CH/O=strongSwan/CN=moon...
V    310930122422Z       04  unknown /C=CH/O=strongSwan/CN=sun...
R    310930122422Z   231002122422Z,keyCompromise 88
V    Z       05
</pre>
<p>Note that the fields are separated by tabs. So if a certificate is valid, two tabs follow after the expiration date. The third line in this example only specifies the relevant first four columns, the fourth even uses a dummy expiration date.</p> <h2>EXAMPLES</h2>
<p>Show the raw content of an OCSP request:</p>

<pre>pki --ocsp --in req_ca.der
nonce:               5b:14:e3:cc:d5:b2:65:ec:c4:0d:c3:11:37:6a:9d:71
  issuerKeyHash:     b6:76:79:95:b5:58:..:06:93:f3:39:79:19 (no match)
  issuerNameHash:    af:25:78:ce:fc:15:..:67:95:81:31:a3:4d (no match)
  serialNumber:      4f:33:21:1d:4d:fd:9b:db
  issuerKeyHash:     b6:76:79:95:b5:58:..:06:93:f3:39:79:19 (no match)
  issuerNameHash:    af:25:78:ce:fc:15:..:67:95:81:31:a3:4d (no match)
  serialNumber:      68:f2:93:10:65:d0:5e:d1
</pre>
<p>Show the content of the same OCSP request if the issuer certificate is given:</p>

<pre>pki --ocsp --in req_ca.der --cacert cacert.pem
nonce:               5b:14:e3:cc:d5:b2:65:ec:c4:0d:c3:11:37:6a:9d:71
issuer:             &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  issuerKeyHash:     b6:76:79:95:b5:58:..:06:93:f3:39:79:19 (ok)
  issuerNameHash:    af:25:78:ce:fc:15:..:67:95:81:31:a3:4d (ok)
  serialNumber:      4f:33:21:1d:4d:fd:9b:db
issuer:             &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  issuerKeyHash:     b6:76:79:95:b5:58:..:06:93:f3:39:79:19 (ok)
  issuerNameHash:    af:25:78:ce:fc:15:..:67:95:81:31:a3:4d (ok)
  serialNumber:      68:f2:93:10:65:d0:5e:d1
</pre>
<p>Respond to the OCSP request above, with the OCSP response signed by the CA itself:</p>

<pre>pki --ocsp --respond --in req_ca.der --cacert cacert.pem --key cakey.pem \
           --lifetime 10 &gt; rsp_ca.der
nonce:               5b:14:e3:cc:d5:b2:65:ec:c4:0d:c3:11:37:6a:9d:71
issuer:             &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  issuerKeyHash:     b6:76:79:95:b5:58:..:06:93:f3:39:79:19 (ok)
  issuerNameHash:    af:25:78:ce:fc:15:..:67:95:81:31:a3:4d (ok)
  serialNumber:      4f:33:21:1d:4d:fd:9b:db
  thisUpdate:        Oct 19 15:54:15 UTC 2023
  nextUpdate:        Oct 19 16:04:15 UTC 2023
  certValidation:    GOOD
issuer:             &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  issuerKeyHash:     b6:76:79:95:b5:58:..:06:93:f3:39:79:19 (ok)
  issuerNameHash:    af:25:78:ce:fc:15:..:67:95:81:31:a3:4d (ok)
  serialNumber:      68:f2:93:10:65:d0:5e:d1
  thisUpdate:        Oct 19 15:54:15 UTC 2023
  nextUpdate:        Oct 19 16:04:15 UTC 2023
  certValidation:    GOOD
trusted signer:     &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
ocspResponseStatus:  successful
</pre>
<p>Respond to a signed OCSP request providing the complete trust chain:</p>

<pre>pki --ocsp --respond --in req_signed.der --cacert cacert.pem --cacert issuer1.pem \
           --key signerKey1.pem --cert signerCert1.pem --lifetime 10 &gt; rsp_signed.der
requestor:          &quot;C=CH, O=strongSwan Project, CN=vpn.strongswan.org&quot;
  using certificate &quot;C=CH, O=strongSwan Project, CN=vpn.strongswan.org&quot;
  using trusted intermediate ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA 1&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
requestor is trusted
nonce:               a8:0f:29:0f:08:9c:29:c1:0d:a8:cb:b0:21:fa:e1:f7
issuer:             &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA 1&quot;
  issuerKeyHash:     5a:1b:ec:17:f0:6d:..:a2:c8:e7:6a:84:20 (ok)
  issuerNameHash:    df:1e:24:71:96:e6:..:b9:82:18:45:e7:09 (ok)
  serialNumber:      04:ff:cc:8d:36:91:cb:35:d7:c4
  thisUpdate:        Oct 19 16:30:54 UTC 2023
  nextUpdate:        Oct 19 16:40:54 UTC 2023
  certValidation:    REVOKED
  revocationTime:    Mar 26 06:41:54 UTC 2023
  revocationReason:  superseded
trusted signer:     &quot;C=CH, O=strongSwan Project, CN=OCSP signer of strongSwan Issuing CA 1&quot;
ocspResponseStatus:  successful
</pre>
<p>Respond to an OCSP request containing two items from different known issuers having an OCSP signer each. The issuer of the first request item determines the OCSP signer used to sign the OCSP response:</p>

<pre>pki --ocsp --respond --in req.der --cacert issuer1.pem --cacert issuer2.pem \
           --key signerKey1.pem --cert signerCert1.pem \
           --key signerKey2.pem --cert signerCert2.pem \
           --lifetime 10 &gt; rsp_trusted.der
nonce:               a1:33:aa:bc:96:60:69:76:f3:bc:9c:88:3b:07:50:47
issuer:             &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA 2&quot;
  issuerKeyHash:     72:41:ca:f9:35:87:..:d3:83:ab:d5:89:7b (ok)
  issuerNameHash:    5e:b2:b4:42:e1:a5:..:b2:c3:9a:38:4f:cd (ok)
  serialNumber:      29:ff:36:d9:9a:21:49:61:91:1d
  thisUpdate:        Oct 19 16:02:35 UTC 2023
  nextUpdate:        Oct 19 16:12:35 UTC 2023
  certValidation:    REVOKED
  revocationTime:    Sep 22 13:13:04 UTC 2023
  revocationReason:  superseded
issuer:             &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA 1&quot;
  issuerKeyHash:     5a:1b:ec:17:f0:6d:..:a2:c8:e7:6a:84:20 (ok)
  issuerNameHash:    df:1e:24:71:96:e6:..:b9:82:18:45:e7:09 (ok)
  serialNumber:      10:ff:45:9a:6d:ee:4c:ec:7c:97
  thisUpdate:        Oct 19 16:02:35 UTC 2023
  nextUpdate:        Oct 19 16:12:35 UTC 2023
  certValidation:    FAILED
there are multiple known issuers
trusted signer:     &quot;C=CH, O=strongSwan Project, CN=OCSP signer of strongSwan Issuing CA 2&quot;
ocspResponseStatus:  successful
</pre>
<p>Repeat the OCSP response above but with a self-signed OCSP signing certificate</p>

<pre>pki --ocsp --respond --in req.der --cacert issuer1.pem --cacert issuer2.pem \
           --key signerKey.pem --cert signerCert.pem --lifetime 10 &gt; rsp_self_signed.der
nonce:               a1:33:aa:bc:96:60:69:76:f3:bc:9c:88:3b:07:50:47
issuer:             &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA 2&quot;
  issuerKeyHash:     72:41:ca:f9:35:87:..:d3:83:ab:d5:89:7b (ok)
  issuerNameHash:    5e:b2:b4:42:e1:a5:..:b2:c3:9a:38:4f:cd (ok)
  serialNumber:      29:ff:36:d9:9a:21:49:61:91:1d
  thisUpdate:        Oct 19 16:13:23 UTC 2023
  nextUpdate:        Oct 19 16:23:23 UTC 2023
  certValidation:    REVOKED
  revocationTime:    Sep 22 13:13:04 UTC 2023
  revocationReason:  superseded
issuer:             &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA 1&quot;
  issuerKeyHash:     5a:1b:ec:17:f0:6d:..:a2:c8:e7:6a:84:20 (ok)
  issuerNameHash:    df:1e:24:71:96:e6:..:b9:82:18:45:e7:09 (ok)
  serialNumber:      10:ff:45:9a:6d:ee:4c:ec:7c:97
  thisUpdate:        Oct 19 16:13:23 UTC 2023
  nextUpdate:        Oct 19 16:23:23 UTC 2023
  certValidation:    GOOD
there are multiple known issuers
self-signed signer: &quot;C=CH, O=strongSwan Project, CN=strongSwan OCSP signer&quot;
ocspResponseStatus:  successful
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
