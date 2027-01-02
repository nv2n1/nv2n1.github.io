---
title: "Cache::Memcached(3)"
name: "cache-memcached"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-memcached/"
description: "Cache::Memcached – client library for memcached (memory cache daemon)"
---

<p>Cache::Memcached – client library for memcached (memory cache daemon)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::Memcached;
  $memd = new Cache::Memcached {
    'servers' =&gt; [ "10.0.0.15:11211", "10.0.0.15:11212", "/var/sock/memcached",
                   "10.0.0.17:11211", [ "10.0.0.17:11211", 3 ] ],
    'debug' =&gt; 0,
    'compress_threshold' =&gt; 10_000,
  };
  $memd-&gt;set_servers($array_ref);
  $memd-&gt;set_compress_threshold(10_000);
  $memd-&gt;enable_compress(0);
  $memd-&gt;set("my_key", "Some value");
  $memd-&gt;set("object_key", { 'complex' =&gt; [ "object", 2, 4 ]});
  $val = $memd-&gt;get("my_key");
  $val = $memd-&gt;get("object_key");
  if ($val) { print $val-&gt;{'complex'}-&gt;[2]; }
  $memd-&gt;incr("key");
  $memd-&gt;decr("key");
  $memd-&gt;incr("key", 2);</code></pre><h2>DESCRIPTION</h2>
<p>This is the Perl API for memcached, a distributed memory cache daemon. More information is available at:</p>

