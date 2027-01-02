---
title: "OAuth::Lite2::Signer::Algorithm(3)"
name: "oauth-lite2-signer-algorithm"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-signer-algorithm/"
description: "OAuth::Lite2::Signer::Algorithm – signature algorithm base class."
---

<p>OAuth::Lite2::Signer::Algorithm – signature algorithm base class.</p> <h2>SYNOPSIS</h2>
<p>Imlement child class inheriting this.</p><pre><code>    package OAuth::Lite2::Signer::Algorithm::Foo;
    use parent 'OAuth::Lite2::Signer::Algorithm';
    sub hash {
        # override
    }
    1;</code></pre><p>And use with 'hash' method interface.</p><pre><code>    my $algorithm = OAuth::Lite2::Signer::Algorithm::Foo-&gt;new;
    my $signature = $algorithm-&gt;hash($key, $text);</code></pre><h2>DESCRIPTION</h2>
<p>DEPRECATED. signature algorithm base class.</p> <h2>METHODS</h2> <h3>new( )</h3>
<p>Constructor.</p> <h3>name</h3>
<p>Returns a name of the algorithm.</p> <h3>hash( $key, $text )</h3>
<p>Generate signature.</p>

<pre>    my $signature = $algorithm-&gt;hash($key, $text);
</pre> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Signer::Algorithms OAuth::Lite2::Signer::Algorithm::HMAC_SHA1 OAuth::Lite2::Signer::Algorithm::HMAC_SHA256</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
