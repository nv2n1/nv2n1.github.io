---
title: "Crypt::X509(3)"
name: "crypt-x509"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-x509/"
description: "Crypt::X509 – Parse a X.509 certificate"
---

<p>Crypt::X509 – Parse a X.509 certificate</p> <h2>SYNOPSIS</h2>
<pre><code> use Crypt::X509;
 $decoded = Crypt::X509-&gt;new( cert =&gt; $cert );
 $subject_email = $decoded-&gt;subject_email;
 print "do not use after: ".gmtime($decoded-&gt;not_after)." GMT\n";</code></pre><h2>REQUIRES</h2>
<p>Convert::ASN1</p> <h2>DESCRIPTION</h2>
<p><b>Crypt::X509</b> parses X.509 certificates. Methods are provided for accessing most certificate elements.</p>
<p>It is based on the generic ASN.1 module by Graham Barr, on the <i>x509decode</i> example by Norbert Klasen and contributions on the perl-ldap-dev-Mailinglist by Chriss Ridd.</p> <h2>CONSTRUCTOR</h2> <h3>new ( OPTIONS )</h3>
<p>Creates and returns a parsed X.509 certificate hash, containing the parsed contents. The data is organised as specified in RFC 2459. By default only the first ASN.1 Layer is decoded. Nested decoding is done automagically through the data access methods.</p>
<dl> 
<dt>cert =&gt; $certificate</dt> 
<dd>A variable containing the DER formatted certificate to be parsed (eg. as stored in &quot;usercertificate;binary&quot; attribute in an LDAP-directory).</dd>
</dl>

<pre>  use Crypt::X509;
  use Data::Dumper;
  $decoded= Crypt::X509-&gt;new(cert =&gt; $cert);
  print Dumper($decoded);
</pre> <h2>METHODS</h2> <h3>error</h3>
<p>Returns the last error from parsing, &quot;undef&quot; when no error occured. This error is updated on deeper parsing with the data access methods.</p>

<pre>  $decoded= Crypt::X509-&gt;new(cert =&gt; $cert);
  if ($decoded-&gt;error) {
    warn &quot;Error on parsing Certificate:&quot;.$decoded-&gt;error;
  }
</pre> <h2>DATA ACCESS METHODS</h2>
<p>You can access all parsed data directly from the returned hash. For convenience the following methods have been implemented to give quick access to the most-used certificate attributes.</p> <h3>version</h3>
<p>Returns the certificate's version as an integer. NOTE that version is defined as an Integer where 0 = v1, 1 = v2, and 2 = v3.</p> <h3>version_string</h3>
<p>Returns the certificate's version as a string value.</p> <h3>serial</h3>
<p>returns the serial number (integer or Math::BigInt Object, that gets automagic evaluated in scalar context) from the certificate</p>

<pre>  $decoded= Crypt::X509-&gt;new(cert =&gt; $cert);
  print &quot;Certificate has serial number:&quot;.$decoded-&gt;serial.&quot;\n&quot;;
</pre> <h3>not_before</h3>
<p>returns the GMT-timestamp of the certificate's beginning date of validity. If the Certificate holds this Entry in utcTime, it is guaranteed by the RFC to been correct.</p>
<p>As utcTime is limited to 32-bit values (like unix-timestamps) newer certificates hold the timesamps as &quot;generalTime&quot;-entries. <b>The contents of &quot;generalTime&quot;-entries</b> <b>are not well defined in the RFC and</b> <b>are returned by this module unmodified</b>, if no utcTime-entry is found.</p>

<pre>  $decoded= Crypt::X509-&gt;new(cert =&gt; $cert);
  if ($decoded-&gt;notBefore &lt; time()) {
    warn &quot;Certificate: not yet valid!&quot;;
  }
</pre> <h3>not_after</h3>
<p>returns the GMT-timestamp of the certificate's ending date of validity. If the Certificate holds this Entry in utcTime, it is guaranteed by the RFC to been correct.</p>
<p>As utcTime is limited to 32-bit values (like unix-timestamps) newer certificates hold the timesamps as &quot;generalTime&quot;-entries. <b>The contents of &quot;generalTime&quot;-entries</b> <b>are not well defined in the RFC and</b> <b>are returned by this module unmodified</b>, if no utcTime-entry is found.</p>

<pre>  $decoded= Crypt::X509-&gt;new(cert =&gt; $cert);
  print &quot;Certificate expires on &quot;.gmtime($decoded-&gt;not_after).&quot; GMT\n&quot;;
</pre> <h3>signature</h3>
<p>Return's the certificate's signature in binary DER format.</p> <h3>pubkey</h3>
<p>Returns the certificate's public key in binary DER format.</p> <h3>pubkey_size</h3>
<p>Returns the certificate's public key size.</p> <h3>pubkey_algorithm</h3>
<p>Returns the algorithm as OID string which the public key was created with.</p> <h3>PubKeyAlg</h3>
<p>returns the subject public key encryption algorithm (e.g. 'RSA') as string.</p>

