---
title: "PBKDF2::Tiny(3)"
name: "pbkdf2-tiny"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pbkdf2-tiny/"
description: "PBKDF2::Tiny – Minimalist PBKDF2 (RFC 2898) with HMAC-SHA1 or HMAC-SHA2"
---

<p>PBKDF2::Tiny – Minimalist PBKDF2 (RFC 2898) with HMAC-SHA1 or HMAC-SHA2</p> <h2>VERSION</h2>
<p>version 0.005</p> <h2>SYNOPSIS</h2>
<pre><code>    use PBKDF2::Tiny qw/derive verify/;
    my $dk = derive( 'SHA-1', $pass, $salt, $iters );
    if ( verify( $dk, 'SHA-1', $pass, $salt, $iters ) ) {
        # password is correct
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an RFC 2898 &lt;https://tools.ietf.org/html/rfc2898&gt; compliant PBKDF2 implementation using HMAC-SHA1 or HMAC-SHA2 in under 100 lines of code. If you are using Perl 5.10 or later, it uses only core Perl modules. If you are on an earlier version of Perl, you need Digest::SHA or Digest::SHA::PurePerl.</p>
<p>All documented functions are optionally exported. No functions are exported by default.</p> <h2>FUNCTIONS</h2> <h3>derive</h3>
<pre>    $dk = derive( $type, $password, $salt, $iterations, $dk_length )
</pre>
<p>The &quot;derive&quot; function outputs a binary string with the derived key. The first argument indicates the digest function to use. It must be one of: SHA-1, SHA-224, SHA-256, SHA-384, or SHA-512.</p>
<p>If a password or salt are not provided, they default to the empty string, so don't do that! RFC 2898 recommends &lt;https://tools.ietf.org/html/rfc2898#section-4.1&gt; a random salt of at least 8 octets. If you need a cryptographically strong salt, consider Crypt::URandom.</p>
<p>The password and salt should encoded as octet strings. If not (i.e. if Perl's internal 'UTF8' flag is on), then an exception will be thrown.</p>
<p>The number of iterations defaults to 1000 if not provided. If the derived key length is not provided, it defaults to the output size of the digest function.</p> <h3>derive_hex</h3>
<p>Works just like &quot;derive&quot; but outputs a hex string.</p> <h3>verify</h3>
<pre>    $bool = verify( $dk, $type, $password, $salt, $iterations, $dk_length );
</pre>
<p>The &quot;verify&quot; function checks that a given derived key (in binary form) matches the password and other parameters provided using a constant-time comparison function.</p>
<p>The first parameter is the derived key to check. The remaining parameters are the same as for &quot;derive&quot;.</p> <h3>verify_hex</h3>
<p>Works just like &quot;verify&quot; but the derived key must be a hex string (without a leading &quot;0x&quot;).</p> <h3>digest_fcn</h3>
<pre>    ($fcn, $block_size, $digest_length) = digest_fcn('SHA-1');
    $digest = $fcn-&gt;($data);
</pre>
<p>This function is used internally by PBKDF2::Tiny, but made available in case it's useful to someone.</p>
<p>Given one of the valid digest types, it returns a function reference that digests a string of data. It also returns block size and digest length for that digest type.</p> <h3>hmac</h3>
<pre>    $key = $digest_fcn-&gt;($key) if length($key) &gt; $block_size;
    $hmac = hmac( $data, $key, $digest_fcn, $block_size );
</pre>
<p>This function is used internally by PBKDF2::Tiny, but made available in case it's useful to someone.</p>
<p>The first two arguments are the data and key inputs to the HMAC function. Both should be encoded as octet strings, as underlying HMAC/digest functions may croak or may give unexpected results if Perl's internal UTF-8 flag is on.</p>
<p><b>Note</b>: if the key is longer than the digest block size, it must be preprocessed using the digesting function.</p>
<p>The third and fourth arguments must be a digesting code reference (from &quot;digest_fcn&quot;) and block size.</p> <h2>SEE ALSO</h2>
<ul> <li>Crypt::PBKDF2</li> <li>Digest::PBDKF2</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/PBKDF2-Tiny/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/PBKDF2-Tiny&gt;</p>

<pre>  git clone https://github.com/dagolden/PBKDF2-Tiny.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
