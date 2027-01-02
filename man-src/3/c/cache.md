---
title: "Cache(3)"
name: "cache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache/"
description: "Cache – the Cache interface"
---

<p>Cache – the Cache interface</p> <h2>DESCRIPTION</h2>
<p>The Cache modules are designed to assist a developer in persisting data for a specified period of time. Often these modules are used in web applications to store data locally to save repeated and redundant expensive calls to remote machines or databases.</p>
<p>The Cache interface is implemented by derived classes that store cached data in different manners (such as files on a filesystem, or in memory).</p> <h2>USAGE</h2>
<p>To use the Cache system, a cache implementation must be chosen to suit your needs. The most common is Cache::File, which is suitable for sharing data between multiple invocations and even between concurrent processes.</p>
<p>Using a cache is simple. Here is some very simple sample code for instantiating and using a file system based cache.</p>

<pre>  use Cache::File;
  my $cache = Cache::File-&gt;new( cache_root =&gt; '/tmp/cacheroot' );
  my $customer = $cache-&gt;get( $name );
  unless ($customer) {
      $customer = get_customer_from_db( $name );
      $cache-&gt;set( $name, $customer, '10 minutes' );
  }
  return $customer;
</pre>
<p>Of course, far more powerful methods are available for accessing cached data. Also see the TIE INTERFACE below.</p> <h2>METHODS</h2>
<dl> 
<dt>my $cache_entry = $c-&gt;entry( $key )</dt> 
<dd>Return a 'Cache::Entry' object for the given key. This object can then be used to manipulate the cache entry in various ways. The key can be any scalar string that will uniquely identify an entry in the cache.</dd> 
<dt>$c-&gt;<b>purge()</b></dt> 
<dd>Remove all expired data from the cache.</dd> 
<dt>$c-&gt;<b>clear()</b></dt> 
<dd>Remove all entries from the cache - regardless of their expiry time.</dd> 
<dt>my $num = $c-&gt;<b>count()</b></dt> 
<dd>Returns the number of entries in the cache.</dd> 
<dt>my $size = $c-&gt;<b>size()</b></dt> 
<dd>Returns the size (in bytes) of the cache.</dd>
</dl> <h2>PROPERTIES</h2>
<p>When a cache is constructed these properties can be supplied as options to the <b>new()</b> method.</p>
<dl> 
<dt>default_expires</dt> 
<dd>The current default expiry time for new entries into the cache. This property can also be reset at any time.  <pre> my $time = $c-&gt;default_expires();
 $c-&gt;set_default_expires( $expiry );
    </pre> </dd> 
<dt>removal_strategy</dt> 
<dd>The removal strategy object for the cache. This is used to remove object from the cache in order to maintain the cache size limit. <p>When setting the removal strategy in <b>new()</b>, the name of a strategy package or a blessed strategy object reference should be provided (in the former case an object is constructed by calling the <b>new()</b> method of the named package).</p> <p>The strategies 'Cache::RemovalStrategy::LRU' and 'Cache::RemovalStrategy::FIFO' are available by default.</p>  <pre> my $strategy = $c-&gt;removal_strategy();
    </pre> </dd> 
<dt>size_limit</dt> 
<dd>The size limit for the cache.  <pre> my $limit = $c-&gt;size_limit();
    </pre> </dd> 
<dt>load_callback</dt> 
<dd>The load callback for the cache. This may be set to a function that will get called anytime a 'get' is issued for data that does not exist in the cache.  <pre> my $limit = $c-&gt;load_callback();
 $c-&gt;set_load_callback($callback_func);
    </pre> </dd> 
<dt>validate_callback</dt> 
<dd>The validate callback for the cache. This may be set to a function that will get called anytime a 'get' is issued for data that does not exist in the cache.  <pre> my $limit = $c-&gt;validate_callback();
 $c-&gt;set_validate_callback($callback_func);
    </pre> </dd>
</dl> <h2>SHORTCUT METHODS</h2>
<p>These methods all have counterparts in the Cache::Entry package, but are provided here as shortcuts. They all default to just wrappers that do '$c-&gt;entry($key)-&gt;<b>method_name()</b>'. For documentation, please refer to Cache::Entry.</p>
<dl> 
<dt>my $bool = $c-&gt;exists( $key )</dt> 
 
<dt>$c-&gt;set( $key, $data, [ $expiry ] )</dt> 
 
<dt>my $data = $c-&gt;get( $key )</dt> 
 
<dt>my $data = $c-&gt;size( $key )</dt> 
 
<dt>$c-&gt;remove( $key )</dt> 
 
