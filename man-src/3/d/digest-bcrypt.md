---
title: "Digest::Bcrypt(3)"
name: "digest-bcrypt"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-bcrypt/"
description: "Digest::Bcrypt – Perl interface to the bcrypt digest algorithm"
---

<p>Digest::Bcrypt – Perl interface to the bcrypt digest algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/env perl
    use strict;
    use warnings;
    use utf8;
    use Digest;   # via the Digest module (recommended)
    my $bcrypt = Digest-&gt;new('Bcrypt', cost =&gt; 12, salt =&gt; 'abcdefgh♥stuff');
    # You can forego the cost and salt in favor of settings strings:
    my $bcrypt = Digest-&gt;new('Bcrypt', settings =&gt; '$2a$20$GA.eY03tb02ea0DqbA.eG.');
    # $cost is an integer between 5 and 31
    $bcrypt-&gt;cost(12);
    # $type is a selection between 2a, 2b, 2x, and 2y
    $bcrypt-&gt;type('2b');
    # $salt must be exactly 16 octets long
    $bcrypt-&gt;salt('abcdefgh♥stuff');
    # OR, for good, random salts:
    use Data::Entropy::Algorithms qw(rand_bits);
    $bcrypt-&gt;salt(rand_bits(16*8)); # 16 octets
    # You can forego the cost and salt in favor of settings strings:
    $bcrypt-&gt;settings('$2a$20$GA.eY03tb02ea0DqbA.eG.');
    # add some strings we want to make a secret of
    $bcrypt-&gt;add('some stuff', 'here and', 'here');
    my $digest = $bcrypt-&gt;digest;
    $digest = $bcrypt-&gt;hexdigest;
    $digest = $bcrypt-&gt;b64digest;
    # bcrypt's own non-standard base64 dictionary
    $digest = $bcrypt-&gt;bcrypt_b64digest;
    # Now, let's create a password hash and check it later:
    use Data::Entropy::Algorithms qw(rand_bits);
    my $bcrypt = Digest-&gt;new('Bcrypt', type =&gt; '2b', cost =&gt; 20, salt =&gt; rand_bits(16*8));
    my $settings = $bcrypt-&gt;settings(); # save for later checks.
    my $pass_hash = $bcrypt-&gt;add('Some secret password')-&gt;digest;
    # much later, we can check a password against our hash via:
    my $bcrypt = Digest-&gt;new('Bcrypt', settings =&gt; $settings);
    if ($bcrypt-&gt;add($value_from_user)-&gt;digest eq $known_pass_hash) {
        say "Your password matched";
    }
    else {
        say "Try again!";
    }
    # Now that you've seen how cumbersome/silly that is,
    # please use Crypt::Bcrypt instead of this module.</code></pre><h2>NOTICE</h2>
<p>While maintenance for Digest::Bcrypt will continue, there's no reason to use Digest::Bcrypt when Crypt::Bcrypt already exists. We strongly suggest that you use Crypt::Bcrypt instead.</p>
<p>This &quot;Digest::Bcrypt&quot; interface is crufty and laborious to use when compared to that of Crypt::Bcrypt.</p> <h2>DESCRIPTION</h2>
<p>Digest::Bcrypt provides a Digest-based interface to the Crypt::Bcrypt library.</p>
<p>Please note that you <b>must</b> set a &quot;salt&quot; of exactly 16 octets in length, and you <b>must</b> provide a &quot;cost&quot; in the range 1..31.</p> <h2>ATTRIBUTES</h2>
<p>Digest::Bcrypt implements the following attributes.</p> <h3>cost</h3>
<pre>    $bcrypt = $bcrypt-&gt;cost(20); # allows for method chaining
    my $cost = $bcrypt-&gt;cost();
</pre>
<p>An integer in the range 5..31, this is required.</p>
<p>See Crypt::Eksblowfish::Bcrypt for a detailed description of &quot;cost&quot; in the context of the bcrypt algorithm.</p>
<p>When called with no arguments, it will return the current cost.</p> <h3>salt</h3>
<pre>    $bcrypt = $bcrypt-&gt;salt('abcdefgh♥stuff'); # allows for method chaining
    my $salt = $bcrypt-&gt;salt();
    # OR, for good, random salts:
    use Data::Entropy::Algorithms qw(rand_bits);
    $bcrypt-&gt;salt(rand_bits(16*8)); # 16 octets
</pre>
<p>Sets the value to be used as a salt. Bcrypt requires <b>exactly</b> 16 octets of salt.</p>
<p>It is recommenced that you use a module like Data::Entropy::Algorithms to provide a truly randomized salt.</p>
<p>When called with no arguments, it will return the current salt.</p> <h3>settings</h3>
<pre>    $bcrypt = $bcrypt-&gt;settings('$2a$20$GA.eY03tb02ea0DqbA.eG.'); # allows for method chaining
    my $settings = $bcrypt-&gt;settings();
