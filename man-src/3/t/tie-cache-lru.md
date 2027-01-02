---
title: "Tie::Cache::LRU(3)"
name: "tie-cache-lru"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-cache-lru/"
description: "Tie::Cache::LRU – A Least-Recently Used cache"
---

<p>Tie::Cache::LRU – A Least-Recently Used cache</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tie::Cache::LRU;
    tie %cache, 'Tie::Cache::LRU', 500;
    tie %cache, 'Tie::Cache::LRU', '400k'; #UNIMPLEMENTED
    # Use like a normal hash.
    $cache_obj = tied %cache;
    $current_size = $cache_obj-&gt;curr_size;
    $max_size = $cache_obj-&gt;max_size;
    $cache_obj-&gt;max_size($new_size);</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE</b> There are no plans to update this module. Please consider using CHI or other caching framework.</p>
<p>This is an implementation of a least-recently used (LRU) cache keeping the cache in RAM.</p>
<p>A LRU cache is similar to the kind of cache used by a web browser. New items are placed into the top of the cache. When the cache grows past its size limit, it throws away items off the bottom. The trick is that whenever an item is -accessed-, it is pulled back to the top. The end result of all this is that items which are frequently accessed tend to stay in the cache.</p> <h2>USAGE</h2>
<p>The cache is extremely simple, is just holds a simple scalar. If you want to cache an object, just place it into the cache:</p>

<pre>    $cache{$obj-&gt;id} = $obj;
</pre>
<p>This doesn't make a copy of the object, it just holds a reference to it. (Note: This means that your object's destructor will not be called until it has fallen out of the cache (and all other references to it have disappeared, of course)!)</p>
<p>If you want to cache an array, place a reference to it in the cache:</p>

<pre>    $cache{$some_id} = \@array;
</pre>
<p>Or, if you're worried about the consequences of tossing around references and want to cache a copy instead, you can do something like this:</p>

<pre>    $cache{$some_id} = [@array];
</pre> <h3>Tied Interface</h3>
<dl> 
<dt><b>tie</b></dt> 
<dd> <pre>    tie %cache, 'Tie::Cache::LRU';
    tie %cache, 'Tie::Cache::LRU', $cache_size;
    </pre> <p>This ties a cache to %cache which will hold a maximum of $cache_size keys. If $cache_size is not given it uses a default value, Tie::Cache::LRU-&gt;DEFAULT_MAX_SIZE.</p> <p>If the size is set to 0, the cache is effectively turned off. This is useful for &quot;removing&quot; the cache from a program without having to make deep alterations to the program itself, or for checking performance differences with and without a cache.</p> <p>All of the expected hash operations (exists, delete, slices, etc...) work on the %cache.</p> </dd>
</dl> <h3>Object Interface</h3>
<p>There's a few things you just can't do through the tied interface. To do them, you need to get at the underlying object, which you do with <b>tied()</b>.</p>

<pre>    $cache_obj = tied %cache;
</pre>
<p>And then you can call a few methods on that object:</p>
<dl> 
<dt><b>max_size</b></dt> 
<dd> <pre>  $cache_obj-&gt;max_size($size);
  $size = $cache_obj-&gt;max_size;
    </pre> <p>An accessor to alter the maximum size of the cache on the fly.</p> <p>If <b>max_size()</b> is reset, and it is lower than the current size, the cache is immediately truncated.</p> <p>The size must be an integer greater than or equal to 0.</p> </dd> 
<dt><b>curr_size</b></dt> 
<dd> <pre>  $size = $cache_obj-&gt;curr_size;
    </pre> <p>Returns the current number of items in the cache.</p> </dd>
</dl> <h2>NOTES</h2>
<p>This is just a thin subclass of Tie::Cache::LRU::Array.</p> <h2>TODO</h2>
<p>Should eventually allow the cache to be in shared memory.</p>
<p>Max size by memory use unimplemented.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2015 by Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5 itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;.</p> <h2>SEE ALSO</h2>
<p>CHI for a more modern cache implementation.</p>
<p>Tie::Cache::LRU::Array, Tie::Cache::LRU::LinkedList, Tie::Cache::LRU::Virtual, Tie::Cache</p>