<pre>  $decoded= Crypt::X509-&gt;new(cert =&gt; $cert);
  print &quot;Certificate public key is encrypted with:&quot;.$decoded-&gt;PubKeyAlg.&quot;\n&quot;;
  Example Output: Certificate public key is encrypted with: RSA
</pre> <h3>pubkey_components</h3>
<p>If this certificate contains an RSA key, this function returns a hashref { modulus =&gt; $m, exponent =&gt; $e) from that key; each value in the hash will be an integer scalar or a Math::BigInt object.</p>
<p>For other pubkey types, it returns undef (implementations welcome!).</p> <h3>sig_algorithm</h3>
<p>Returns the certificate's signature algorithm as OID string</p>

<pre>  $decoded= Crypt::X509-&gt;new(cert =&gt; $cert);
  print &quot;Certificate signature is encrypted with:&quot;.$decoded-&gt;sig_algorithm.&quot;\n&quot;;&gt;
  Example Output: Certificate signature is encrypted with: 1.2.840.113549.1.1.5
</pre> <h3>SigEncAlg</h3>
<p>returns the signature encryption algorithm (e.g. 'RSA') as string.</p>

<pre>  $decoded= Crypt::X509-&gt;new(cert =&gt; $cert);
  print &quot;Certificate signature is encrypted with:&quot;.$decoded-&gt;SigEncAlg.&quot;\n&quot;;
  Example Output: Certificate signature is encrypted with: RSA
</pre> <h3>SigHashAlg</h3>
<p>returns the signature hashing algorithm (e.g. 'SHA1') as string.</p>

<pre>  $decoded= Crypt::X509-&gt;new(cert =&gt; $cert);
  print &quot;Certificate signature is hashed with:&quot;.$decoded-&gt;SigHashAlg.&quot;\n&quot;;
  Example Output: Certificate signature is encrypted with: SHA1
</pre> <h3>Subject</h3>
<p>returns a pointer to an array of strings containing subject nameparts of the certificate. Attributenames for the most common Attributes are translated from the OID-Numbers, unknown numbers are output verbatim.</p>

<pre>  $decoded= Convert::ASN1::X509-&gt;new($cert);
  print &quot;DN for this Certificate is:&quot;.join(',',@{$decoded-&gt;Subject}).&quot;\n&quot;;
</pre> <h3>SubjectRaw</h3>
<p>Returns the RDNs as list of hashes, values are stringified but OIDs are not translated.</p>
<p>If a component contains a SET, the component will become an array of hashes on the second level.</p> <h3>SubjectSequence</h3>
<p>Returns the subject as returned from the ASN1 parser.</p> <h3>subject_country</h3>
<p>Returns the string value for subject's country (= the value with the <br/> OID 2.5.4.6 or in DN Syntax everything after &quot;C=&quot;). Only the first entry is returned. &quot;undef&quot; if subject contains no country attribute.</p> <h3>subject_locality</h3>
<p>Returns the string value for subject's locality (= the value with the OID 2.5.4.7 or in DN Syntax everything after &quot;l=&quot;). Only the first entry is returned. &quot;undef&quot; if subject contains no locality attribute.</p> <h3>subject_state</h3>
<p>Returns the string value for subject's state or province (= the value with the OID 2.5.4.8 or in DN Syntax everything after &quot;S=&quot;). Only the first entry is returned. &quot;undef&quot; if subject contains no state attribute.</p> <h3>subject_org</h3>
<p>Returns the string value for subject's organization (= the value with the OID 2.5.4.10 or in DN Syntax everything after &quot;O=&quot;). Only the first entry is returned. &quot;undef&quot; if subject contains no organization attribute.</p> <h3>subject_ou</h3>
<p>Returns the string value for subject's organizational unit (= the value with the OID 2.5.4.11 or in DN Syntax everything after &quot;OU=&quot;). Only the first entry is returned. &quot;undef&quot; if subject contains no organization attribute.</p> <h3>subject_cn</h3>
<p>Returns the string value for subject's common name (= the value with the OID 2.5.4.3 or in DN Syntax everything after &quot;CN=&quot;). Only the first entry is returned. &quot;undef&quot; if subject contains no common name attribute.</p> <h3>subject_email</h3>
<p>Returns the string value for subject's email address (= the value with the OID 1.2.840.113549.1.9.1 or in DN Syntax everything after &quot;emailAddress=&quot;). Only the first entry is returned. &quot;undef&quot; if subject contains no email attribute.</p> <h3>Issuer</h3>
<p>returns a pointer to an array of strings building the DN of the certificate issuer (= the DN of the CA). Attributenames for the most common Attributes are translated from the OID-Numbers, unknown numbers are output verbatim.</p>