</pre>
<p>A &quot;settings&quot; string can be used to set the &quot;salt&quot; in Digest::Bcrypt and &quot;cost&quot; in Digest::Bcrypt automatically. Setting the &quot;settings&quot; will override any current values in your &quot;cost&quot; and &quot;salt&quot; attributes.</p>
<p>For details on the &quot;settings&quot; string requirements, please see Crypt::Eksblowfish::Bcrypt.</p>
<p>When called with no arguments, it will return the current settings string.</p> <h3>type</h3>
<pre>    $bcrypt = $bcrypt-&gt;type('2b');
    # method chaining on mutations
    say $bcrypt-&gt;type(); # 2b
</pre>
<p>This sets the subtype of bcrypt used. These subtypes are as defined in Crypt::Bcrypt. The available types are: &quot;2b&quot; which is the current standard, &quot;2a&quot; which is older; it's the one used in Crypt::Eksblowfish, &quot;2y&quot; which is considered equivalent to &quot;2b&quot; and used in PHP. &quot;2x&quot; which is very broken and only needed to work with ancient PHP versions.</p> <h2>METHODS</h2>
<p>Digest::Bcrypt inherits all methods from Digest::base and implements/overrides the following methods as well.</p> <h3>new</h3>
<pre>    my $bcrypt = Digest-&gt;new('Bcrypt', %params);
    my $bcrypt = Digest::Bcrypt-&gt;new(%params);
    my $bcrypt = Digest-&gt;new('Bcrypt', \%params);
    my $bcrypt = Digest::Bcrypt-&gt;new(\%params);
</pre>
<p>Creates a new &quot;Digest::Bcrypt&quot; object. It is recommended that you use the Digest module in the first example rather than using Digest::Bcrypt directly.</p>
<p>Any of the &quot;ATTRIBUTES&quot; in Digest::Bcrypt above can be passed in as a parameter.</p> <h3>add</h3>
<pre>    $bcrypt-&gt;add(&quot;a&quot;); $bcrypt-&gt;add(&quot;b&quot;); $bcrypt-&gt;add(&quot;c&quot;);
    $bcrypt-&gt;add(&quot;a&quot;)-&gt;add(&quot;b&quot;)-&gt;add(&quot;c&quot;);
    $bcrypt-&gt;add(&quot;a&quot;, &quot;b&quot;, &quot;c&quot;);
    $bcrypt-&gt;add(&quot;abc&quot;);
</pre>
<p>Adds data to the message we are calculating the digest for. All the above examples have the same effect.</p> <h3>b64digest</h3>
<pre>    my $digest = $bcrypt-&gt;b64digest;
</pre>
<p>Same as &quot;digest&quot;, but will return the digest base64 encoded.</p>
<p>The &quot;length&quot; of the returned string will be 31 and will only contain characters from the ranges '0'..'9', 'A'..'Z', 'a'..'z', '+', and '/'</p>
<p>The base64 encoded string returned is not padded to be a multiple of 4 bytes long.</p> <h3>bcrypt_b64digest</h3>
<pre>    my $digest = $bcrypt-&gt;bcrypt_b64digest;
</pre>
<p>Same as &quot;digest&quot;, but will return the digest base64 encoded using the alphabet that is commonly used with bcrypt.</p>
<p>The &quot;length&quot; of the returned string will be 31 and will only contain characters from the ranges '0'..'9', 'A'..'Z', 'a'..'z', '+', and '.'</p>
<p>The base64 encoded string returned is not padded to be a multiple of 4 bytes long.</p>
<p><i>Note:</i> This is bcrypt's own non-standard base64 alphabet, It is <b>not</b> compatible with the standard MIME base64 encoding.</p> <h3>clone</h3>
<pre>    my $clone = $bcrypt-&gt;clone;
</pre>
<p>Creates a clone of the &quot;Digest::Bcrypt&quot; object, and returns it.</p> <h3>digest</h3>
<pre>    my $digest = $bcrypt-&gt;digest;
</pre>
<p>Returns the binary digest for the message. The returned string will be 23 bytes long.</p> <h3>hexdigest</h3>
<pre>    my $digest = $bcrypt-&gt;hexdigest;
</pre>
<p>Same as &quot;digest&quot;, but will return the digest in hexadecimal form.</p>
<p>The &quot;length&quot; of the returned string will be 46 and will only contain characters from the ranges '0'..'9' and 'a'..'f'.</p> <h3>reset</h3>
<pre>    $bcrypt-&gt;reset;
</pre>
<p>Resets the object to the same internal state it was in when it was constructed.</p> <h2>SEE ALSO</h2>
<p>Digest, Crypt::Eksblowfish::Bcrypt, Data::Entropy::Algorithms</p> <h2>AUTHOR</h2>
<p>James Aitken &quot;jaitken@cpan.org&quot;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Chase Whitener &quot;capoeira@cpan.org&quot;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by James Aitken.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
