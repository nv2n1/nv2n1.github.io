---
title: "Cache::Ref::Null(3)"
name: "cache-ref-null"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-ref-null/"
description: "Cache::Ref::Null – Caches nothing"
---

<p>Cache::Ref::Null – Caches nothing</p> <h2>SYNOPSIS</h2>
<pre><code>    # useful for comparing the effect of a cache compared to no
    # caching without code changes:
    my $c = Cache::Profile::Compare-&gt;new(
        caches =&gt; [
            Cache::Ref::Foo-&gt;new( ... ),
            Cache::Ref-&gt;Null-&gt;new,
        ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>This cache implementation will cache nothing.</p>
<p>This is primarily intended for testing or comparing runtime without a cache against runtime with a cache.</p>
<p>It's like Cache::Null but supports the additional methods in Cache::Ref.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
