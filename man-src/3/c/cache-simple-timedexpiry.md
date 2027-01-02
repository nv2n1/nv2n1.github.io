---
title: "Cache::Simple::TimedExpiry(3)"
name: "cache-simple-timedexpiry"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-simple-timedexpiry/"
description: "Cache::Simple::TimedExpiry – simple, time-expiring cache"
---

<p>Cache::Simple::TimedExpiry – simple, time-expiring cache</p> <h3>EXAMPLE</h3>
<pre> package main; 
 use strict; 
 use warnings;
 $,=' '; $|++;
 use Cache::Simple::TimedExpiry;
 my $h =  Cache::Simple::TimedExpiry-&gt;new;
 $h-&gt;set( DieQuick =&gt; &quot;No duration!&quot;, 0); 
 print $h-&gt;elements;
 do { $h-&gt;set($_,&quot;Value of $_&quot;, 1); sleep 2;} 
    for qw(Have a nice day you little monkey); 
 print $h-&gt;elements; $h-&gt;dump; sleep 4; print $h-&gt;elements; $h-&gt;dump;
 print time;
</pre> <h3>new</h3>
<p>Set up a new cache object</p> <h3>expire_after SECONDS</h3>
<p>Set the cache's expiry policy to expire entries after SECONDS seconds. Setting this changes the expiry policy for pre-existing cache entries and for new ones.</p> <h3>has_key KEY</h3>
<p>Return true if the cache has an entry with the key KEY</p> <h3>fetch KEY</h3>
<p>Return the cache entry with key KEY. Returns undef if there is no such entry</p>
<p>(Can also be called as get)</p> <h3>store KEY VALUE</h3>
<p>Store VALUE in the cache with accessor KEY. Expire it from the cache at or after EXPIRYTIME.</p>
<p>(Can also be called as set)</p> <h2>AUTHOR</h2>
<p>Jesse Vincent &lt;jesse@bestpractical.com&gt; Some of the heavy lifting was designed by Robert Spier &lt;rspier@pobox.com&gt;</p>
<p>Copyright 2004 Jesse Vincent &lt;jesse@bestpractical.com&gt;</p>
