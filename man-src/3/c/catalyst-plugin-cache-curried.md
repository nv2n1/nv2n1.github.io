---
title: "Catalyst::Plugin::Cache::Curried(3)"
name: "catalyst-plugin-cache-curried"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-cache-curried/"
description: "Catalyst::Plugin::Cache::Curried – Curried versions of \"cache_set\", \"cache_get\" and \"cache_remove\" that look more like a backend."
---

<p>Catalyst::Plugin::Cache::Curried – Curried versions of &quot;cache_set&quot;, &quot;cache_get&quot; and &quot;cache_remove&quot; that look more like a backend.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $curried = $c-&gt;cache( %meta );
    $curried-&gt;get( $key, $value ); # no need to specify %meta</code></pre><h2>DESCRIPTION</h2>
<p>See &quot;META DATA&quot; in Catalyst::Plugin::Cache for details.</p> <h2>METHODS</h2>
<dl> 
<dt>new %meta</dt> 
<dd>Create a new curried cache, that captures %meta.</dd> 
<dt>backend %additional_meta</dt> 
<dd>This calls &quot;choose_cache_backend&quot; on the $c object with the captured meta and the additional meta.</dd> 
<dt>set $key, $value, %additional_meta</dt> 
 
<dt>get $key, %additional_meta</dt> 
 
<dt>remove $key, %additional_meta</dt> 
 
<dt>compute $key, $code, %additional_meta</dt> 
<dd>Dellegate to the &quot;c&quot; object's &quot;cache_set&quot;, &quot;cache_get&quot;, &quot;cache_remove&quot; or &quot;cache_compute&quot; with the arguments, then the captured meta from &quot;meta&quot;, and then the additional meta.</dd> 
<dt>meta</dt> 
<dd>Returns the array ref that captured %meta from &quot;new&quot;.</dd> 
<dt>c</dt> 
<dd>The captured $c object to delegate to.</dd>
</dl>
