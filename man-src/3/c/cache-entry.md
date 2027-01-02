---
title: "Cache::Entry(3)"
name: "cache-entry"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-entry/"
description: "Cache::Entry – interface for a cache entry"
---

<p>Cache::Entry – interface for a cache entry</p> <h2>SYNOPSIS</h2>
<pre><code>  my Cache::Entry $entry = $cache-&gt;entry( $key )
  my $data;
  if ($entry-&gt;exists()) {
      $data = $entry-&gt;get();
  }
  else {
      $data = get_some_data($key);
      $entry-&gt;set($data, '10 minutes');
  }</code></pre><h2>DESCRIPTION</h2>
<p>Objects derived from Cache::Entry represent an entry in a Cache. Methods are provided that act upon the data in the entry, and allow you to set things like the expiry time.</p>
<p>Users should not create instances of Cache::Entry directly, but instead use the entry($key) method of a Cache instance.</p> <h2>METHODS</h2>
<dl> 
<dt>my $cache = $e-&gt;<b>cache()</b></dt> 
<dd>Returns a reference to the cache object this entry is from.</dd> 
<dt>my $key = $e-&gt;<b>key()</b></dt> 
<dd>Returns the cache key this entry is associated with.</dd> 
<dt>my $bool = $e-&gt;<b>exists()</b></dt> 
<dd>Returns a boolean value (1 or 0) to indicate whether there is any data present in the cache for this entry.</dd> 
<dt>$e-&gt;set( $data, [ $expiry ] )</dt> 
<dd>Stores the data into the cache. The data must be a scalar (if you want to store more complex data types, see freeze and thaw below). <p>The expiry time may be provided as an optional 2nd argument and is in the same form as for 'set_expiry($time)'.</p> </dd> 
<dt>my $data = $e-&gt;<b>get()</b></dt> 
<dd>Returns the data from the cache, or undef if the entry doesn't exist.</dd> 
<dt>my $size = $e-&gt;<b>size()</b></dt> 
<dd>Returns the size of the entry data, or undef if the entry doesn't exist.</dd> 
<dt>$e-&gt;<b>remove()</b></dt> 
<dd>Clear the data for this entry from the cache.</dd> 
<dt>my $expiry = $e-&gt;<b>expiry()</b></dt> 
<dd>Returns the expiry time of the entry, in seconds since the epoch.</dd> 
<dt>$e-&gt;set_expiry( $time )</dt> 
<dd>Set the expiry time in seconds since the epoch, or alternatively using a string like '10 minutes'. Valid units are s, second, seconds, sec, m, minute, minutes, min, h, hour, hours, w, week, weeks, M, month, months, y, year and years. You can also specify an absolute time, such as '16 Nov 94 22:28:20' or any other time that Date::Parse can understand. Finally, the strings 'now' and 'never' may also be used.</dd> 
<dt>my $fh = $e-&gt;handle( [$mode, [$expiry] ] )</dt> 
<dd>Returns an IO::Handle by which data can be read, or written, to the cache. This is useful if you are caching a large amount of data - although it should be noted that only some cache implementations (such as Cache::File) provide an efficient mechanism for implementing this. <p>The optional mode argument can be any of the perl mode strings as used for the open function '&lt;', '+&lt;', '&gt;', '+&gt;', '&gt;&gt;' and '+&gt;&gt;'. Alternatively it can be the corresponding <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3) modes of 'r', 'r+', 'w', 'w+', 'a' and 'a+'. The default mode is '+&lt;' (or 'r+') indicating reading and writing.</p> <p>The second argument is used to set the expiry time for the entry if it doesn't exist already and the handle is opened for writing. It is also used to reset the expiry time if the entry is truncated by opening in the '&gt;' or '+&gt;' modes. If the expiry is not provided in these situations then the default expiry time for the cache is applied.</p> <p>Cache implementations will typically provide locking around cache entries, so that writers will have have an exclusive lock and readers a shared one. Thus the method <b>get()</b> (or obtaining another handle) should be avoided whilst a write handle is held. Using <b>set()</b> or <b>remove()</b>, however, should be supported. These clear the current entry and whilst they do not invalidate open handles, those handle will from then on refer to old data and any changes to the data will be discarded.</p> </dd>
</dl> <h2>STORING VALIDITY OBJECTS</h2>
<p>There are two additional set &amp; get methods that can be used to store a validity object that is associated with the data in question. Typically this is useful in conjunction with a validate_callback, and may be used to store a timestamp or similar to validate against. The validity data stored may be any complex data that can be serialized via Storable.</p>
<dl> 
<dt>$e-&gt;<b>validity()</b></dt> 
 
<dt>$e-&gt;set_validity( $data )</dt> 

</dl> <h2>STORING COMPLEX OBJECTS</h2>
<p>The set and get methods only allow for working with simple scalar types, but if you want to store more complex types they need to be serialized first. To assist with this, the freeze and thaw methods are provided. They are simple wrappers to get &amp; set that use Storable to do the serialization and de-serialization of the data.</p>
<p>Note, however, that you must be careful to ONLY use 'thaw' on data that was stored via 'freeze'. Otherwise the stored data wont actually be in Storable format and it will complain loudly.</p>
<dl> 
<dt>$e-&gt;freeze( $data, [ $expiry ] )</dt> 
<dd>Identical to 'set', except that data may be any complex data type that can be serialized via Storable.</dd> 
<dt>$e-&gt;<b>thaw()</b></dt> 
<dd>Identical to 'get', except that it will return a complex data type that was set via 'freeze'.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache, Cache::File</p> <h2>AUTHOR</h2>
<pre> Chris Leishman &lt;chris@leishman.org&gt;
 Based on work by DeWitt Clinton &lt;dewitt@unto.net&gt;
</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2003-2006 Chris Leishman.  All Rights Reserved.
</pre>
<p>This module is distributed on an &quot;AS IS&quot; basis, WITHOUT WARRANTY OF ANY KIND, either expressed or implied. This program is free software; you can redistribute or modify it under the same terms as Perl itself.</p>
<p>$Id: Entry.pm,v 1.8 2006/01/31 15:23:58 caleishm Exp $</p>
