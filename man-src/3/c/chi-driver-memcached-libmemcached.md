---
title: "CHI::Driver::Memcached::libmemcached(3)"
name: "chi-driver-memcached-libmemcached"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-driver-memcached-libmemcached/"
description: "CHI::Driver::Memcached::libmemcached – Distributed cache via Cache::Memcached::libmemcached"
---

<p>CHI::Driver::Memcached::libmemcached -- Distributed cache via Cache::Memcached::libmemcached</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI;
    my $cache = CHI-&gt;new(
        driver =&gt; 'Memcached::libmemcached',
        namespace =&gt; 'products',
        servers =&gt; [ "10.0.0.15:11211", "10.0.0.15:11212", "/var/sock/memcached",
        "10.0.0.17:11211", [ "10.0.0.17:11211", 3 ] ],
        debug =&gt; 0,
        compress_threshold =&gt; 10_000,
    );</code></pre><h2>DESCRIPTION</h2>
<p>A CHI driver that uses Cache::Memcached::libmemcached to store data in the specified memcached server(s). From the perspective of the CHI API, the feature set is nearly identical to CHI::Driver::Memcached.</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz</p> <h2>SEE ALSO</h2>
<p>CHI, Cache::Memcached::libmemcached, CHI::Driver::Memcached, CHI::Driver::Memcached::Fast</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2007 Jonathan Swartz.</p>
<p>CHI::Driver::Memcached is provided &quot;as is&quot; and without any express or implied warranties, including, without limitation, the implied warranties of merchantibility and fitness for a particular purpose.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
