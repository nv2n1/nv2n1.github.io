---
title: "Cache::Ref::LIFO(3)"
name: "cache-ref-lifo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-ref-lifo/"
description: "Cache::Ref::LIFO – Saves entries until full, discarding subsequent sets."
---

<p>Cache::Ref::LIFO – Saves entries until full, discarding subsequent sets.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = Cache::Ref::LIFO-&gt;new( size =&gt; $n );
    $c-&gt;set( foo =&gt; 42 );
    $c-&gt;get("foo");</code></pre><h2>DESCRIPTION</h2>
<p>This is a very naive cache algorithm, it saves cache sets until the cache is full, at which point all additional saves which aren't a value update are discarded immediately.</p>
<p>For very predictable workflows this is potentially a good fit, provided the MFU is used early on.</p>
<p>The advantages is that the code is very simple as a result.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
