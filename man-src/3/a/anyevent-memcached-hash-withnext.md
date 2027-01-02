---
title: "AnyEvent::Memcached::Hash::WithNext(3)"
name: "anyevent-memcached-hash-withnext"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-memcached-hash-withnext/"
description: "AnyEvent::Memcached::Hash::WithNext – Hashing algorythm for AE::Memcached"
---

<p>AnyEvent::Memcached::Hash::WithNext – Hashing algorythm for AE::Memcached</p> <h2>SYNOPSIS</h2>
<pre><code>    my $memd = AnyEvent::Memcached-&gt;new(
        servers =&gt; [ "10.0.0.15:10001", "10.0.0.15:10002", "10.0.0.15:10003" ],
        # ...
        hasher  =&gt; 'AnyEvent::Memcached::Hash::WithNext',
    );
    $memd-&gt;set(key =&gt; "val", ...) # will put key on 2 servers</code></pre><h2>DESCRIPTION</h2>
<p>Uses the same hashing, as default, but always put key to server, next after chosen. Result is twice-replicated data. Useful for usage with memcachdb</p> <h2>AUTHOR</h2>
<p>Mons Anderson, &quot;&lt;mons at cpan.org&gt;&quot;</p>