<pre>  $decoded= Crypt::X509-&gt;new($cert);
  print &quot;Certificate was issued by:&quot;.join(',',@{$decoded-&gt;Issuer}).&quot;\n&quot;;
</pre> <h3>issuer_cn</h3>
<p>Returns the string value for issuer's common name (= the value with the OID 2.5.4.3 or in DN Syntax everything after &quot;CN=&quot;). Only the first entry is returned. &quot;undef&quot; if issuer contains no common name attribute.</p> <h3>issuer_country</h3>
<p>Returns the string value for issuer's country (= the value with the <br/> OID 2.5.4.6 or in DN Syntax everything after &quot;C=&quot;). Only the first entry is returned. &quot;undef&quot; if issuer contains no country attribute.</p> <h3>issuer_state</h3>
<p>Returns the string value for issuer's state or province (= the value with the OID 2.5.4.8 or in DN Syntax everything after &quot;S=&quot;). Only the first entry is returned. &quot;undef&quot; if issuer contains no state attribute.</p> <h3>issuer_locality</h3>
<p>Returns the string value for issuer's locality (= the value with the OID 2.5.4.7 or in DN Syntax everything after &quot;L=&quot;). Only the first entry is returned. &quot;undef&quot; if issuer contains no locality attribute.</p> <h3>issuer_org</h3>
<p>Returns the string value for issuer's organization (= the value with the OID 2.5.4.10 or in DN Syntax everything after &quot;O=&quot;). Only the first entry is returned. &quot;undef&quot; if issuer contains no organization attribute.</p> <h3>issuer_email</h3>
<p>Returns the string value for issuer's email address (= the value with the OID 1.2.840.113549.1.9.1 or in DN Syntax everything after &quot;E=&quot;). Only the first entry is returned. &quot;undef&quot; if issuer contains no email attribute.</p> <h3>KeyUsage</h3>
<p>returns a pointer to an array of strings describing the valid Usages for this certificate. &quot;undef&quot; is returned, when the extension is not set in the certificate.</p>
<p>If the extension is marked critical, this is also reported.</p>

<pre>  $decoded= Crypt::X509-&gt;new(cert =&gt; $cert);
  print &quot;Allowed usages for this Certificate are:\n&quot;.join(&quot;\n&quot;,@{$decoded-&gt;KeyUsage}).&quot;\n&quot;;
  Example Output:
  Allowed usages for this Certificate are:
  critical
  digitalSignature
  keyEncipherment
  dataEncipherment
</pre> <h3>ExtKeyUsage</h3>
<p>returns a pointer to an array of ExtKeyUsage strings (or OIDs for unknown OIDs) or &quot;undef&quot; if the extension is not filled. OIDs of the following ExtKeyUsages are known: serverAuth, clientAuth, codeSigning, emailProtection, timeStamping, OCSPSigning</p>
<p>If the extension is marked critical, this is also reported.</p>

<pre>  $decoded= Crypt::X509-&gt;new($cert);
  print &quot;ExtKeyUsage extension of this Certificates is: &quot;, join(&quot;, &quot;, @{$decoded-&gt;ExtKeyUsage}), &quot;\n&quot;;
  Example Output: ExtKeyUsage extension of this Certificates is: critical, serverAuth
</pre> <h3>SubjectAltName</h3>
<p>returns a pointer to an array of strings containing alternative Subjectnames or &quot;undef&quot; if the extension is not filled. Usually this Extension holds the e-Mail address for person-certificates or DNS-Names for server certificates.</p>
<p>It also pre-pends the field type (ie rfc822Name) to the returned value.</p>

<pre>  $decoded= Crypt::X509-&gt;new($cert);
  print &quot;E-Mail or Hostnames in this Certificates is/are:&quot;, join(&quot;, &quot;, @{$decoded-&gt;SubjectAltName}), &quot;\n&quot;;
  Example Output: E-Mail or Hostnames in this Certificates is/are: rfc822Name=user@server.com
</pre> <h3>DecodedSubjectAltNames</h3>
<p>Returns a pointer to an array of strings containing all the alternative subject name extensions.</p>
<p>Each such extension is represented as a decoded ASN.1 value, i.e. a pointer to a list of pointers to objects, each object having a single key with the type of the alternative name and a value specific to that type.</p>
<p>Example return value:</p>

<pre>  [
    [
      {
        'directoryName' =&gt; {
          'rdnSequence' =&gt; [
            [
              {
                'value' =&gt; { 'utf8String' =&gt; 'example' },
                'type' =&gt; '2.5.4.3'
              }
            ]
          ]
        }
      },
      {
        'dNSName' =&gt; 'example.com'
      }
    ]
  ]
