---
title: "Data::ObjectDriver::Driver::BaseCache(3)"
name: "data-objectdriver-driver-basecache"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-driver-basecache/"
description: "Data::ObjectDriver::Driver::BaseCache – parent class for caching object drivers"
---

<p>Data::ObjectDriver::Driver::BaseCache – parent class for caching object drivers</p>  <h2>DESCRIPTION</h2>
<p>Data::ObjectDriver::Driver::BaseCache provides behavior utilized for all caching object drivers for use with Data::ObjectDriver. That behavior is looking up requested objects in a cache, and falling back to another Data::ObjectDriver for a cache miss.</p> <h2>USAGE</h2>
<p>Drivers based on Data::ObjectDriver::Driver::BaseCache support all standard operations for Data::ObjectDriver object drivers (lookup, search, update, insert, replace, remove, and fetch_data). BaseCache-derived drivers also support:</p> <h3>&quot;Data::ObjectDriver::Driver::BaseCache-&gt;new( %params )&quot;</h3>
<p>Creates a new instance of a BaseCache driver. Required members of %params are:</p>
<ul> <li>&quot;cache&quot; <p>The object with which to interface with the external cache. For example, for the &quot;Memcached&quot; caching object driver, the value of the &quot;cache&quot; member should be a &quot;Cache::Memcached&quot; object.</p> </li> <li>&quot;fallback&quot; <p>The &quot;Data::ObjectDriver&quot; object driver to which to fall back when the cache does not yet contain a requested object. The &quot;fallback&quot; member is also the object driver to which updates and inserts are passed.</p> </li>
</ul> <h3>&quot;$driver-&gt;cache_key($class, $primary_key)&quot;</h3>
<p>Returns the cache key for an object of the given class with the given primary key. The cache key is used with the external cache to identify an object.</p>
<p>In BaseCache's implementation, the key is the class name and all the column names of the primary key concatenated, separated by single colons.</p> <h3>&quot;$driver-&gt;get_multi_from_cache(@cache_keys)&quot;</h3>
<p>Returns the objects corresponding to the given cache keys, as represented in the external cache.</p> <h3>&quot;Data::ObjectDriver::Driver::BaseClass-&gt;Disabled([ $value ])&quot;</h3>
<p>Returns whether caches of the given class are disabled, first updating the disabled state of drivers of the given class to $value, if given. When a caching driver is disabled, all operations are automatically passed through to the fallback object driver.</p>
<p>Note that, if you disable and re-enable a caching driver, some of the cached data may be invalid due to updates that were performed while the driver was disabled not being reflected in the external cache.</p> <h2>SUBCLASSING</h2>
<p>When creating a caching driver from &quot;BaseCache&quot;, the behavior for interaction with the external cache (through the &quot;cache&quot; member of the constructor) must be defined by implementing these methods:</p> <h3>&quot;$driver-&gt;add_to_cache($cache_key, $obj_repr)&quot;</h3>
<p>Sets the cache entry for $cache_key to the given object representation. This method is used when the corresponding object is being saved to the database for the first time.</p> <h3>&quot;$driver-&gt;update_cache($cache_key, $obj_repr)&quot;</h3>
<p>Sets the cache entry for $cache_key to the given object representation. This method is used when the corresponding object already exists in the database and is being saved.</p> <h3>&quot;$driver-&gt;remove_from_cache($cache_key)&quot;</h3>
<p>Clears the given cache entry. This method is used when the corresponding object is being deleted from the database.</p> <h3>&quot;$driver-&gt;get_from_cache($cache_key)&quot;</h3>
<p>Returns the object corresponding to the given cache key, as it exists in the external cache.</p> <h3>&quot;$driver-&gt;inflate($class, $obj_repr)&quot;</h3>
<p>Returns an instance of $class containing the data in the representation $obj_repr, as returned from the &quot;get_from_cache&quot; method.</p>
<p>In BaseCache's implementation, no operation is performed. &quot;get_from_cache&quot; should itself return the appropriate instances of &quot;Data::ObjectDriver::BaseObject&quot;.</p> <h3>&quot;$driver-&gt;deflate($obj)&quot;</h3>
<p>Returns a representation of the given &quot;Data::ObjectDriver::BaseObject&quot; instance, suitable for passing to the &quot;add_to_cache&quot; and &quot;update_cache&quot; methods.</p>
<p>In BaseCache's implementation, no operation is performed. &quot;add_to_cache&quot; and &quot;update_cache&quot; should themselves accept &quot;Data::ObjectDriver::BaseObject&quot; instances.</p> <h2>LICENSE</h2>
<p><i>Data::ObjectDriver</i> is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>Data::ObjectDriver</i> is Copyright 2005-2006 Six Apart, cpan@sixapart.com. All rights reserved.</p>
