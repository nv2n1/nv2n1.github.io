---
title: "CHI::Driver::Null(3)"
name: "chi-driver-null"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-driver-null/"
description: "CHI::Driver::Null – Nothing is cached"
---

<p>CHI::Driver::Null – Nothing is cached</p> <h2>VERSION</h2>
<p>version 0.61</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI;
    my $cache = CHI-&gt;new(driver =&gt; 'Null');
    $cache-&gt;set('key', 5);
    my $value = $cache-&gt;get('key');   # returns undef</code></pre><h2>DESCRIPTION</h2>
<p>This cache driver implements the full CHI interface without ever actually storing items. Useful for disabling caching in an application, for example.</p> <h2>SEE ALSO</h2>
<p>CHI</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
