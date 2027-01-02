---
title: "Cache::LRU(3)"
name: "cache-lru"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-lru/"
description: "Cache::LRU – a simple, fast implementation of LRU cache in pure perl"
---

<p>Cache::LRU – a simple, fast implementation of LRU cache in pure perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use Cache::LRU;
    my $cache = Cache::LRU-&gt;new(
        size =&gt; $max_num_of_entries,
    );
    $cache-&gt;set($key =&gt; $value);
    $value = $cache-&gt;get($key);
    $removed_value = $cache-&gt;remove($key);</code></pre><h2>DESCRIPTION</h2>
<p>Cache::LRU is a simple, fast implementation of an in-memory LRU cache in pure perl.</p> <h2>FUNCTIONS</h2> <h3>Cache::LRU-&gt;new(size =&gt; $max_num_of_entries)</h3>
<p>Creates a new cache object. Takes a hash as the only argument. The only parameter currently recognized is the &quot;size&quot; parameter that specifies the maximum number of entries to be stored within the cache object.</p> <h3>$cache-&gt;get($key)</h3>
<p>Returns the cached object if exists, or undef otherwise.</p> <h3>$cache-&gt;set($key =&gt; $value)</h3>
<p>Stores the given key-value pair.</p> <h3>$cache-&gt;remove($key)</h3>
<p>Removes data associated to the given key and returns the old value, if any.</p> <h3>$cache-&gt;clear($key)</h3>
<p>Removes all entries from the cache.</p> <h2>AUTHOR</h2>
<p>Kazuho Oku</p> <h2>SEE ALSO</h2>
<p>Cache</p>
<p>Cache::Ref</p>
<p>Tie::Cache::LRU</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
