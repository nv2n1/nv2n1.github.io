---

title: "pki(1)"
name: "pki"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki/"
description: "pki – Simple public key infrastructure (PKI) management tool"
---

<p>pki – Simple public key infrastructure (PKI) management tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki</code></td> <td><i>command</i> [<i>option </i>...]</td> </tr>
</table><table> <tr> <td><code>pki</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>pki</b> is a suite of commands that allow you to manage a simple public key infrastructure (PKI).</p>
<p>Generate RSA and ECDSA key pairs, create PKCS#10 certificate requests containing subjectAltNames, create X.509 self-signed end-entity and root CA certificates, issue end-entity and intermediate CA certificates signed by the private key of a CA and containing subjectAltNames, CRL distribution points and URIs of OCSP servers. You can also extract raw public keys from private keys, certificate requests and certificates and compute two kinds of SHA-1-based key IDs.</p>
<p>The <b>pki</b> command also supports certificate enrollment via the <b>Simple Certificate Enrollment Protocol</b> (SCEP) as defined by RFC 8894, replacing the obsoleted <b>ipsec scepclient</b> tool. Additionally the <b>Enrollment over Secure Transport</b> (EST) protocol (RFC 7030) is supported, too.</p>
<p>The latest feature is an <b>Online Certificate Status Protocol</b> (OCSP) responder as defined by RFC 6960, interoperating with an <b>OpenXPKI</b> server by directly accessing its internal certificate database.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints usage information and a short summary of the available commands.</dd> 
<dt><b>-g, --gen</b></dt> 
<dd>Generate a new private key.</dd> 
<dt><b>-s, --self</b></dt> 
<dd>Create a self-signed certificate.</dd> 
<dt><b>-i, --issue</b></dt> 
<dd>Issue a certificate using a CA certificate and key.</dd> 
<dt><b>-c, --signcrl</b></dt> 
<dd>Issue a CRL using a CA certificate and key.</dd> 
<dt><b>-z, --acert</b></dt> 
<dd>Issue an attribute certificate.</dd> 
<dt><b>-r, --req</b></dt> 
<dd>Create a PKCS#10 certificate request.</dd> 
<dt><b>-7, --pkcs7</b></dt> 
<dd>Provides PKCS#7 wrap/unwrap functions.</dd> 
<dt><b>-k, --keyid</b></dt> 
<dd>Calculate key identifiers of a key or certificate.</dd> 
<dt><b>-a, --print</b></dt> 
<dd>Print a credential (key, certificate etc.) in human readable form.</dd> 
<dt><b>-d, --dn</b></dt> 
<dd>Extract the subject DN of an X.509 certificate.</dd> 
<dt><b>-p, --pub</b></dt> 
<dd>Extract a public key from a private key or certificate.</dd> 
<dt><b>-V, --verify</b></dt> 
<dd>Verify a certificate using a CA certificate.</dd> 
<dt><b>-S, --scep</b></dt> 
<dd>Enroll an X.509 certificate with a SCEP server.</dd> 
<dt><b>-C, --scepca</b></dt> 
<dd>Get CA [and RA] certificate[s] from a SCEP server.</dd> 
<dt><b>-E, --est</b></dt> 
<dd>Enroll an X.509 certificate with an EST server.</dd> 
<dt><b>-e, --estca</b></dt> 
<dd>Get CA certificate[s] from an EST server.</dd> 
<dt><b>-o, --ocsp</b></dt> 
<dd>OCSP request parser and OCSP responder.</dd>
</dl> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-v, --debug</b></dt> 
<dd>set debug level, default: 1</dd> 
<dt><b>-+, --options</b></dt> 
<dd>read command line options from file</dd>
</dl> <h2>EXAMPLES</h2> <h3>Generating a CA Certificate</h3>
<p>The first step is to generate a private key using the <b>--gen</b> command. By default this generates a 2048-bit RSA key.</p>

<pre>  pki --gen &gt; ca_key.der
</pre>
<p>This key is used to create the self-signed CA certificate, using the <b>--self</b> command. The distinguished name should be adjusted to your needs.</p>

<pre>  pki --self --ca --in ca_key.der \
      --dn &quot;C=CH, O=strongSwan, CN=strongSwan CA&quot; &gt; ca_cert.der
</pre> <h3>Generating End-Entity Certificates</h3>
<p>With the root CA certificate and key at hand end-entity certificates for clients and servers can be issued. Similarly intermediate CA certificates can be issued, which in turn can issue other certificates. To generate a certificate for a server, we start by generating a private key.</p>

<pre>  pki --gen &gt; server_key.der
</pre>
<p>The public key will be included in the certificate so lets extract that from the private key.</p>

<pre>  pki --pub --in server_key.der &gt; server_pub.der
</pre>
<p>The following command will use the CA certificate and private key to issue the certificate for this server. Adjust the distinguished name, subjectAltName(s) and flags as needed (check <b>pki --issue</b>(8) for more options).</p>

<pre>  pki --issue --in server_pub.der --cacert ca_cert.der \
      --cakey ca_key.der --dn &quot;C=CH, O=strongSwan, CN=VPN Server&quot; \
      --san vpn.strongswan.org --flag serverAuth &gt; server_cert.der
</pre>
<p>Instead of storing the public key in a separate file, the output of <b>--pub</b> may also be piped directly into the above command.</p> <h3>Generating Certificate Revocation Lists (CRL)</h3>
<p>If end-entity certificates have to be revoked, CRLs may be generated using the <b>--signcrl</b> command.</p>

<pre>  pki --signcrl --cacert ca_cert.der --cakey ca_key.der \
      --reason superseded --cert server_cert.der &gt; crl.der
</pre>
<p>The certificate given with --cacert must be either a CA certificate or a certificate with the <i>crlSign</i> extended key usage (--flag crlSign). URIs to CRLs may be included in issued certificates with the --crl option.</p> <h2>SEE ALSO</h2>
<p><b>pki --gen</b>(1), <b>pki --self</b>(1), <b>pki --issue</b>(1), <b>pki --signcrl</b>(1), <b>pki --acert</b>(1), <b>pki --req</b>(1), <b>pki --pkcs7</b>(1), <b>pki --keyid</b>(1), <b>pki --print</b>(1), <b>pki --dn</b>(1), <b>pki --pub</b>(1), <b>pki --verify</b>(1), <b>pki --scep</b>(1) <b>pki --scepca</b>(1) <b>pki --est</b>(1) <b>pki --estca</b>(1) <b>pki --ocsp</b>(1)</p>
