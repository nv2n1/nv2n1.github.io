---
title: "Web::ID::Certificate(3)"
name: "web-id-certificate"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-id-certificate/"
description: "Web::ID::Certificate – an x509 certificate"
---

<p>Web::ID::Certificate – an x509 certificate</p> <h2>SYNOPSIS</h2>
<pre><code> my $cert = Web::ID::Certificate-&gt;new(pem =&gt; $pem_encoded_x509);
 foreach (@{ $cert-&gt;subject_alt_names })
 {
   say "SAN: ", $_-&gt;type, " = ", $_-&gt;value;
 }</code></pre><h2>DESCRIPTION</h2> <h3>Constructor</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Standard Moose-style constructor.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;pem&quot;</dt> 
<dd>A PEM-encoded string for the certificate. <p>This is usually the only attribute you want to pass to the constructor. Allow the others to be built automatically.</p> </dd> 
<dt>&quot;public_key&quot;</dt> 
<dd>A Web::ID::RSAKey object.</dd> 
<dt>&quot;fingerprint&quot;</dt> 
<dd>A string identifier for the certificate. It is the lower-cased hexadecimal SHA1 hash of the DER-encoded certificate. <p>This is not used in WebID authentication, but may be used as an identifier for the certificate if you need to keep it in a cache.</p> </dd> 
<dt>&quot;not_before&quot;</dt> 
<dd>DateTime object indicating when the certificate started (or will start) to be valid.</dd> 
<dt>&quot;not_after&quot;</dt> 
<dd>DateTime object indicating when the certificate will cease (or has ceased) to be valid.</dd> 
<dt>&quot;subject_alt_names&quot;</dt> 
<dd>An arrayref containing a list of subject alt names (Web::ID::SAN objects) associated with the certificate. These are sorted in the order they'll be tried for WebID authentication.</dd> 
<dt>&quot;san_factory&quot;</dt> 
<dd>A coderef used for building Web::ID::SAN objects. It's very unlikely you need to play with this - the default is probably OK. But changing this is &quot;supported&quot; (in so much as any of this is supported). <p>The coderef is passed a hash (not hashref) along the lines of:</p>  <pre> (
   type  =&gt; 'uniformResourceIdentifier',
   value =&gt; 'http://example.com/id/alice',
 )
    </pre> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;timely&quot;</dt> 
<dd>Checks &quot;not_before&quot; and &quot;not_after&quot; against the current system time to indicate whether the certifixate is temporally valid. Returns a boolean. <p>You can optionally pass it a DateTime object to use instead of the current system time.</p> </dd> 
<dt>&quot;exponent&quot;</dt> 
<dd>Delegated to the &quot;public_key&quot; attribute.</dd> 
<dt>&quot;modulus&quot;</dt> 
<dd>Delegated to the &quot;public_key&quot; attribute.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Web-ID&gt;.</p> <h2>SEE ALSO</h2>
<p>Web::ID, Web::ID::SAN, Web::ID::RSAKey.</p>
<p>Web::ID::Certificate::Generator - augments this class to add the ability to generate new WebID certificates.</p>
<p>Crypt::X509 provides a pure Perl X.509 certificate parser, and is used internally by this module.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
