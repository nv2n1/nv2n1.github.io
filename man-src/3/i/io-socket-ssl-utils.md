---
title: "IO::Socket::SSL::Utils(3)"
name: "io-socket-ssl-utils"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-socket-ssl-utils/"
description: "IO::Socket::SSL::Utils – - loading, storing, creating certificates and keys"
---

<p>IO::Socket::SSL::Utils -- loading, storing, creating certificates and keys</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Socket::SSL::Utils;
    $cert = PEM_file2cert('cert.pem');     # load certificate from file
    my $hash = CERT_asHash($cert);         # get details from certificate
    PEM_cert2file($cert,'cert.pem');       # write certificate to file
    CERT_free($cert);                      # free memory within OpenSSL
    @certs = PEM_file2certs('chain.pem');  # load multiple certificates from file
    PEM_certs2file('chain.pem', @certs);   # write multiple certificates to file
    CERT_free(@certs);                     # free memory for all within OpenSSL
    my $cert = PEM_string2cert($pem);      # load certificate from PEM string
    $pem = PEM_cert2string($cert);         # convert certificate to PEM string
    $key = KEY_create_rsa(2048);           # create new 2048-bit RSA key
    PEM_key2file($key,"key.pem");          # and write it to file
    KEY_free($key);                        # free memory within OpenSSL</code></pre><h2>DESCRIPTION</h2>
<p>This module provides various utility functions to work with certificates and private keys, shielding some of the complexity of the underlying Net::SSLeay and OpenSSL.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>•</dt> 
<dd>Functions converting between string or file and certificates and keys. They croak if the operation cannot be completed.</dd>
</dl> <dl> 
<dt>PEM_file2cert(file) -&gt; cert</dt> 
 
<dt>PEM_cert2file(cert,file)</dt> 
 
<dt>PEM_file2certs(file) -&gt; @certs</dt> 
 
<dt>PEM_certs2file(file,@certs)</dt> 
 
<dt>PEM_string2cert(string) -&gt; cert</dt> 
 
<dt>PEM_cert2string(cert) -&gt; string</dt> 
 
<dt>PEM_file2key(file) -&gt; key</dt> 
 
<dt>PEM_key2file(key,file)</dt> 
 
<dt>PEM_string2key(string) -&gt; key</dt> 
 
<dt>PEM_key2string(key) -&gt; string</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>Functions for cleaning up. Each loaded or created cert and key must be freed to not leak memory.</dd>
</dl> <dl> 
<dt>CERT_free(@certs)</dt> 
 
<dt>KEY_free(@keys)</dt> 