</pre> <h3>authorityCertIssuer</h3>
<p>returns a pointer to an array of strings building the DN of the Authority Cert Issuer. Attributenames for the most common Attributes are translated from the OID-Numbers, unknown numbers are output verbatim. undef if the extension is not set in the certificate.</p>

<pre>  $decoded= Crypt::X509-&gt;new($cert);
  print &quot;Certificate was authorised by:&quot;.join(',',@{$decoded-&gt;authorityCertIssuer}).&quot;\n&quot;;
</pre> <h3>authority_serial</h3>
<p>Returns the authority's certificate serial number.</p> <h3>key_identifier</h3>
<p>Returns the authority key identifier or undef if it is a rooted cert</p> <h3>authority_cn</h3>
<p>Returns the authority's ca.</p> <h3>authority_country</h3>
<p>Returns the authority's country.</p> <h3>authority_state</h3>
<p>Returns the authority's state.</p> <h3>authority_locality</h3>
<p>Returns the authority's locality.</p> <h3>authority_org</h3>
<p>Returns the authority's organization.</p> <h3>authority_email</h3>
<p>Returns the authority's email.</p> <h3>CRLDistributionPoints</h3>
<p>Returns the CRL distribution points as an array of strings (with one value usually)</p> <h3>CRLDistributionPoints2</h3>
<p>Returns the CRL distribution points as an array of hashes (allowing for some variations)</p> <h3>CertificatePolicies</h3>
<p>Returns the CertificatePolicies as an array of strings</p> <h3>EntrustVersionInfo</h3>
<p>Returns the EntrustVersion as a string</p>

<pre>    print &quot;Entrust Version: &quot;, $decoded-&gt;EntrustVersion, &quot;\n&quot;;
    Example Output: Entrust Version: V7.0
</pre> <h3>SubjectDirectoryAttributes</h3>
<p>Returns the SubjectDirectoryAttributes as an array of key = value pairs, to include a data type</p>

<pre>    print &quot;Subject Directory Attributes: &quot;, join( ', ' , @{ $decoded-&gt;SubjectDirectoryAttributes } ), &quot;\n&quot;;
    Example Output: Subject Directory Attributes: 1.2.840.113533.7.68.29 = 7 (integer)
</pre> <h3>BasicConstraints</h3>
<p>Returns the BasicConstraints as an array and the criticallity pre-pended.</p> <h3>subject_keyidentifier</h3>
<p>Returns the subject key identifier from the extensions.</p> <h3>SubjectInfoAccess</h3>
<p>Returns the SubjectInfoAccess as an array of hashes with key=value pairs.</p>

<pre>        print &quot;Subject Info Access: &quot;;
        if ( defined $decoded-&gt;SubjectInfoAccess ) {
            my %SIA = $decoded-&gt;SubjectInfoAccess;
            for my $key ( keys %SIA ) {
                print &quot;\n\t$key: \n\t&quot;;
                print join( &quot;\n\t&quot; , @{ $SIA{$key} } ), &quot;\n&quot;;
            }
        } else { print &quot;\n&quot; }
    Example Output:
        Subject Info Access:
            1.3.6.1.5.5.7.48.5:
            uniformResourceIdentifier = http://pki.treas.gov/root_sia.p7c
            uniformResourceIdentifier = ldap://ldap.treas.gov/ou=US%20Treasury%20Root%20CA,ou=Certification%20Authorities,ou=Department%20of%20the%20Treasury,o=U.S.%20Government,c=US?cACertificate;binary,crossCertificatePair;binary
</pre> <h3>PGPExtension</h3>
<p>Returns the creation timestamp of the corresponding OpenPGP key. (see http://www.imc.org/ietf-openpgp/mail-archive/msg05320.html)</p>

<pre>        print &quot;PGPExtension: &quot;;
        if ( defined $decoded-&gt;PGPExtension ) {
            my $creationtime = $decoded-&gt;PGPExtension;
            printf &quot;\n\tcorresponding OpenPGP Creation Time: &quot;, $creationtime, &quot;\n&quot;;
                }
    Example Output:
        PGPExtension:
                    whatever
</pre> <h2>SEE ALSO</h2>
<p>See the examples of &quot;Convert::ASN1&quot; and the &lt;perl-ldap@perl.org&gt; Mailing List. An example on how to load certificates can be found in <i>t\Crypt-X509.t</i>.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module is based on the x509decode script, which was contributed to Convert::ASN1 in 2002 by Norbert Klasen.</p> <h2>AUTHORS</h2>
<p>Mike Jackson &lt;mj@sci.fi&gt;, Alexander Jung &lt;alexander.w.jung@gmail.com&gt;, Duncan Segrest &lt;duncan@gigageek.info&gt; Oliver Welter &lt;owelter@whiterabbitsecurity.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Mike Jackson &lt;mj@sci.fi&gt;. Copyright (c) 2001-2002 Norbert Klasen, DAASI International GmbH.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
