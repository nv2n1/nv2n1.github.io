---
title: "Cache::Cache(3)"
name: "cache-cache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-cache/"
description: "Cache::Cache – the Cache interface."
---

<p>Cache::Cache -- the Cache interface.</p> <h2>DESCRIPTION</h2>
<p>The Cache modules are designed to assist a developer in persisting data for a specified period of time. Often these modules are used in web applications to store data locally to save repeated and redundant expensive calls to remote machines or databases. People have also been known to use Cache::Cache for its straightforward interface in sharing data between runs of an application or invocations of a CGI-style script or simply as an easy to use abstraction of the filesystem or shared memory.</p>
<p>The Cache::Cache interface is implemented by classes that support the get, set, remove, size, purge, and clear instance methods and their corresponding static methods for persisting data across method calls.</p> <h2>CACHE::CACHE VERSUS CHI</h2>
<p>Cache::Cache is in wide use and very stable, but has not changed in years and is no longer actively developed.</p>
<p>CHI is the successor to Cache::Cache. It adheres to the basic Cache::Cache API but adds new features and drivers (e.g. FastMmap and Memcached), improves performance, and addresses limitations in the Cache::Cache implementation. The authors recommend the use of CHI going forward.</p>
<p>Questions about Cache::Cache and CHI may be directed to the perl-cache mailing list at http://groups.google.com/group/perl-cache-discuss.</p> <h2>USAGE</h2>
<p>First, choose the best type of cache implementation for your needs. The simplest cache is the MemoryCache, which is suitable for applications that are serving multiple sequential requests, and wish to avoid making redundant expensive queries, such as an Apache/mod_perl application talking to a database. If you wish to share that data between processes, then perhaps the SharedMemoryCache is appropriate, although its behavior is tightly bound to the underlying IPC mechanism, which varies from system to system, and is unsuitable for large objects or large numbers of objects. When the SharedMemoryCache is not acceptable, then FileCache offers all of the same functionality with similar performance metrics, and it is not limited in terms of the number of objects or their size. If you wish to maintain a strict limit on the size of a file system based cache, then the SizeAwareFileCache is the way to go. Similarly, the SizeAwareMemoryCache and the SizeAwareSharedMemoryCache add size management functionality to the MemoryCache and SharedMemoryCache classes respectively.</p>
<p>Using a cache is simple. Here is some sample code for instantiating and using a file system based cache.</p>

<pre>  use Cache::FileCache;
  my $cache = new Cache::FileCache( );
  my $customer = $cache-&gt;get( $name );
  if ( not defined $customer )
  {
    $customer = get_customer_from_db( $name );
    $cache-&gt;set( $name, $customer, &quot;10 minutes&quot; );
  }
  return $customer;
