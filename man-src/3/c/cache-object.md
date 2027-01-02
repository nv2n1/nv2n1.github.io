---
title: "Cache::Object(3)"
name: "cache-object"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-object/"
description: "Cache::Object – the data stored in a Cache."
---

<p>Cache::Object -- the data stored in a Cache.</p> <h2>DESCRIPTION</h2>
<p>Object is used by classes implementing the Cache interface as an object oriented wrapper around the data. End users will not normally use Object directly, but it can be retrieved via the get_object method on the Cache::Cache interface.</p> <h2>SYNOPSIS</h2>
<pre><code> use Cache::Object;
 my $object = new Cache::Object( );
 $object-&gt;set_key( $key );
 $object-&gt;set_data( $data );
 $object-&gt;set_expires_at( $expires_at );
 $object-&gt;set_created_at( $created_at );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new( )</b></dt> 
<dd>Construct a new Cache::Object.</dd>
</dl> <h2>PROPERTIES</h2>
<dl> 
<dt><b>(get|set)_accessed_at</b></dt> 
<dd>The time at which the object was last accessed. Various cache implementations will use the accessed_at property to store information for LRU algorithms. There is no guarantee that all caches will update this field, however.</dd> 
<dt><b>(get|set)_created_at</b></dt> 
<dd>The time at which the object was created.</dd> 
<dt><b>(get|set)_data</b></dt> 
<dd>A scalar containing or a reference pointing to the data to be stored.</dd> 
<dt><b>(get|set)_expires_at</b></dt> 
<dd>The time at which the object should expire from the cache.</dd> 
<dt><b>(get|set)_key</b></dt> 
<dd>The key under which the object was stored.</dd> 
<dt><b>(get|set)_size</b></dt> 
<dd>The size of the frozen version of this object</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::Cache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
