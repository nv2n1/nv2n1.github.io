---
title: "Zonemaster::Engine::Nameserver::Cache(3)"
name: "zonemaster-engine-nameserver-cache"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-nameserver-cache/"
description: "Zonemaster::Engine::Nameserver::Cache – shared caches for nameserver objects"
---

<p>Zonemaster::Engine::Nameserver::Cache – shared caches for nameserver objects</p> <h2>SYNOPSIS</h2>
<pre><code>    This class should not be used directly.</code></pre><h2>ATTRIBUTES</h2>
<dl> 
<dt>address</dt> 
<dd>A Net::IP::XS object holding the nameserver's address.</dd> 
<dt>data</dt> 
<dd>A reference to a hash holding the cache of sent queries. Not meant for external use.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>get_cache_type()</b></dt> 
<dd> <pre>    my $cache_type = get_cache_type( Zonemaster::Engine::Profile-&gt;effective );
    </pre> <p>Get the cache type value from the profile, i.e. the name of the cache module to use.</p> <p>Takes a Zonemaster::Engine::Profile object.</p> <p>Returns a string.</p> </dd> 
<dt><b>get_cache_class()</b></dt> 
<dd> <pre>    my $cache_class = get_cache_class( 'LocalCache' );
    </pre> <p>Get the cache adapter class for the given database type.</p> <p>Takes a string (cache database type).</p> <p>Returns a string, or throws an exception if the cache adapter class cannot be loaded.</p> </dd> 
<dt><b>empty_cache()</b></dt> 
<dd>Clear the cache.</dd>
</dl>
