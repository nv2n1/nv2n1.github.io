---
title: "Zonemaster::Engine::Nameserver::Cache::LocalCache(3)"
name: "zonemaster-engine-nameserver-cache-localcache"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-nameserver-cache-localcache/"
description: "Zonemaster::Engine::Nameserver::LocalCache – local shared caches for nameserver objects"
---

<p>Zonemaster::Engine::Nameserver::LocalCache – local shared caches for nameserver objects</p> <h2>SYNOPSIS</h2>
<pre><code>    This class should not be used directly.</code></pre><h2>ATTRIBUTES</h2>
<p>Subclass of Zonemaster::Engine::Nameserver::Cache.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Construct a new Cache object.</dd> 
<dt>set_key($idx, $packet)</dt> 
<dd>Store $packet (data) with key $idx.</dd> 
<dt>get_key($idx)</dt> 
<dd>Retrieve $packet (data) at key $idx.</dd>
</dl>
