---
title: "OAuth::Lite2::Util(3)"
name: "oauth-lite2-util"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-util/"
description: "OAuth::Lite2::Util – utility methods for OAuth 2.0"
---

<p>OAuth::Lite2::Util – utility methods for OAuth 2.0</p> <h2>SYNOPSIS</h2>
<pre><code>    use OAuth::Lite2::Util qw(encode_param, decode_param);
    my $encoded = encode_param($str);
    my $origin = decode_param($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module exports utility methods for OAuth 2.0.</p> <h2>METHODS</h2> <h3>encode_param ($str)</h3> <h3>decode_param ($str)</h3> <h3>parse_content ($content)</h3> <h3>build_content ($params)</h3> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