<pre>  http://www.danga.com/memcached/
</pre> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Takes one parameter, a hashref of options. The most important key is &quot;servers&quot;, but that can also be set later with the &quot;set_servers&quot; method. The servers must be an arrayref of hosts, each of which is either a scalar of the form &quot;10.0.0.10:11211&quot; or an arrayref of the former and an integer weight value. (The default weight if unspecified is 1.) It's recommended that weight values be kept as low as possible, as this module currently allocates memory for bucket distribution proportional to the total host weights. <p>Use &quot;compress_threshold&quot; to set a compression threshold, in bytes. Values larger than this threshold will be compressed by &quot;set&quot; and decompressed by &quot;get&quot;.</p> <p>Use &quot;no_rehash&quot; to disable finding a new memcached server when one goes down. Your application may or may not need this, depending on your expirations and key usage.</p> <p>Use &quot;readonly&quot; to disable writes to backend memcached servers. Only get and get_multi will work. This is useful in bizarre debug and profiling cases only.</p> <p>Use &quot;namespace&quot; to prefix all keys with the provided namespace value. That is, if you set namespace to &quot;app1:&quot; and later do a set of &quot;foo&quot; to &quot;bar&quot;, memcached is actually seeing you set &quot;app1:foo&quot; to &quot;bar&quot;.</p> <p>Use &quot;connect_timeout&quot; and &quot;select_timeout&quot; to set connection and polling timeouts. The &quot;connect_timeout&quot; defaults to .25 second, and the &quot;select_timeout&quot; defaults to 1 second.</p> <p>The other useful key is &quot;debug&quot;, which when set to true will produce diagnostics on STDERR.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;set_servers&quot;</dt> 
<dd>Sets the server list this module distributes key gets and sets between. The format is an arrayref of identical form as described in the &quot;new&quot; constructor.</dd> 
<dt>&quot;set_debug&quot;</dt> 
<dd>Sets the &quot;debug&quot; flag. See &quot;new&quot; constructor for more information.</dd> 
<dt>&quot;set_readonly&quot;</dt> 
<dd>Sets the &quot;readonly&quot; flag. See &quot;new&quot; constructor for more information.</dd> 
<dt>&quot;set_norehash&quot;</dt> 
<dd>Sets the &quot;no_rehash&quot; flag. See &quot;new&quot; constructor for more information.</dd> 
<dt>&quot;set_compress_threshold&quot;</dt> 
<dd>Sets the compression threshold. See &quot;new&quot; constructor for more information.</dd> 
<dt>&quot;set_connect_timeout&quot;</dt> 
<dd>Sets the connect timeout. See &quot;new&quot; constructor for more information.</dd> 
<dt>&quot;set_select_timeout&quot;</dt> 
<dd>Sets the select timeout. See &quot;new&quot; constructor for more information.</dd> 
<dt>&quot;enable_compress&quot;</dt> 
<dd>Temporarily enable or disable compression. Has no effect if &quot;compress_threshold&quot; isn't set, but has an overriding effect if it is.</dd> 
<dt>&quot;get&quot;</dt> 
<dd>my $val = $memd-&gt;get($key); <p>Retrieves a key from the memcache. Returns the value (automatically thawed with Storable, if necessary) or undef.</p> <p>The $key can optionally be an arrayref, with the first element being the hash value, if you want to avoid making this module calculate a hash value. You may prefer, for example, to keep all of a given user's objects on the same memcache server, so you could use the user's unique id as the hash value.</p> </dd> 
<dt>&quot;get_multi&quot;</dt> 
<dd>my $hashref = $memd-&gt;get_multi(@keys); <p>Retrieves multiple keys from the memcache doing just one query. Returns a hashref of key/value pairs that were available.</p> <p>This method is recommended over regular 'get' as it lowers the number of total packets flying around your network, reducing total latency, since your app doesn't have to wait for each round-trip of 'get' before sending the next one.</p> </dd> 
<dt>&quot;set&quot;</dt> 
<dd>$memd-&gt;set($key, $value[, $exptime]); <p>Unconditionally sets a key to a given value in the memcache. Returns true if it was stored successfully.</p> <p>The $key can optionally be an arrayref, with the first element being the hash value, as described above.</p> <p>The $exptime (expiration time) defaults to &quot;never&quot; if unspecified. If you want the key to expire in memcached, pass an integer $exptime. If value is less than 60*60*24*30 (30 days), time is assumed to be relative from the present. If larger, it's considered an absolute Unix time.</p> </dd> 
<dt>&quot;add&quot;</dt> 
<dd>$memd-&gt;add($key, $value[, $exptime]); <p>Like &quot;set&quot;, but only stores in memcache if the key doesn't already exist.</p> </dd> 
<dt>&quot;replace&quot;</dt> 
<dd>$memd-&gt;replace($key, $value[, $exptime]); <p>Like &quot;set&quot;, but only stores in memcache if the key already exists. The opposite of &quot;add&quot;.</p> </dd> 
<dt>&quot;delete&quot;</dt> 
<dd>$memd-&gt;delete($key[, $time]); <p>Deletes a key. You may optionally provide an integer time value (in seconds) to tell the memcached server to block new writes to this key for that many seconds. (Sometimes useful as a hacky means to prevent races.) Returns true if key was found and deleted, and false otherwise.</p> <p>You may also use the alternate method name <b>remove</b>, so Cache::Memcached looks like the Cache::Cache API.</p> </dd> 
<dt>&quot;incr&quot;</dt> 
<dd>$memd-&gt;incr($key[, $value]); <p>Sends a command to the server to atomically increment the value for $key by $value, or by 1 if $value is undefined. Returns undef if $key doesn't exist on server, otherwise it returns the new value after incrementing. Value should be zero or greater. Overflow on server is not checked. Be aware of values approaching 2**32. See decr.</p> </dd> 
<dt>&quot;decr&quot;</dt> 
<dd>$memd-&gt;decr($key[, $value]); <p>Like incr, but decrements. Unlike incr, underflow is checked and new values are capped at 0. If server value is 1, a decrement of 2 returns 0, not -1.</p> </dd> 
<dt>&quot;stats&quot;</dt> 
<dd>$memd-&gt;stats([$keys]); <p>Returns a hashref of statistical data regarding the memcache server(s), the $memd object, or both. $keys can be an arrayref of keys wanted, a single key wanted, or absent (in which case the default value is malloc, sizes, self, and the empty string). These keys are the values passed to the 'stats' command issued to the memcached server(s), except for 'self' which is internal to the $memd object. Allowed values are:</p> </dd>
</dl> <dl> 
<dt>&quot;misc&quot;</dt> 
<dd>The stats returned by a 'stats' command: pid, uptime, version, bytes, get_hits, etc.</dd> 
<dt>&quot;malloc&quot;</dt> 
<dd>The stats returned by a 'stats malloc': total_alloc, arena_size, etc.</dd> 
<dt>&quot;sizes&quot;</dt> 
<dd>The stats returned by a 'stats sizes'.</dd> 
<dt>&quot;self&quot;</dt> 
<dd>The stats for the $memd object itself (a copy of $memd-&gt;{'stats'}).</dd> 
<dt>&quot;maps&quot;</dt> 
<dd>The stats returned by a 'stats maps'.</dd> 
<dt>&quot;cachedump&quot;</dt> 
<dd>The stats returned by a 'stats cachedump'.</dd> 
<dt>&quot;slabs&quot;</dt> 
<dd>The stats returned by a 'stats slabs'.</dd> 
<dt>&quot;items&quot;</dt> 
<dd>The stats returned by a 'stats items'.</dd>
</dl> 
<dl> 
<dt>&quot;disconnect_all&quot;</dt> 
<dd>$memd-&gt;disconnect_all; <p>Closes all cached sockets to all memcached servers. You must do this if your program forks and the parent has used this module at all. Otherwise the children will try to use cached sockets and they'll fight (as children do) and garble the client/server protocol.</p> </dd> 
<dt>&quot;flush_all&quot;</dt> 
<dd>$memd-&gt;flush_all; <p>Runs the memcached &quot;flush_all&quot; command on all configured hosts, emptying all their caches. (or rather, invalidating all items in the caches in an O(1) operation...) Running stats will still show the item existing, they're just be non-existent and lazily destroyed next time you try to detch any of them.</p> </dd>
</dl> <h2>BUGS</h2>
<p>When a server goes down, this module does detect it, and re-hashes the request to the remaining servers, but the way it does it isn't very clean. The result may be that it gives up during its rehashing and refuses to get/set something it could've, had it been done right.</p> <h2>COPYRIGHT</h2>
<p>This module is Copyright (c) 2003 Brad Fitzpatrick. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>WARRANTY</h2>
<p>This is free software. IT COMES WITHOUT WARRANTY OF ANY KIND.</p> <h2>FAQ</h2>
<p>See the memcached website: <br/> http://www.danga.com/memcached/</p> <h2>AUTHORS</h2>
<p>Brad Fitzpatrick &lt;brad@danga.com&gt;</p>
<p>Anatoly Vorobey &lt;mellon@pobox.com&gt;</p>
<p>Brad Whitaker &lt;whitaker@danga.com&gt;</p>
<p>Jamie McCarthy &lt;jamie@mccarthy.vg&gt;</p>
