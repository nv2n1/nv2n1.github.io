---
title: "Crypt::OpenSSL::X509(3)"
name: "crypt-openssl-x509"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-openssl-x509/"
description: "Crypt::OpenSSL::X509 – Perl extension to OpenSSL's X509 API."
---

<p>Crypt::OpenSSL::X509 – Perl extension to OpenSSL's X509 API.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::OpenSSL::X509;
  my $x509 = Crypt::OpenSSL::X509-&gt;new_from_file('cert.pem');
  print $x509-&gt;pubkey() . "\n";
  print $x509-&gt;subject() . "\n";
  print $x509-&gt;hash() . "\n";
  print $x509-&gt;email() . "\n";
  print $x509-&gt;issuer() . "\n";
  print $x509-&gt;issuer_hash() . "\n";
  print $x509-&gt;notBefore() . "\n";
  print $x509-&gt;notAfter() . "\n";
  print $x509-&gt;modulus() . "\n";
  print $x509-&gt;exponent() . "\n";
  print $x509-&gt;fingerprint_md5() . "\n";
  print $x509-&gt;fingerprint_sha256() . "\n";
  print $x509-&gt;as_string() . "\n";
  my $x509 = Crypt::OpenSSL::X509-&gt;new_from_string(
    $der_encoded_data, Crypt::OpenSSL::X509::FORMAT_ASN1
  );
  # given a time offset of $seconds, will the certificate be valid?
  if ($x509-&gt;checkend($seconds)) {
    # cert is expired at $seconds offset
  } else {
    # cert is ok at $seconds offset
  }
  my $exts = $x509-&gt;extensions_by_oid();
  foreach my $oid (keys %$exts) {
    my $ext = $$exts{$oid};
    print $oid, " ", $ext-&gt;object()-&gt;name(), ": ", $ext-&gt;value(), "\n";
  }</code></pre><h2>ABSTRACT</h2>
<pre>  Crypt::OpenSSL::X509 - Perl extension to OpenSSL's X509 API.
</pre> <h2>DESCRIPTION</h2>
<pre>  This implement a large majority of OpenSSL's useful X509 API.
  The email() method supports both certificates where the
  subject is of the form:
  &quot;... CN=Firstname lastname/emailAddress=user@domain&quot;, and also
  certificates where there is a X509v3 Extension of the form
  &quot;X509v3 Subject Alternative Name: email=user@domain&quot;.
</pre> <h3>SUPPORTED OPENSSL VERSIONS</h3>
<p>This module supports multiple versions of OpenSSL and maintains backward compatibility:</p>
<dl> 
<dt>OpenSSL 1.0.x - Legacy support (1.0.2 and later)</dt> 
 
<dt>OpenSSL 1.1.x - Full support</dt> 
 
<dt>OpenSSL 3.x - Full support (current stable)</dt> 
 
<dt>OpenSSL 4.x - Full support (with ASN1 opaque structure compatibility)</dt> 
 
<dt>LibreSSL 2.x/3.x - Compatible</dt> 

</dl>
<p>OpenSSL 4.0.0 introduced opaque ASN1 string types, requiring the use of accessor functions instead of direct structure member access. This module uses conditional compilation to maintain compatibility across all versions while supporting the new OpenSSL 4.x API requirements.</p> <h3>EXPORT</h3>
<p>None by default.</p>
<p>On request:</p>

<pre>        FORMAT_UNDEF FORMAT_ASN1 FORMAT_TEXT FORMAT_PEM
        FORMAT_PKCS12 FORMAT_SMIME FORMAT_ENGINE FORMAT_IISSGC
</pre> <h2>FUNCTIONS</h2> <h3>X509 CONSTRUCTORS</h3>
<dl> 
<dt>new ( )</dt> 
<dd>Create a new X509 object.</dd> 
<dt>new_from_string ( STRING [ FORMAT ] )</dt> 
 