<dt>$c-&gt;expiry( $key )</dt> 
 
<dt>$c-&gt;set_expiry( $key, $time )</dt> 
 
<dt>$c-&gt;handle( $key, [$mode, [$expiry] ] )</dt> 
 
<dt>$c-&gt;validity( $key )</dt> 
 
<dt>$c-&gt;set_validity( $key, $data )</dt> 
 
<dt>$c-&gt;freeze( $key, $data, [ $expiry ] )</dt> 
 
<dt>$c-&gt;thaw( $key )</dt> 

</dl> <h2>TIE INTERFACE</h2>
<pre>  tie %hash, 'Cache::File', { cache_root =&gt; $tempdir };
  $hash{'key'} = 'some data';
  $data = $hash{'key'};
</pre>
<p>The Cache classes can be used via the tie interface, as shown in the synopsis. This allows the cache to be accessed via a hash. All the standard methods for accessing the hash are supported , with the exception of the 'keys' or 'each' call.</p>
<p>The tie interface is especially useful with the load_callback to automatically populate the hash.</p> <h2>REMOVAL STRATEGY METHODS</h2>
<p>These methods are only for use internally (by concrete Cache implementations).</p>
<p>These methods define the interface by which the removal strategy object can manipulate the cache (the Cache is the 'context' of the strategy). By default, methods need to be provided to remove the oldest or stalest objects in the cache - thus allowing support for the default FIFO and LRU removal strategies. All derived Cache implementations should support these methods and may also introduce additional methods (and additional removal strategies to match).</p>
<dl> 
<dt>my $size = $c-&gt;<b>remove_oldest()</b></dt> 
<dd>Removes the oldest entry in the cache and returns its size.</dd> 
<dt>my $size = $c-&gt;<b>remove_stalest()</b></dt> 
<dd>Removes the 'stalest' (least used) object in the cache and returns its size.</dd> 
<dt>$c-&gt;check_size( $size )</dt> 
<dd>This method isn't actually part of the strategy interface, nor does it need to be defined by Cache implementations. Instead it should be called by implementations whenever the size of the cache increases. It will take care of checking the size limit and invoking the removal strategy if required. The size argument should be the new size of the cache.</dd>
</dl> <h2>UTILITY METHODS</h2>
<p>These methods are only for use internally (by concrete Cache implementations).</p>
<dl> 
<dt>my $time = Cache::Canonicalize_Expiration_Time($timespec)</dt> 
<dd>Converts a timespec as described for <b>Cache::Entry::set_expiry()</b> into a unix time.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::Entry, Cache::File, Cache::RemovalStrategy</p> <h2>DIFFERENCES FROM CACHE::CACHE</h2>
<p>The Cache modules are a total redesign and reimplementation of Cache::Cache and thus not directly compatible. It would be, however, quite possible to write a wrapper module that provides an identical interface to Cache::Cache.</p>
<p>The semantics of use are very similar to Cache::Cache, with the following exceptions:</p>
<dl> 
<dt>The get/set methods DO NOT serialize complex data types. Use freeze/thaw instead (but read the notes in Cache::Entry).</dt> 
 
<dt>The get_object / set_object methods are not available, but have been superseded by the more flexible entry method and Cache::Entry class.</dt> 
 
<dt>There is no concept of 'namespace' in the basic cache interface, although implementations (eg. Cache::Memory) may choose to provide them. For instance, File::Cache does not provide this - but different namespaces can be created by varying cache_root.</dt> 
 
<dt>In the current Cache implementations purging is done automatically - there is no need to explicitly enable auto purge on get/set. The purging algorithm is no longer implemented in the base Cache class, but is left up to the implementations and may thus be implemented in the most efficient way for the storage medium.</dt> 
 
<dt>Cache::SharedMemory is not yet available.</dt> 
 
<dt>Cache::File no longer supports separate masks for entries and directories. It is not a very secure configuration and presents numerous issues for cache consistency and is hence deprecated. There is still some work to be done to ensure cache consistency between accesses by different users.</dt> 

</dl> <h2>AUTHOR</h2>
<pre> Chris Leishman &lt;chris@leishman.org&gt;
 Based on work by DeWitt Clinton &lt;dewitt@unto.net&gt;
</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2003-2006 Chris Leishman.  All Rights Reserved.
</pre>
<p>This module is distributed on an &quot;AS IS&quot; basis, WITHOUT WARRANTY OF ANY KIND, either expressed or implied. This program is free software; you can redistribute or modify it under the same terms as Perl itself.</p>
<p>$Id: Cache.pm,v 1.7 2006/01/31 15:23:58 caleishm Exp $</p>
