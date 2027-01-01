---
title: "pki---scepca(1)"
name: "pki---scepca"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---scepca/"
description: "pki --scepca – Get CA [and RA] certificate[s] from a SCEP server"
---

<p>pki --scepca – Get CA [and RA] certificate[s] from a SCEP server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --scepca</code></td> <td><b>--url </b><i>url</i> [<b>--caout</b> <i>file</i>] [<b>--raout</b> <i>file</i>] [<b>--outform</b> <i>encoding</i>] [<b>--force</b>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --scepca</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --scepca</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) gets CA and RA certificates via http from a SCEP server using the <i>GetCACert</i> command of the Simple Certificate Enrollment Protocol (RFC 8894).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-u, --url </b><i>url</i></dt> 
<dd>URL of the SCEP server.</dd> 
<dt><b>-c, --caout </b><i>file</i></dt> 
<dd>If present, path where the fetched root CA certificate file is stored to. If several CA certificates are downloaded, then the value of <b>--caout</b> is used as a template to derive unique filenames (*-1, *-2, etc.) for the intermediate or sub CA certificates. If a file suffix is missing, then depending on the value of <b>--outform</b> either .<i>der</i> (the default) or .<i>pem</i> is automatically appended. If the <b>--caout</b> option is missing and <b>--outform</b> is set to <i>pem</i> then a PEM-encoded CA certificate bundle is written to <i>stdout</i>.</dd> 
<dt><b>-r, --raout </b><i>file</i></dt> 
<dd>If present, path where the fetched RA certificate file is stored to. If multiple RA certificates are available, then the value of <b>--raout</b> is used as a template to derive unique filenames (*-2, etc.). If the <b>--raout</b> option is missing, then the value of <b>--caout</b> is used as a template to derive unique filenames (*-ra, *-ra-2, etc.) for the RA certificates. If a file suffix is missing, then depending on the value of <b>--outform</b> either .<i>der</i> (the default) or .<i>pem</i> is automatically appended.</dd> 
<dt><b>-f, --outform </b><i>encoding</i></dt> 
<dd>Encoding of the created certificate file. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd> 
<dt><b>-F, --force</b></dt> 
<dd>Force overwrite of existing files.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A SCEP server sends a root CA and an intermediate CA certificate as well as an RA certificate:</p>

<pre>pki --scepca --url http://pki.strongswan.org:8080/scep --caout myca.crt --raout myra.crt
Root CA cert &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  serial: 65:31:00:ca:79:da:16:6b:aa:ac:89:e2:a8:f9:49:c3:10:ab:64:54
  SHA256: 96:70:50:51:cd:b9:e7:94:6b:04:f6:15:45:80:fc:90:85:01:71:2a:f6:4f:d1:1b:2d:a1:7e:eb:bf:dd:be:86
  SHA1  : 8e:f3:78:b0:34:a6:c1:6a:7b:c6:f5:91:eb:e5:46:9b:0d:0a:a7:ba (jvN4sDSmwWp7xvWR6+VGmw0Kp7o)
Root CA cert is untrusted, valid until Aug 12 15:51:34 2032, 'myca.crt'
Sub CA cert &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  serial: 74:f9:7e:72:7d:b8:fd:f2:c6:e5:1b:fa:37:f9:cb:87:bf:9c:ea:e2
  SHA256: a3:5b:4b:12:d5:8f:68:7b:05:11:08:27:f5:42:62:b8:b5:01:1b:19:37:9c:28:78:5d:37:08:69:6a:8c:07:bf
  SHA1  : 8c:e6:67:67:c2:23:89:7b:d0:bc:b1:50:d2:1c:bc:8d:8d:69:15:11 (jOZnZ8IjiXvQvLFQ0hy8jY1pFRE)
  using certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 0
Sub CA cert is trusted, valid until Aug 12 15:51:34 2027, 'myca-1.crt'
RA cert &quot;C=CH, O=strongSwan Project, CN=SCEP RA&quot;
  serial: 74:f9:7e:72:7d:b8:fd:f2:c6:e5:1b:fa:37:f9:cb:87:bf:9c:ea:e3
  SHA256: 57:22:f3:13:69:2f:24:82:12:59:8e:05:63:0b:f5:a8:fb:4e:78:87:8d:68:d1:4c:c1:c4:b5:85:db:bb:64:df
  SHA1  : bc:d1:46:76:55:7f:8c:d1:c5:22:31:b9:d7:b1:49:b5:95:a4:f3:ea (vNFGdlV/jNHFIjG517FJtZWk8+o)
  using certificate &quot;C=CH, O=strongSwan Project, CN=SCEP RA&quot;
  using untrusted intermediate certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  using trusted ca certificate &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  reached self-signed root ca with a path length of 1
RA cert is trusted, valid until Aug 10 15:51:34 2023, 'myra.crt'
</pre>
<p>The trustworthiness of the root CA certificate has to be established manually by verifying the SHA256 or SHA1 fingerprint of the DER-encoded certificate that is e.g. listed on the official PKI website or by some other means.</p>
<p>The stored certificate files in DER format can be overwritten by PEM-encoded versions with:</p>

<pre>pki --scepca --url http://pki.strongswan.org:8080/scep --caout myca.crt --raout myra.crt \
             --outform pem --force
</pre>
<p>If the <b>--raout</b> option is omitted and the <b>--caout</b> template doesn't have a file suffix, then with <b>--outform</b> <i>pem</i> the following filenames are derived:</p>

<pre>pki --scepca --url http://pki.strongswan.org:8080/scep --caout scep/myca --outform pem
Root CA cert &quot;C=CH, O=strongSwan Project, CN=strongSwan Root CA&quot;
  ...
Root CA cert is untrusted, valid until Aug 12 15:51:34 2032, written to 'scep/myca.pem'
Sub CA cert &quot;C=CH, O=strongSwan Project, CN=strongSwan Issuing CA&quot;
  ...
Sub CA cert is trusted, valid until Aug 12 15:51:34 2027, 'scep/myca-1.pem'
RA cert &quot;C=CH, O=strongSwan Project, CN=SCEP RA&quot;
  ...
RA cert is trusted, valid until Aug 10 15:51:34 2023, 'scep/myca-ra.pem'
</pre>
<p>A CA certificate bundle in PEM format is written to <i>stdout</i>:</p>

<pre>pki --scepca --url http://pki.strongswan.org:8080/scep --raout myra.crt --outform pem &gt; cacerts.pem
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