<dt>new_from_file ( FILENAME [ FORMAT ] )</dt> 
<dd>Create a new X509 object from a string or file. &quot;FORMAT&quot; should be &quot;FORMAT_ASN1&quot; or &quot;FORMAT_PEM&quot;.</dd>
</dl> <h3>X509 ACCESSORS</h3>
<dl> 
<dt>subject</dt> 
<dd>Subject name as a string.</dd> 
<dt>issuer</dt> 
<dd>Issuer name as a string.</dd> 
<dt>issuer_hash</dt> 
<dd>Issuer name hash as a string.</dd> 
<dt>serial</dt> 
<dd>Serial number as a string.</dd> 
<dt>hash</dt> 
<dd>Alias for subject_hash</dd> 
<dt>subject_hash</dt> 
<dd>Subject name hash as a string.</dd> 
<dt>notBefore</dt> 
<dd>&quot;notBefore&quot; time as a string.</dd> 
<dt>notAfter</dt> 
<dd>&quot;notAfter&quot; time as a string.</dd> 
<dt>email</dt> 
<dd>Email addresses as string, if multiple addresses found, they are separated by a space (' ').</dd> 
<dt>version</dt> 
<dd>Certificate version as a string.</dd> 
<dt>sig_alg_name</dt> 
<dd>Signature algorithm name as a string.</dd> 
<dt>key_alg_name</dt> 
<dd>Public key algorithm name as a string.</dd> 
<dt>curve</dt> 
<dd>Name of the EC curve used in the public key.</dd>
</dl> <h3>X509 METHODS</h3>
<dl> 
<dt>subject_name ( )</dt> 
 
<dt>issuer_name ( )</dt> 
<dd>Return a Name object for the subject or issuer name. Methods for handling Name objects are given below.</dd> 
<dt>is_selfsigned ( )</dt> 
<dd>Return Boolean value if subject and issuer name are the same.</dd> 
<dt>as_string ( [ FORMAT ] )</dt> 
<dd>Return the certificate as a string in the specified format. &quot;FORMAT&quot; can be one of &quot;FORMAT_PEM&quot; (the default) or &quot;FORMAT_ASN1&quot;.</dd> 
<dt>modulus ( )</dt> 
<dd>Return the modulus for an RSA public key as a string of hex digits. For DSA and EC return the public key. Other algorithms are not supported.</dd> 
<dt>bit_length ( )</dt> 
<dd>Return the length of the modulus as a number of bits.</dd> 
<dt>fingerprint_md5 ( )</dt> 
 
<dt>fingerprint_sha1 ( )</dt> 
 
<dt>fingerprint_sha224 ( )</dt> 
 
<dt>fingerprint_sha256 ( )</dt> 
 
<dt>fingerprint_sha384 ( )</dt> 
 
<dt>fingerprint_sha512 ( )</dt> 
<dd>Return the specified message digest for the certificate.</dd> 
<dt>checkend( OFFSET )</dt> 
<dd>Given an offset in seconds, will the certificate be expired? Returns True if the certificate will be expired. False otherwise.</dd> 
<dt>pubkey ( )</dt> 
<dd>Return the RSA, DSA, or EC public key.</dd> 
<dt>num_extensions ( )</dt> 
<dd>Return the number of extensions in the certificate.</dd> 
<dt>extension ( INDEX )</dt> 
<dd>Return the Extension specified by the integer &quot;INDEX&quot;. Methods for handling Extension objects are given below.</dd> 
<dt>extensions_by_oid ( )</dt> 
 
<dt>extensions_by_name ( )</dt> 
 
<dt>extensions_by_long_name ( )</dt> 
<dd>Return a hash of Extensions indexed by OID or name.</dd> 
<dt>has_extension_oid ( OID )</dt> 
<dd>Return true if the certificate has the extension specified by &quot;OID&quot;.</dd> 
<dt>subjectaltname ( )</dt> 
<dd>Uses Convert::ASN1 to extract the Subject Alternative Names from the X509 object. subjectaltname ( ) returns an array of objects, each object representing a SAN. <p>These could be of the following types (as defined in the embedded ASN.1 schema):</p> </dd>
</dl> <ul> <li>rfc822Name — email address (IA5String)</li> <li>dNSName — DNS hostname (IA5String)</li> <li>x400Address — X.400 address (ANY)</li> <li>directoryName — Distinguished Name (RDNSequence)</li> <li>ediPartyName — EDI party name (EDIPartyName)</li> <li>uniformResourceIdentifier — URI (IA5String)</li> <li>iPAddress — IP address (OCTET STRING; 4 bytes IPv4, 16 bytes IPv6)</li> <li>registeredID — OID (OBJECT IDENTIFIER)</li>
</ul> <p>Note: &quot;otherName&quot; (tag [0] in RFC 5280) is not implemented and will never appear in the output.</p>

