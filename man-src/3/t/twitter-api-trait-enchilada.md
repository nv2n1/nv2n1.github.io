---
title: "Twitter::API::Trait::Enchilada(3)"
name: "twitter-api-trait-enchilada"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-trait-enchilada/"
description: "Twitter::API::Trait::Enchilada – Sometimes you want the whole enchilada"
---

<p>Twitter::API::Trait::Enchilada – Sometimes you want the whole enchilada</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Twitter::API;
    my $client = Twitter::API-&gt;new_with_traits(
        traits =&gt; 'Enchilada',
        %other_new_options
    );</code></pre><h2>DESCRIPTION</h2>
<p>This is just a shortcut for applying commonly used traits. Because, sometimes, you just want the whole enchilada.</p>
<p>This role simply bundles the following traits. See those modules for details.</p>
<ul> <li>ApiMethods</li> <li>NormalizeBooleans</li> <li>RetryOnError</li> <li>DecodeHtmlEntites</li>
</ul> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
