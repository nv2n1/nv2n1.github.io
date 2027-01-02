---
title: "OAuth::Lite2::Signer::Algorithms(3)"
name: "oauth-lite2-signer-algorithms"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-signer-algorithms/"
description: "OAuth::Lite2::Signer::Algorithms – signature algorithms"
---

<p>OAuth::Lite2::Signer::Algorithms – signature algorithms</p> <h2>SYNOPSIS</h2>
<pre><code>    my $algorithm = OAuth::Lite2::Signer::Algorithms-&gt;get_algorithm('hmac-sha256');
    my $signature = $algorithm-&gt;hash($key, $text);</code></pre><h2>DESCRIPTION</h2>
<p>DEPRECATED. algorithm object store for OAuth 2.0 signature.</p> <h2>METHODS</h2> <h3>add_algorithm( $signer )</h3>
<p>Add signer algorithm object. the class should be OAuth::Lite2::Signer::Algorithm or its child. OAuth::Lite2::Signer::Algorithm::HMAC_SHA256 is automatically added by default.</p> <h3>get_algorithm( $algorithm_name )</h3>
<p>Get algorithm object by its name.</p>

<pre>    my $algorithm = OAuth::Lite2::Signer::Algorithms-&gt;get_algorithm('hmac-sha256');
</pre> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Signer::Algorithm OAuth::Lite2::Signer::Algorithm::HMAC_SHA1 OAuth::Lite2::Signer::Algorithm::HMAC_SHA256</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
