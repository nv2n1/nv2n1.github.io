---
title: "Zonemaster::Engine::Nameserver::Cache::RedisCache(3)"
name: "zonemaster-engine-nameserver-cache-rediscache"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-nameserver-cache-rediscache/"
description: "Zonemaster::Engine::Nameserver::Cache::RedisCache – global shared caches for nameserver objects"
---

<p>Zonemaster::Engine::Nameserver::Cache::RedisCache – global shared caches for nameserver objects</p> <h2>SYNOPSIS</h2>
<pre><code>    This is a global caching layer.</code></pre><h2>ATTRIBUTES</h2>
<p>Subclass of Zonemaster::Engine::Nameserver::Cache.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Construct a new Cache object.</dd> 
<dt>set_key($idx, $packet)</dt> 
<dd>Store $packet with key $idx.</dd> 
<dt>get_key($idx)</dt> 
<dd>Retrieve $packet (data) at key $idx.</dd>
</dl>
<p>Cache time is the shortest time of TTL in the DNS packet and cache.redis.expire in the profile. Default value of cache.redis.expire is 300 seconds.</p>
<p>If there is no TTL value to be used in the DNS packet (e.g. SERVFAIL or no response), then cache time is fixed to 1200 seconds instead.</p>
