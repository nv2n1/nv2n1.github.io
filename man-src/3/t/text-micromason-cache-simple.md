---
title: "Text::MicroMason::Cache::Simple(3)"
name: "text-micromason-cache-simple"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-cache-simple/"
description: "Text::MicroMason::Cache::Simple – Basic Cache with Minimal Interface"
---

<p>Text::MicroMason::Cache::Simple – Basic Cache with Minimal Interface</p> <h2>DESCRIPTION</h2>
<p>This trivial cache class just stores values in a hash.</p>
<p>It does not perform any of the following functions: expiration, cache size limiting, flatening of complex keys, or deep copying of complex values.</p> <h3>Public Methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  $cache = Text::MicroMason::Cache::Simple-&gt;new();
    </pre> </dd> 
<dt><b>get()</b></dt> 
<dd> <pre>  $value = $cache-&gt;get( $key );
    </pre> <p>Retrieves the value associated with this key, or undef if there is no value.</p> </dd> 
<dt><b>set()</b></dt> 
<dd> <pre>  $cache-&gt;set( $key, $value );
    </pre> <p>Stores the provided value in association with this key.</p> </dd> 
<dt><b>clear()</b></dt> 
<dd> <pre>  $cache-&gt;clear();
    </pre> <p>Removes all data from the cache.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For uses of this cache class, see Text::MicroMason::CompileCache.</p>
<p>Additional cache classes are available in the Text::MicroMason::Cache:: namespace, or select other caching modules on CPAN that support the interface described in Cache::Cache.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
