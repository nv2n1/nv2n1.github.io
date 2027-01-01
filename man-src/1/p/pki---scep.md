---
title: "pki---scep(1)"
name: "pki---scep"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---scep/"
description: "pki --scep – Enroll an X.509 certificate with a SCEP server"
---

<p>pki --scep – Enroll an X.509 certificate with a SCEP server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --scep</code></td> <td><b>--url </b><i>url</i> [<b>--in</b> <i>file</i>] [<b>--dn </b> <i>distinguished-name</i>] [<b>--san</b> <i>subjectAltName</i>] [<b>--profile</b> <i>profile</i>] [<b>--password</b> <i>password</i>] <b>--ca-cert-enc </b><i>file</i> <b>--ca-cert-sig </b><i>file</i> [<b>--cacert</b> <i>file</i>] <b>[--cert </b><i>file</i> <b>--key </b><i>file</i><b>]</b> [<b>--cipher</b> <i>cipher</i>] [<b>--digest</b> <i>digest</i>] [<b>--rsa-padding</b> <i>padding</i>] [<b>--interval</b> <i>time</i>] [<b>--maxpolltime</b> <i>time</i>] [<b>--outform</b> <i>encoding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --scep</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --scep</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) sends a PKCS#10 certificate request in an encrypted and signed PKCS#7 container via HTTP to a SCEP server using the Simple Certificate Enrollment Protocol (RFC 8894). After successful authorization which with manual authentication requires periodic polling by the enrollment client, the SCEP server returns an X.509 certificate signed by the CA.</p>
<p>Before the expiry of the current certificate, a new client certificate based on a fresh RSA private key can be requested, using the old certificate and the old key for automatic authentication with the SCEP server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-u, --url </b><i>url</i></dt> 
<dd>URL of the SCEP server.</dd> 
<dt><b>-i, --in </b><i>file</i></dt> 
<dd>RSA private key. If not given the key is read from <i>STDIN</i>.</dd> 
<dt><b>-d, --dn </b><i>distinguished-name</i></dt> 
<dd>Subject distinguished name (DN). Required unless --cert is given.</dd> 
<dt><b>-a, --san </b><i>subjectAltName</i></dt> 
<dd>subjectAltName extension to include in request. Can be used multiple times.</dd> 
<dt><b>-P, --profile </b><i>profile</i></dt> 
<dd>Certificate profile name to be included in the certificate request. Can be any UTF8 string. Supported e.g. by the <b>openxpki</b> SCEP server with profiles (<i>pc-client</i>, <i>tls-server</i>, etc.) that are translated into corresponding Extended Key Usage (EKU) flags in the generated X.509 certificate.</dd> 
<dt><b>-p, --password </b><i>password</i></dt> 
<dd>The challengePassword to include in the certificate request.</dd> 
<dt><b>-e, --cacert-enc </b><i>file</i></dt> 
<dd>CA or RA certificate for encryption</dd> 
<dt><b>-s, --cacert-sig </b><i>file</i></dt> 
<dd>CA certificate for signature verification</dd> 
<dt><b>-C, --cacert </b><i>file</i></dt> 
<dd>Additional CA certificate in the trust chain used for signature verification. Can be used multiple times.</dd> 
<dt><b>-c, --cert </b><i>file</i></dt> 
<dd>Client certificate to be renewed.</dd> 
<dt><b>-k, --key </b><i>file</i></dt> 
<dd>Client RSA private key to be replaced.</dd> 
<dt><b>-E, --cipher </b><i>cipher</i></dt> 
<dd>Cipher used for symmetric encryption. Either <i>aes</i> (the default) or <i>des3</i>.</dd> 
<dt><b>-g, --digest </b><i>digest</i></dt> 
<dd>Digest to use for signature creation. One of <i>sha256</i> (the default), <i>sha384</i>, <i>sha512</i>, or <i>sha1</i>.</dd> 
<dt><b>-R, --rsa-padding </b><i>padding</i></dt> 
<dd>Padding to use for RSA signatures. Either <i>pkcs1</i> (the default) or <i>pss</i>.</dd> 
<dt><b>-t, --interval </b><i>time</i></dt> 
<dd>Poll interval in seconds, defaults to <i>60s</i>.</dd> 
<dt><b>-m, --maxpolltime </b><i>time</i></dt> 
<dd>Maximum poll time in seconds, defaults to <i>0</i> which means unlimited polling.</dd> 
<dt><b>-f, --outform </b><i>encoding</i></dt> 
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To save some typing work the following command line options are stored in a <i>scep.opt</i> file:</p>

<pre>--url http://pki.strongswan.org:8080/scep
--cacert-enc myra.crt
--cacert-sig myca-1.crt
--cacert myca.crt
</pre>
<p>With the following command, an X.509 certificate signed by the intermediate CA is requested from a SCEP server:</p>

<pre>pki --options scep.opt --in moonKey.der --san &quot;moon.strongswan.org&quot; \
    --dn &quot;C=CH, O=strongSec GmbH, CN=moon.strongswan.org&quot; &gt; moonCert.der
transaction ID: 4DFCF31CB18A9B5333CCEC6F99CF230E4524E334
  using certificate &quot;C=CH, O=strongSwan Project, CN=SCEP RA&quot;
  using trusted intermediate ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
  SCEP request pending, polling indefinitely every 60 seconds
  going to sleep for 60 seconds
transaction ID: 4DFCF31CB18A9B5333CCEC6F99CF230E4524E334
  ...
  going to sleep for 60 seconds
Issued certificate &quot;C=CH, O=strongSwan Project, CN=moon.strongswan.org&quot;
  serial: 1e:ff:22:7b:6e:d7:4c:c1:8a:06
  using certificate &quot;C=CH, O=strongSwan Project, CN=moon.strongswan.org&quot;
  using trusted intermediate ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
Issued certificate is trusted, valid from Aug 22 18:56:23 2022 until Aug 22 18:56:23 2023 (currently valid)
</pre>
<p>A certificate about to expire can be renewed with the command:</p>

<pre>pki --options scep.opt --in moonNewKey.der --san &quot;moon.strongswan.org&quot; \
    --dn &quot;C=CH, O=strongSec GmbH, CN=moon.strongswan.org&quot; \
    --cert moonCert.der --key moonKey.der &gt; moonNewCert.der
transaction ID: A9A63D028CC439F68452D125C4DBA025E67DBA95
  using certificate &quot;C=CH, O=strongSwan Project, CN=SCEP RA&quot;
  using trusted intermediate ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
Issued certificate &quot;C=CH, O=strongSwan Project, CN=moon.strongswan.org&quot;
  serial: 1f:ff:b2:78:43:a2:9d:85:00:38
  using certificate &quot;C=CH, O=strongSwan Project, CN=moon.strongswan.org&quot;
  using trusted intermediate ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
Issued certificate is trusted, valid from Jul 20 15:05:33 2023 until Jul 20 15:05:33 2024 (currently valid)</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
