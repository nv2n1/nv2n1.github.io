---
title: "Tie::Cache::LRU::Virtual(3)"
name: "tie-cache-lru-virtual"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-cache-lru-virtual/"
description: "Tie::Cache::LRU::Virtual – Virtual base class for Tie::Cache::LRU::*"
---

<p>Tie::Cache::LRU::Virtual – Virtual base class for Tie::Cache::LRU::*</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Tie::Cache::LRU;
  use base qw(Tie::Cache::LRU::Virtual);
  ...override and define key methods...</code></pre><h2>DESCRIPTION</h2>
<p>This is a pure virtual base class defining the public methods of Tie::Cache::LRU. It is intended that you will subclass off of it and fill in the missing/incomplete methods.</p>
<p>You must implement the entire hash interface.</p>

<pre>    TIEHASH
    CLEAR
    FETCH
    STORE
    EXISTS
    DELETE
    FIRSTKEY
    NEXTKEY
</pre>
<p>And the object interface</p>

<pre>    curr_size
    max_size
</pre>
<p>As well as DESTROY if necessary.</p>
<p>I'm usually not taken to such heights of OO formality, but in this case a virtual class seemed in order.</p> <h2>USAGE</h2>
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
    </pre> <p>This ties a cache to %cache which will hold a maximum of $cache_size keys. If $cache_size is not given it uses a default value, Tie::Cache::LRU::DEFAULT_MAX_SIZE.</p> <p>If the size is set to 0, the cache is effectively turned off. This is useful for &quot;removing&quot; the cache from a program without having to make deep alterations to the program itself, or for checking performance differences with and without a cache.</p> <p>All of the expected hash operations (exists, delete, slices, etc...) work on the %cache.</p> </dd>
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
</dl> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Tie::Cache::LRU, Tie::Cache::LRU::LinkedList, Tie::Cache::LRU::Array, Tie::Cache</p>
