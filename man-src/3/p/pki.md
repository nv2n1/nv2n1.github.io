---
title: "pki(3)"
name: "pki"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pki/"
description: "pki – Implementation of the public key cipher"
---

<p>pki – Implementation of the public key cipher</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pki ?0.22?</p><p>::pki::encrypt ?-binary? ?-hex? ?-pad? ?-nopad? ?-priv? ?-pub? ?--? input key</p><p>::pki::decrypt ?-binary? ?-hex? ?-unpad? ?-nounpad? ?-priv? ?-pub? ?--? input key</p><p>::pki::sign input key ?algo?</p><p>::pki::verify signedmessage plaintext key ?algo?</p><p>::pki::key key ?password? ?encodePem?</p><p>::pki::pkcs::parse_key key ?password?</p><p>::pki::x509::parse_cert cert</p><p>::pki::rsa::generate bitlength ?exponent?</p><p>::pki::x509::verify_cert cert trustedcerts ?intermediatecerts?</p><p>::pki::x509::validate_cert cert ?-sign_message dn_of_signer? ?-encrypt_message dn_of_signer? ?-sign_cert dn_to_be_signed ca_depth? ?-ssl dn?</p><p>::pki::pkcs::create_csr keylist namelist ?encodePem? ?algo?</p><p>::pki::pkcs::parse_csr csr</p><p>::pki::x509::create_cert signreqlist cakeylist serial_number notBefore notAfter isCA extensions ?encodePem? ?algo?</p><pre><code></code></pre> <h2>COMMANDS</h2>
<dl> 
<dt><b>::pki::encrypt</b> ?<i>-binary</i>? ?<i>-hex</i>? ?<i>-pad</i>? ?<i>-nopad</i>? ?<i>-priv</i>? ?<i>-pub</i>? ?<i>--</i>? <i>input</i> <i>key</i></dt> 
<dd>Encrypt a message using PKI (probably RSA). <p>Requires the caller to specify either <b>-priv</b> to encrypt with the private key or <b>-pub</b> to encrypt with the public key. The default option is to pad and return in hex. One of <b>-pub</b> or <b>-priv</b> must be specified.</p> <p>The <b>-hex</b> option causes the data to be returned in encoded as a hexidecimal string, while the <b>-binary</b> option causes the data to be returned as a binary string. If they are specified multiple times, the last one specified is used.</p> <p>The <b>-pad</b> option causes the data to be padded per PKCS#1 prior to being encrypted. The <b>-nopad</b> inhibits this behaviour. If they are specified multiple times, the last one specified is used.</p> <p>The input to encrypt is specified as <i>input</i>.</p> <p>The <i>key</i> parameter, holding the key to use, is a return value from either <b>::pki::pkcs::parse_key</b>, <b>::pki::x509::parse_cert</b>, or <b>::pki::rsa::generate</b>.</p> <p>Mapping to OpenSSL's <b>openssl</b> application:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>&quot;openssl rsautl -encrypt&quot; == &quot;::pki::encrypt -binary -pub&quot;</dd> 
<dt>[2]</dt> 
<dd>&quot;openssl rsautl -sign&quot; == &quot;::pki::encrypt -binary -priv&quot;</dd>
</dl> <dl> 
<dt><b>::pki::decrypt</b> ?<i>-binary</i>? ?<i>-hex</i>? ?<i>-unpad</i>? ?<i>-nounpad</i>? ?<i>-priv</i>? ?<i>-pub</i>? ?<i>--</i>? <i>input</i> <i>key</i></dt> 
<dd>Decrypt a message using PKI (probably RSA). See <b>::pki::encrypt</b> for option handling. <p>Mapping to OpenSSL's <b>openssl</b> application:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>&quot;openssl rsautl -decrypt&quot; == &quot;::pki::decrypt -binary -priv&quot;</dd> 
<dt>[2]</dt> 
<dd>&quot;openssl rsautl -verify&quot; == &quot;::pki::decrypt -binary -pub&quot;</dd>
</dl> <dl> 
<dt><b>::pki::sign</b> <i>input</i> <i>key</i> ?<i>algo</i>?</dt> 
<dd>Digitally sign message <i>input</i> using the private <i>key</i>. <p>If <i>algo</i> is ommited &quot;sha1&quot; is assumed. Possible values for <i>algo</i> include &quot;<b>md5</b>&quot;, &quot;<b>sha1</b>&quot;, &quot;<b>sha256</b>&quot;, and &quot;<b>raw</b>&quot;. Specifying &quot;<b>raw</b>&quot; for <i>algo</i> will inhibit the building of an ASN.1 structure to encode which hashing algorithm was chosen. <i>Attention</i>: In this case the corresponding <b>pkgi::verify</b> must be called <b>with</b> algorithm information. Conversely, specifying a non-&quot;<b>raw</b>&quot; algorithm here means that the corresponding <b>pkgi::verify</b> invokation has to be made <i>without</i> algorithm information.</p> <p>The <i>input</i> should be the plain text, hashing will be performed on it.</p> <p>The <i>key</i> should include the private key.</p> </dd> 
<dt><b>::pki::verify</b> <i>signedmessage</i> <i>plaintext</i> <i>key</i> ?<i>algo</i>?</dt> 
<dd>Verify a digital signature using a public <i>key</i>. Returns true or false. <p><i>Attention</i>: The algorithm information <i>algo</i> has to be specified if and only if the <b>pki::sign</b> which generated the <i>signedmessage</i> was called with algorithm &quot;<b>raw</b>&quot;. This inhibited the building of the ASN.1 structure encoding the chosen hashing algorithm. Conversely, if a proper algorithm was specified during signing then you <i>must not</i> specify an algorithm here.</p> </dd> 
<dt><b>::pki::key</b> <i>key</i> ?<i>password</i>? ?<i>encodePem</i>?</dt> 
<dd>Convert a key structure into a serialized PEM (default) or DER encoded private key suitable for other applications. For RSA keys this means PKCS#1.</dd> 
<dt><b>::pki::pkcs::parse_key</b> <i>key</i> ?<i>password</i>?</dt> 
<dd>Convert a PKCS#1 private <i>key</i> into a usable key, i.e. one which can be used as argument for <b>::pki::encrypt</b>, <b>::pki::decrypt</b>, <b>::pki::sign</b>, and <b>::pki::verify</b>.</dd> 
<dt><b>::pki::x509::parse_cert</b> <i>cert</i></dt> 
<dd>Convert an X.509 certificate to a usable (public) key. The returned dictionary can be used as argument for <b>::pki:encrypt</b>, <b>::pki::decrypt</b>, and <b>::pki::verify</b>. The <i>cert</i> argument can be either PEM or DER encoded. In addition to the public keying information, the dictionary contains the following keys containing certificate content as defined in <i>RFC5280</i> [https://www.rfc-editor.org/rfc/rfc5280#section-4.1]:</dd>
</dl> <ul> <li><b>subject</b> holds the name of the subject from the certificate.</li> <li><b>issuer</b> holds the name of the issuing CA.</li> <li><b>serial_number</b> holds the serial number of the certificate.</li> <li><b>notBefore</b> holds the starting date for certificate validity.</li> <li><b>notAfter</b> holds the ending date for certificate validity.</li> <li><b>version</b> holds the X.509 version format.</li> <li><b>extensions</b> holds a dictionary containing the extensions included in the certificate (see below).</li>
</ul> <dl> 
 
<dd>The dictionary holds additional entries related to keying. These are intended for use of the above-mentioned commands for cryptographic operations. <p>The <b>extensions</b> key in the returned dictionary holds a nested dictionary whose keys correspond to the names (with same exact case) in <i>Certificate Extensions</i> [https://www.rfc-editor.org/rfc/rfc5280#section-4.2] in RFC5280. The format of each value is also based on the ASN.1 structures defined there. See the <i>Examples</i> [#section3] for an illustration.</p> </dd>
</dl>
<dl> 
<dt><b>::pki::rsa::generate</b> <i>bitlength</i> ?<i>exponent</i>?</dt> 
<dd>Generate a new RSA key pair, the parts of which can be used as argument for <b>::pki::encrypt</b>, <b>::pki::decrypt</b>, <b>::pki::sign</b>, and <b>::pki::verify</b>. <p>The <i>bitlength</i> argument is the length of the public key modulus.</p> <p>The <i>exponent</i> argument should generally not be specified unless you really know what you are doing.</p> </dd> 
<dt><b>::pki::x509::verify_cert</b> <i>cert</i> <i>trustedcerts</i> ?<i>intermediatecerts</i>?</dt> 
<dd>Verify that a trust can be found between the certificate specified in the <i>cert</i> argument and one of the certificates specified in the list of certificates in the <i>trustedcerts</i> argument. (Eventually the chain can be through untrusted certificates listed in the <i>intermediatecerts</i> argument, but this is currently unimplemented). The certificates specified in the <i>cert</i> and <i>trustedcerts</i> option should be parsed (from <b>::pki::x509::parse_cert</b>).</dd> 
<dt><b>::pki::x509::validate_cert</b> <i>cert</i> ?<b>-sign_message</b> <i>dn_of_signer</i>? ?<b>-encrypt_message</b> <i>dn_of_signer</i>? ?<b>-sign_cert</b> <i>dn_to_be_signed</i> <i>ca_depth</i>? ?<b>-ssl</b> <i>dn</i>?</dt> 
<dd>Validate that a certificate is valid to be used in some capacity. If multiple options are specified they must all be met for this procedure to return &quot;true&quot;. <p>Currently, only the <b>-sign_cert</b> option is functional. Its arguments are <i>dn_to_be_signed</i> and <i>ca_depth</i>. The <i>dn_to_be_signed</i> is the distinguished from the subject of a certificate to verify that the certificate specified in the <i>cert</i> argument can sign. The <i>ca_depth</i> argument is used to indicate at which depth the verification should be done at. Some certificates are limited to how far down the chain they can be used to verify a given certificate.</p> </dd> 
<dt><b>::pki::pkcs::create_csr</b> <i>keylist</i> <i>namelist</i> ?<i>encodePem</i>? ?<i>algo</i>?</dt> 
<dd>Generate a certificate signing request from a key pair specified in the <i>keylist</i> argument. <p>The <i>namelist</i> argument is a list of &quot;name&quot; followed by &quot;value&quot; pairs to encoding as the requested distinguished name in the CSR.</p> <p>The <i>encodePem</i> option specifies whether or not the result should be PEM encoded or DER encoded. A &quot;true&quot; value results in the result being PEM encoded, while any other value 9results in the the result being DER encoded. DER encoding is the default.</p> <p>The <i>algo</i> argument specifies the hashing algorithm we should use to sign this certificate signing request with. The default is &quot;sha1&quot;. Other possible values include &quot;md5&quot; and &quot;sha256&quot;.</p> </dd> 
<dt><b>::pki::pkcs::parse_csr</b> <i>csr</i></dt> 
<dd>Parse a Certificate Signing Request. The <i>csr</i> argument can be either PEM or DER encoded. The command returns a dictionary that includes the following keys:</dd>
</dl> <ul> <li><b>subject</b> - contains the subject name from the CSR.</li> <li><b>type</b> - contains the public key algorithm name. Currently only <b>rsa</b> is supported.</li> <li><b>extensionRequest</b> - contains a dictionary with the contents of the <i></i><b>extensionRequest</b> [https://datatracker.ietf.org/doc/html/rfc2986#page-5] information in the CSR. This has the same form as described for the <b>extensions</b> dictionary in the documentation for <b>parse_cert</b>.</li>
</ul> <dl> 
 
<dd>There may be other keys in the dictionary related to the public key algorithm in use.</dd>
</dl>
<dl> 
<dt><b>::pki::x509::create_cert</b> <i>signreqlist</i> <i>cakeylist</i> <i>serial_number</i> <i>notBefore</i> <i>notAfter</i> <i>isCA</i> <i>extensions</i> ?<i>encodePem</i>? ?<i>algo</i>?</dt> 
<dd>Sign a signing request (usually from <b>::pki::pkcs::create_csr</b> or <b>::pki::pkcs::parse_csr</b>) with a Certificate Authority (CA) certificate. <p>The <i>signreqlist</i> argument should be the parsed signing request.</p> <p>The <i>cakeylist</i> argument should be the parsed CA certificate.</p> <p>The <i>serial_number</i> argument should be a serial number unique to this certificate from this certificate authority.</p> <p>The <i>notBefore</i> and <i>notAfter</i> arguments should contain the time before and after which (respectively) the certificate should be considered invalid. The time should be encoded as something <b>clock format</b> will accept (i.e., the results of <b>clock seconds</b> and <b>clock add</b>).</p> <p>The <i>isCA</i> argument is a boolean argument describing whether or not the signed certificate should be a a CA certificate. If specified as true the &quot;id-ce-basicConstraints&quot; extension is added with the arguments of &quot;critical&quot; being true, &quot;allowCA&quot; being true, and caDepth being -1 (infinite).</p> <p>The <i>extensions</i> argument is a list of extensions and their parameters that should be encoded into the created certificate. Currently only one extension is understood (&quot;id-ce-basicConstraints&quot;). It accepts three arguments <i>critical</i> <i>allowCA</i> <i>caDepth</i>. The <i>critical</i> argument to this extension (and any extension) whether or not the validator should reject the certificate as invalid if it does not understand the extension (if set to &quot;true&quot;) or should ignore the extension (if set to &quot;false&quot;). The <i>allowCA</i> argument is used to specify as a boolean value whether or not we can be used a certificate authority (CA). The <i>caDepth</i> argument indicates how many children CAs can be children of this CA in a depth-wise fashion. A value of &quot;0&quot; for the <i>caDepth</i> argument means that this CA cannot sign a CA certificate and have the result be valid. A value of &quot;-1&quot; indicates infinite depth.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The example below retrieves a certificate from <i>www.example.com</i> using the TLS extension and dumps its content.</p> <pre>    % set so [tls::socket www.example.com 443]
    sock00000229EB84E710
    % tls::handshake $so
    1
    % set status [tls::status $so]
    ...output not shown...
    % set cert_pem [dict get $status certificate]
    ...output not shown...
    % set cert [::pki::x509::parse_cert $cert_pem]
    ...output not shown...
    % dict get $cert subject
    C=US, ST=California, L=Los Angeles, O=Internet Corporation for Assigned Names and Numbers, CN=www.example.org
    % dict get $cert issuer
    C=US, O=DigiCert Inc, CN=DigiCert TLS RSA SHA256 2020 CA1
    % clock format [dict get $cert notAfter]
    Sun Dec 26 05:29:59 +0530 2021
    % set extensions [dict get $cert extensions]
    ...output not shown...
    % dict keys $extensions
    authorityKeyIdentifier subjectKeyIdentifier subjectAltName keyUsage extKeyUsage cRLDistributionPoints certificatePolicies authorityInfoAccess id-ce-basicConstraints basicConstraints 1.3.6.1.4.1.11129.2.4.2
    dict get $extensions basicConstraints
    1 {0 -1}
    % dict get $extensions keyUsage
    1 {5 digitalSignature keyEncipherment}
    % dict get $extensions extKeyUsage
    0 {serverAuth clientAuth}
    % dict get $extensions subjectAltName
    0 {dNSName www.example.org dNSName example.com dNSName example.edu dNSName example.net dNSName example.org dNSName www.example.com dNSName www.example.edu dNSName www.example.net}
    % dict get $extensions basicConstraints
    1 {0 -1}
    % dict get $extensions keyUsage
    1 {5 digitalSignature keyEncipherment}
    % dict get $extensions extKeyUsage
    0 {serverAuth clientAuth}
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>Internet X.509 Public Key Infrastructure Certificate and Certificate Revocation List (CRL) Profile</i> [https://www.rfc-editor.org/rfc/rfc5280]</dd> 
<dt>[2]</dt> 
<dd><i>New ASN.1 Modules for the Public Key Infrastructure Using X.509 (PKIX)</i> [https://www.rfc-editor.org/rfc/rfc5912]</dd> 
<dt>[3]</dt> 
<dd><i>PKCS #10: Certification Request Syntax Specification</i> [https://www.rfc-editor.org/rfc/rfc2986]</dd>
</dl> <h2>AUTHORS</h2>
<p>Roy Keene, Ashok P. Nadkarni</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>rsa</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>aes(3tcl), blowfish(3tcl), des(3tcl), md5(3tcl), sha1(3tcl)</p> <h2>KEYWORDS</h2>
<p>cipher, data integrity, encryption, public key cipher, rsa, security</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2010, 2011, 2012, 2013, 2021 - 2024 Roy Keene, Andreas Kupries, Ashok P. Nadkarni
</pre>
