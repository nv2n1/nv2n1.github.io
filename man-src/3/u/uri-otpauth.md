---
title: "URI::otpauth(3)"
name: "uri-otpauth"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-otpauth/"
description: "URI::otpauth – URI scheme for secret keys for OTP secrets. Usually found in QR codes"
---

<p>URI::otpauth – URI scheme for secret keys for OTP secrets. Usually found in QR codes</p> <h2>VERSION</h2>
<p>Version 5.29</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI;
  # optauth URI from textual uri
  my $uri = URI-&gt;new( 'otpauth://totp/Example:alice@google.com?secret=NFZS25DINFZV643VOAZXELLTGNRXEM3UH4&amp;issuer=Example' );
  # same URI but created from arguments
  my $uri = URI::otpauth-&gt;new( type =&gt; 'totp', issuer =&gt; 'Example', account_name =&gt; 'alice@google.com', secret =&gt; 'is-this_sup3r-s3cr3t?' );</code></pre><h2>DESCRIPTION</h2>
<p>This URI scheme is defined in &lt;https://github.com/google/google-authenticator/wiki/Key-Uri-Format/&gt;:</p> <h2>SUBROUTINES/METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Create a new URI::otpauth. The available arguments are listed below;</p>
<ul> <li>account_name - this can be the account name (probably an email address) used when authenticating with this secret. It is an optional field.</li> <li>algorithm - this is the cryptographic hash function &lt;https://en.wikipedia.org/wiki/Cryptographic_hash_function&gt; that should be used. Current values are SHA1 &lt;https://en.wikipedia.org/wiki/SHA-1&gt;, SHA256 &lt;https://en.wikipedia.org/wiki/SHA-2&gt; or SHA512 &lt;https://en.wikipedia.org/wiki/SHA-2&gt;. It is an optional field and will default to SHA1.</li> <li>counter - this is only required when the type is HOTP.</li> <li>digits - this determines the length &lt;https://github.com/google/google-authenticator/wiki/Key-Uri-Format/#digits&gt; of the code presented to the user. It is an optional field and will default to 6 digits.</li> <li>issuer - this can be the application / system &lt;https://github.com/google/google-authenticator/wiki/Key-Uri-Format/#issuer&gt; that this secret can be used to authenticate to. It is an optional field.</li> <li>label - this is the issuer and the account name &lt;https://github.com/google/google-authenticator/wiki/Key-Uri-Format/#label&gt; joined with a &quot;:&quot; character. It is an optional field.</li> <li>period - this is the period that the TOTP code is valid for &lt;https://github.com/google/google-authenticator/wiki/Key-Uri-Format/#counter&gt;. It is an optional field and will default to 30 seconds.</li> <li>secret - this is the key &lt;https://en.wikipedia.org/wiki/Key_(cryptography)&gt; that the TOTP &lt;https://en.wikipedia.org/wiki/Time-based_one-time_password&gt;/HOTP &lt;https://en.wikipedia.org/wiki/HMAC-based_one-time_password&gt; algorithm uses to derive the value. It is an arbitrary byte string and must remain private. This field is mandatory.</li> <li>type - this can be 'hotp &lt;https://en.wikipedia.org/wiki/HMAC-based_one-time_password&gt;' or 'totp &lt;https://en.wikipedia.org/wiki/Time-based_one-time_password&gt;'. This field will default to 'totp'.</li>
</ul> <h3>&quot;algorithm&quot;</h3>
<p>Get or set the algorithm of this otpauth URI.</p> <h3>&quot;account_name&quot;</h3>
<p>Get or set the account_name of this otpauth URI.</p> <h3>&quot;counter&quot;</h3>
<p>Get or set the counter of this otpauth URI.</p> <h3>&quot;digits&quot;</h3>
<p>Get or set the digits of this otpauth URI.</p> <h3>&quot;issuer&quot;</h3>
<p>Get or set the issuer of this otpauth URI.</p> <h3>&quot;label&quot;</h3>
<p>Get or set the label of this otpauth URI.</p> <h3>&quot;period&quot;</h3>
<p>Get or set the period of this otpauth URI.</p> <h3>&quot;secret&quot;</h3>
<p>Get or set the secret of this otpauth URI.</p> <h3>&quot;type&quot;</h3>
<p>Get or set the type of this otpauth URI.</p>

<pre>  my $type = $uri-&gt;type('hotp');
</pre> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>URI::otpauth requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>URI</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;secret is a mandatory parameter for URI::otpauth&quot;</dt> 
<dd>The secret parameter was not detected for the URI::otpauth-&gt;<b>new()</b> method.</dd>
</dl> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>To report a bug, or view the current list of bugs, please visit &lt;https://github.com/libwww-perl/URI/issues&gt;</p> <h2>AUTHOR</h2>
<p>David Dick &quot;&lt;ddick@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2024, David Dick &quot;&lt;ddick@cpan.org&gt;&quot;.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
