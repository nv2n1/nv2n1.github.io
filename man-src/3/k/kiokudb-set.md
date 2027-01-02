---
title: "KiokuDB::Set(3)"
name: "kiokudb-set"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-set/"
description: "KiokuDB::Set – Set::Object wrapper for KiokuDB with lazy loading."
---

<p>KiokuDB::Set – Set::Object wrapper for KiokuDB with lazy loading.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    use KiokuDB::Util qw(set);
    my $set = set(); # KiokuDB::Set::Transient
    $set-&gt;insert($object);
    warn $set-&gt;size;
    my $id = $dir-&gt;store( $set );</code></pre><h2>DESCRIPTION</h2>
<p>This role defines the API implemented by KiokuDB::Set::Transient, KiokuDB::Set::Deferred, and KiokuDB::Set::Loaded.</p>
<p>These three classes are modeled after Set::Object, but have implementation details specific to KiokuDB.</p> <h3>Transient Sets</h3>
<p>Transient sets are in memory, they are sets that have been constructed by the user for subsequent insertion into storage.</p>
<p>When you create a new set, this is what you should use.</p>
<p>KiokuDB::Util provides convenience functions (&quot;set&quot; in KiokuDB::Util and &quot;weak_set&quot; in KiokuDB::Util) to construct transient sets concisely.</p> <h3>Deferred Sets</h3>
<p>When a set is loaded from the backend, it is deferred by default. This means that the objects inside the set are not yet loaded, and will be fetched only as needed.</p>
<p>When set members are needed, the set is upgraded in place into a KiokuDB::Set::Loaded object.</p> <h3>Loaded Sets</h3>
<p>This is the result of vivifying the members of a deferred set, and is similar to transient sets in implementation.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