<pre>    [
        {
            'rfc822Name' =&gt; 'altuser@mpi-sws.org'
        },
        {
            'rfc822Name' =&gt; 'user@mpi-sws.org'
        },
    ]
</pre> <h3>X509::Extension METHODS</h3>
<dl> 
<dt>critical ( )</dt> 
<dd>Return a value indicating if the extension is critical or not. FIXME: the value is an ASN.1 BOOLEAN value.</dd> 
<dt>object ( )</dt> 
<dd>Return the ObjectID of the extension. Methods for handling ObjectID objects are given below.</dd> 
<dt>value ( )</dt> 
<dd>Return the value of the extension as an <b>asn1parse</b>(1) style hex dump.</dd> 
<dt>as_string ( )</dt> 
<dd>Return a human-readable version of the extension as formatted by X509V3_EXT_print. Note that this will return an empty string for OIDs with unknown ASN.1 encodings.</dd> 
<dt>basicC ( TYPE )</dt> 
<dd>Return the value of a basicConstraints field. &quot;TYPE&quot; must be &quot;ca&quot; (returns 1 if the certificate is a CA, 0 otherwise) or &quot;pathlen&quot; (returns the path length constraint, or 0 if absent). <p><b>Throws</b> if the basicConstraints extension DER cannot be parsed. Callers that process certificates from untrusted sources should wrap this call in &quot;eval {}&quot;:</p>  <pre>    my $is_ca = eval { $ext-&gt;basicC('ca') } // 0;
    </pre> </dd> 
<dt>ia5string ( )</dt> 
<dd>Return the value of an IA5String extension (e.g. &quot;nsComment&quot;) as a string. Returns an empty string if the extension DER cannot be parsed.</dd> 
<dt>bit_string ( )</dt> 
<dd>Return the bit-string value of a key usage or Netscape certificate type extension as a string of 0/1 characters. Returns an empty string if the extension DER cannot be parsed.</dd> 
<dt>auth_att ( )</dt> 
<dd>Return 1 if the Authority Key Identifier extension contains a keyIdentifier field, 0 otherwise. Returns 0 if the extension DER cannot be parsed.</dd> 
<dt>keyid_data ( )</dt> 
<dd>Return the key identifier octets from a subjectKeyIdentifier or authorityKeyIdentifier extension as a binary string. Returns an empty string if the extension DER cannot be parsed or if the optional keyIdentifier field is absent.</dd> 
<dt>extendedKeyUsage ( )</dt> 
<dd>Return the extended key usage OIDs as a space-separated string of short names (e.g. &quot;serverAuth clientAuth&quot;). OIDs with no registered short name are silently omitted. Returns an empty string if the extension DER cannot be parsed.</dd>
</dl> <h3>X509::ObjectID METHODS</h3>
<dl> 
<dt>name ( )</dt> 
<dd>Return the long name of the object as a string.</dd> 
<dt>oid ( )</dt> 
<dd>Return the numeric dot-separated form of the object identifier as a string.</dd>
</dl> <h3>X509::Name METHODS</h3>
<dl> 
<dt>as_string ( )</dt> 
<dd>Return a string representation of the Name</dd> 
<dt>entries ( )</dt> 
<dd>Return an array of Name_Entry objects. Methods for handling Name_Entry objects are given below.</dd> 
<dt>has_entry ( TYPE [ LASTPOS ] )</dt> 
 
<dt>has_long_entry ( TYPE [ LASTPOS ] )</dt> 
 
<dt>has_oid_entry ( TYPE [ LASTPOS ] )</dt> 
<dd>Return true if a name has an entry of the specified &quot;TYPE&quot;. Depending on the function the &quot;TYPE&quot; may be in the short form (e.g. &quot;CN&quot;), long form (&quot;commonName&quot;) or OID (2.5.4.3). If &quot;LASTPOS&quot; is specified then the search is made from that index rather than from the start.</dd> 
<dt>get_index_by_type ( TYPE [ LASTPOS ] )</dt> 
 
<dt>get_index_by_long_type ( TYPE [ LASTPOS ] )</dt> 
 
