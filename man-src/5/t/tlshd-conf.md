---
title: "tlshd.conf(5)"
name: "tlshd-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tlshd-conf/"
description: "tlshd.conf – tlshd configuration file"
---

<p>tlshd.conf – tlshd configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/tlshd/config
/etc/tlshd.conf (deprecated)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tlshd</b> program implements a user agent that services TLS handshake requests on behalf of kernel TLS consumers. Its configuration file contains information that the program reads when it starts up. The file is designed to be human readable and contains a list of keywords with values that provide various types of information. The configuration file is considered a trusted source of information.</p>
<p>The <b>tlshd</b> program reads this file once when it is launched. Thus changes made in this file take effect only when the <b>tlshd</b> program is restarted. If this file does not exist, the <b>tlshd</b> program exits immediately.</p> <h2>OPTIONS</h2>
<p>The configuration file is split into sections.</p>
<p>The <i>[debug]</i> section specifies debugging settings for the <b>tlshd</b> program. In this section, there are three available options:</p>
<dl> 
<dt><b>loglevel</b></dt> 
<dd>This option specifies an integer which indicates the debug message level. Zero, the quietest setting, is the default.</dd> 
<dt><b>tls</b></dt> 
<dd>This option specifies an integer which indicates the debug message level for TLS library calls. Zero, the quietest setting, is the default.</dd> 
<dt><b>nl</b></dt> 
<dd>This option specifies an integer which indicates the debug message level for netlink library calls. Zero, the quietest setting, is the default.</dd>
</dl>
<p>The <i>[authenticate]</i> section specifies default authentication material when establishing TLS sessions. In this section, there is one available option:</p>
<dl> 
<dt><b>keyrings</b></dt> 
<dd>This option specifies a semicolon-separated list of auxiliary keyrings that contain handshake authentication tokens. <b>tlshd</b> links these keyrings into its session keyring. The configuration file may specify either a keyring's name or serial number. <b>tlshd</b> always includes the <i>.nvme</i>, <i>.nfs</i>, and <i>.nfsd</i> keyrings on its session keyring.</dd>
</dl>
<p>And, in this section, there are two subsections: <i>[client]</i> and <i>[server]</i>. The <b>tlshd</b> program consults the settings in the <i>[client]</i> subsection when handling the client end of a handshake, and it consults the settings in the <i>[server]</i> subsection when handling the server end of a handshake.</p>
<p>In each of these two subsections, there are four available options:</p>
<dl> 
<dt><b>x509.truststore</b></dt> 
<dd>This option specifies the pathname of a file containing a PEM-encoded trust store that is to be used to verify a certificate during a handshake. If this option is not specified, <b>tlshd</b> uses the system's trust store.</dd> 
<dt><b>x509.crl</b></dt> 
<dd>This option specifies the pathname of a file containing PEM-encoded certificate revocation lists (CRL) that are to be used to verify the revocation status of certificates during each handshake. If this option is not specified, CRL checking is skipped.</dd> 
<dt><b>x509.certificate</b></dt> 
<dd>This option specifies the pathname of a file containing a PEM-encoded x.509 certificate that is to be presented during a handshake request when no other certificate is available.</dd> 
<dt><b>x509.private_key</b></dt> 
<dd>This option specifies the pathname of a file containing a PEM-encoded private key associated with the above certificate.</dd> 
<dt><b>x509.pq.certificate</b></dt> 
<dd>This option specifies the pathname of a file containing a PEM-encoded x.509 certificate that is to be presented during a handshake request if the peer supports post-quantum cryptography. This certificate must be using a post-quantum public-key algorithm (ML-DSA-44, ML-DSA-65, or ML-DSA-87). If the peer does not support post-quantum cryptography, the certificate configured in the <i>x509.certificate</i> option will be presented instead.</dd> 
<dt><b>x509.pq.private_key</b></dt> 
<dd>This option specifies the pathname of a file containing a PEM-encoded private key associated with the above certificate.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tlshd</b>(8)</p> <h2>AUTHOR</h2>
<p>Chuck Lever</p>