</dl> 
<ul> <li>KEY_create_rsa(bits) -&gt; key <p>Creates an RSA key pair, bits defaults to 2048.</p> </li> <li>KEY_create_ec(curve) -&gt; key <p>Creates an EC key, curve defaults to &quot;prime256v1&quot;.</p> </li> <li>CERT_asHash(cert,[digest_algo]) -&gt; hash <p>Extracts the information from the certificate into a hash and uses the given digest_algo (default: SHA-256) to determine digest of pubkey and cert. The resulting hash contains:</p> </li>
</ul> <dl> 
<dt>subject</dt> 
<dd>Hash with the parts of the subject, e.g. commonName, countryName, organizationName, stateOrProvinceName, localityName. If there are multiple values for any of these parts the hash value will be an array ref with the values in order instead of just a scalar.</dd> 
<dt>subjectAltNames</dt> 
<dd>Array with list of alternative names. Each entry in the list is of &quot;[type,value]&quot;, where &quot;type&quot; can be OTHERNAME, EMAIL, DNS, X400, DIRNAME, EDIPARTY, URI, IP or RID.</dd> 
<dt>issuer</dt> 
<dd>Hash with the parts of the issuer, e.g. commonName, countryName, organizationName, stateOrProvinceName, localityName. If there are multiple values for any of these parts the hash value will be an array ref with the values in order instead of just a scalar.</dd> 
<dt>not_before, not_after</dt> 
<dd>The time frame, where the certificate is valid, as time_t, e.g. can be converted with localtime or similar functions.</dd> 
<dt>serial</dt> 
<dd>The serial number</dd> 
<dt>crl_uri</dt> 
<dd>List of URIs for CRL distribution.</dd> 
<dt>ocsp_uri</dt> 
<dd>List of URIs for revocation checking using OCSP.</dd> 
<dt>keyusage</dt> 
<dd>List of keyUsage information in the certificate.</dd> 
<dt>extkeyusage</dt> 
<dd>List of extended key usage information from the certificate. Each entry in this list consists of a hash with oid, nid, ln and sn.</dd> 
<dt>pubkey_digest_xxx</dt> 
<dd>Binary digest of the pubkey using the given digest algorithm, e.g. pubkey_digest_sha256 if (the default) SHA-256 was used.</dd> 
<dt>x509_digest_xxx</dt> 
<dd>Binary digest of the X.509 certificate using the given digest algorithm, e.g. x509_digest_sha256 if (the default) SHA-256 was used.</dd> 
<dt>fingerprint_xxx</dt> 
<dd>Fingerprint of the certificate using the given digest algorithm, e.g. fingerprint_sha256 if (the default) SHA-256 was used. Contrary to digest_* this is an ASCII string with a list if hexadecimal numbers, e.g. &quot;73:59:75:5C:6D...&quot;.</dd> 
<dt>signature_alg</dt> 
<dd>Algorithm used to sign certificate, e.g. &quot;sha256WithRSAEncryption&quot;.</dd> 
<dt>ext</dt> 
<dd>List of extensions. Each entry in the list is a hash with oid, nid, sn, critical flag (boolean) and data (string representation given by X509V3_EXT_print).</dd> 
<dt>version</dt> 
<dd>Certificate version, usually 2 (x509v3)</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>CERT_create(hash) -&gt; (cert,key) <p>Creates a certificate based on the given hash. If the issuer is not specified the certificate will be self-signed. The following keys can be given:</p> </dd>
</dl> <dl> 
<dt>subject</dt> 
<dd>Hash with the parts of the subject, e.g. commonName, countryName, ... as described in &quot;CERT_asHash&quot;. Default points to IO::Socket::SSL.</dd> 
<dt>not_before</dt> 
<dd>A time_t value when the certificate starts to be valid. Defaults to current time.</dd> 
<dt>not_after</dt> 
<dd>A time_t value when the certificate ends to be valid. Defaults to current time plus one 365 days.</dd> 
<dt>serial</dt> 
<dd>The serial number. If not given a cryptographically random 32-bit value is generated using &quot;Net::SSLeay::RAND_bytes&quot;.</dd> 
<dt>version</dt> 
<dd>The version of the certificate, default 2 (x509v3).</dd> 
<dt>CA true|false</dt> 
<dd>If true declare certificate as CA, defaults to false.</dd> 
<dt>purpose string|array|hash</dt> 
<dd>Set the purpose of the certificate. The different purposes can be given as a string separated by non-word character, as array or hash. With string or array each purpose can be prefixed with '+' (enable) or '-' (disable) and same can be done with the value when given as a hash. By default enabling the purpose is assumed. <p>If the CA option is given and true the defaults &quot;ca,sslca,emailca,objca&quot; are assumed, but can be overridden with explicit purpose. If the CA option is given and false the defaults &quot;server,client&quot; are assumed. If no CA option and no purpose is given it defaults to &quot;server,client&quot;.</p> <p>Purpose affects basicConstraints, keyUsage, extKeyUsage and netscapeCertType. The following purposes are defined (case is not important):</p>  <pre>    client
    server
    email
    objsign
    CA
    sslCA
    emailCA
    objCA
    emailProtection
    codeSigning
    timeStamping
    digitalSignature
    nonRepudiation
    keyEncipherment
    dataEncipherment
    keyAgreement
    keyCertSign
    cRLSign
    encipherOnly
    decipherOnly
    </pre> <p>Examples:</p>  <pre>     # root-CA for SSL certificates
     purpose =&gt; 'sslCA'   # or CA =&gt; 1
     # server certificate and CA (typically self-signed)
     purpose =&gt; 'sslCA,server'
     # client certificate
     purpose =&gt; 'client',
    </pre> </dd> 
<dt>ext [{ sn =&gt; .., data =&gt; ... }, ... ]</dt> 
<dd>List of extensions. The type of the extension can be specified as name with &quot;sn&quot; or as NID with &quot;nid&quot; and the data with &quot;data&quot;. These data must be in the same syntax as expected within openssl.cnf, e.g. something like &quot;OCSP;URI=http://...&quot;. Additionally the critical flag can be set with &quot;critical =&quot; 1&gt;.</dd> 
<dt>key key</dt> 
<dd>use given key as key for certificate, otherwise a new one will be generated and returned</dd> 
<dt>issuer_cert cert</dt> 
<dd>set issuer for new certificate</dd> 
<dt>issuer_key key</dt> 
<dd>sign new certificate with given key</dd> 
<dt>issuer [ cert, key ]</dt> 
<dd>Instead of giving issuer_key and issuer_cert as separate arguments they can be given both together.</dd> 
<dt>digest algorithm</dt> 
<dd>specify the algorithm used to sign the certificate, default SHA-256.</dd> 
<dt>ignore_invalid_args</dt> 
<dd>ignore any unknown arguments which might be in the argument list (which might be in the arguments for example as result from CERT_asHash)</dd>
</dl>  <h2>AUTHOR</h2>
<p>Steffen Ullrich</p>