<dt>get_index_by_oid_type ( TYPE [ LASTPOS ] )</dt> 
<dd>Return the index of an entry of the specified &quot;TYPE&quot; in a name. Depending on the function the &quot;TYPE&quot; may be in the short form (e.g. &quot;CN&quot;), long form (&quot;commonName&quot;) or OID (2.5.4.3). If &quot;LASTPOS&quot; is specified then the search is made from that index rather than from the start.</dd> 
<dt>get_entry_by_type ( TYPE [ LASTPOS ] )</dt> 
 
<dt>get_entry_by_long_type ( TYPE [ LASTPOS ] )</dt> 
<dd>These methods work similarly to get_index_by_* but return the Name_Entry rather than the index.</dd>
</dl> <h3>X509::Name_Entry METHODS</h3>
<dl> 
<dt>as_string ( [ LONG ] )</dt> 
<dd>Return a string representation of the Name_Entry of the form &quot;typeName=Value&quot;. If &quot;LONG&quot; is 1, the long form of the type is used.</dd> 
<dt>type ( [ LONG ] )</dt> 
<dd>Return a string representation of the type of the Name_Entry. If &quot;LONG&quot; is 1, the long form of the type is used.</dd> 
<dt>value ( )</dt> 
<dd>Return a string representation of the value of the Name_Entry.</dd> 
<dt>is_printableString ( )</dt> 
 
<dt>is_ia5string ( )</dt> 
 
<dt>is_utf8string ( )</dt> 
 
<dt>is_asn1_type ( [ASN1_TYPE] )</dt> 
<dd>Return true if the Name_Entry value is of the specified type. The value of &quot;ASN1_TYPE&quot; should be as listed in OpenSSL's &quot;asn1.h&quot;.</dd>
</dl> <h2>ISSUE REPORTING</h2>
<p>Please report any bugs or feature requests using <b>GitHub</b>.</p>
<dl> 
<dt>•</dt> 
<dd>GitHub Issues &lt;https://github.com/dsully/perl-crypt-openssl-x509/issues&gt;</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>OpenSSL website &lt;https://www.openssl.org/&gt;</li> <li>Crypt::OpenSSL::RSA &lt;https://metacpan.org/pod/Crypt::OpenSSL::RSA&gt;</li> <li>Crypt::OpenSSL::Bignum &lt;https://metacpan.org/pod/Crypt::OpenSSL::Bignum&gt;</li> <li>Crypt::OpenSSL::Guess &lt;https://metacpan.org/pod/Crypt::OpenSSL::Guess&gt;</li>
</ul> <h2>AUTHOR</h2>
<ul> <li>Dan Sully, original author</li> <li>Jonas Brømsø, current maintainer</li> <li>Please see the &quot;ACKNOWLEDGEMENTS&quot; section for a list of contributors.</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>In alphabetical order.</p>
<ul> <li>@eserte</li> <li>@kmx</li> <li>@stphnlyd</li> <li>Ashley Hindmarsh @bestscarper</li> <li>Bernhard M. Wiedemann @bmwiedemann</li> <li>Brad Davidson @brandond</li> <li>Daniel Kahn Gillmor</li> <li>Daniel Risacher</li> <li>David O'Callaghan</li> <li>David Steinbrunner @dsteinbrunner</li> <li>dsteinwand</li> <li>Florian Schlichting @fschlich</li> <li>IKEDA Soji @ikedas</li> <li>James Hunt @jhunt</li> <li>James Rouzier @jrouzierinverse</li> <li>Johanna @0xxon</li> <li>Jonas Brømsø @jonasbn</li> <li>Louise Doran</li> <li>Maxime Besson @maxbes</li> <li>Michael McClimon @mmcclimon</li> <li>Michal Josef Špaček @michal-josef-spacek</li> <li>Neil Bowers @neilb</li> <li>Nicholas Harteau</li> <li>Otmar Lendl</li> <li>Patrick C. @errror</li> <li>Patrick Cernko</li> <li>Petr Pisar @ppisar</li> <li>pi-rho</li> <li>Salvador Fandiño @salva</li> <li>Sebastian Andrzej Siewior</li> <li>Sho Nakatani @laysakura</li> <li>Shoichi Kaji @skaji</li> <li>Timothy Legge @timlegge</li> <li>Todd Rinaldo @toddr</li> <li>Uli Scholler</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004 by Dan Sully</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