</pre> <h2>CONSTANTS</h2>
<dl> 
<dt><i></i><i>$EXPIRES_NEVER</i><i></i></dt> 
<dd>The item being set in the cache will never expire.</dd> 
<dt><i></i><i>$EXPIRES_NOW</i><i></i></dt> 
<dd>The item being set in the cache will expire immediately.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>Clear( )</b></dt> 
<dd>Remove all objects from all caches of this type.</dd> 
<dt><b>Purge( )</b></dt> 
<dd>Remove all objects that have expired from all caches of this type.</dd> 
<dt><b>Size( )</b></dt> 
<dd>Returns the total size of all objects in all caches of this type.</dd> 
<dt><b>new( </b><b>$options_hash_ref</b><b> )</b></dt> 
<dd>Construct a new instance of a Cache::Cache. <i></i><i>$options_hash_ref</i><i></i> is a reference to a hash containing configuration options; see the section OPTIONS below.</dd> 
<dt><b>clear( )</b></dt> 
<dd>Remove all objects from the namespace associated with this cache instance.</dd> 
<dt><b>get( </b><b>$key</b><b> )</b></dt> 
<dd>Returns the data associated with <i></i><i>$key</i><i></i>.</dd> 
<dt><b>get_object( </b><b>$key</b><b> )</b></dt> 
<dd>Returns the underlying Cache::Object object used to store the cached data associated with <i></i><i>$key</i><i></i>. This will not trigger a removal of the cached object even if the object has expired.</dd> 
<dt><b>purge( )</b></dt> 
<dd>Remove all objects that have expired from the namespace associated with this cache instance.</dd> 
<dt><b>remove( </b><b>$key</b><b> )</b></dt> 
<dd>Delete the data associated with the <i></i><i>$key</i><i></i> from the cache.</dd> 
<dt><b>set( </b><b>$key</b><b>, </b><b>$data</b><b>, [$expires_in] )</b></dt> 
<dd>Associates <i></i><i>$data</i><i></i> with <i></i><i>$key</i><i></i> in the cache. <i></i><i>$expires_in</i><i></i> indicates the time in seconds until this data should be erased, or the constant $EXPIRES_NOW, or the constant $EXPIRES_NEVER. Defaults to $EXPIRES_NEVER. This variable can also be in the extended format of &quot;[number] [unit]&quot;, e.g., &quot;10 minutes&quot;. The valid units are s, second, seconds, sec, m, minute, minutes, min, h, hour, hours, d, day, days, w, week, weeks, M, month, months, y, year, and years. Additionally, $EXPIRES_NOW can be represented as &quot;now&quot; and $EXPIRES_NEVER can be represented as &quot;never&quot;.</dd> 
<dt><b>set_object( </b><b>$key</b><b>, </b><b>$object</b><b> )</b></dt> 
<dd>Associates <i></i><i>$key</i><i></i> with Cache::Object <i></i><i>$object</i><i></i>. Using set_object (as opposed to set) does not trigger an automatic removal of expired objects.</dd> 
<dt><b>size( )</b></dt> 
<dd>Returns the total size of all objects in the namespace associated with this cache instance.</dd> 
<dt><b>get_namespaces( )</b></dt> 
<dd>Returns all the namespaces associated with this type of cache.</dd>
</dl> <h2>OPTIONS</h2>
<p>The options are set by passing in a reference to a hash containing any of the following keys:</p>
<dl> 
<dt><i>namespace</i></dt> 
<dd>The namespace associated with this cache. Defaults to &quot;Default&quot; if not explicitly set.</dd> 
<dt><i>default_expires_in</i></dt> 
<dd>The default expiration time for objects place in the cache. Defaults to $EXPIRES_NEVER if not explicitly set.</dd> 
<dt><i>auto_purge_interval</i></dt> 
<dd>Sets the auto purge interval. If this option is set to a particular time ( in the same format as the expires_in ), then the purge( ) routine will be called during the first set after the interval expires. The interval will then be reset.</dd> 
<dt><i>auto_purge_on_set</i></dt> 
<dd>If this option is true, then the auto purge interval routine will be checked on every set.</dd> 
<dt><i>auto_purge_on_get</i></dt> 
<dd>If this option is true, then the auto purge interval routine will be checked on every get.</dd>
</dl> <h2>PROPERTIES</h2>
<dl> 
<dt><b>(get|set)_namespace( )</b></dt> 
<dd>The namespace of this cache instance</dd> 
<dt><b>get_default_expires_in( )</b></dt> 
<dd>The default expiration time for objects placed in this cache instance</dd> 
<dt><b>get_keys( )</b></dt> 
<dd>The list of keys specifying objects in the namespace associated with this cache instance</dd> 
<dt><b>get_identifiers( )</b></dt> 
<dd>This method has been deprecated in favor of <b>get_keys( )</b>.</dd> 
<dt><b>(get|set)_auto_purge_interval( )</b></dt> 
<dd>Accesses the auto purge interval. If this option is set to a particular time ( in the same format as the expires_in ), then the purge( ) routine will be called during the first get after the interval expires. The interval will then be reset.</dd> 
<dt><b>(get|set)_auto_purge_on_set( )</b></dt> 
<dd>If this property is true, then the auto purge interval routine will be checked on every set.</dd> 
<dt><b>(get|set)_auto_purge_on_get( )</b></dt> 
<dd>If this property is true, then the auto purge interval routine will be checked on every get.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CHI - the successor to Cache::Cache</p>
<p>Cache::Object, Cache::MemoryCache, Cache::FileCache, Cache::SharedMemoryCache, and Cache::SizeAwareFileCache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
