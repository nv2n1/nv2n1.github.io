---
title: "Text::MicroMason::Cache::Null(3)"
name: "text-micromason-cache-null"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-cache-null/"
description: "Text::MicroMason::Cache::Null – Trivial Cache with No Data Storage"
---

<p>Text::MicroMason::Cache::Null – Trivial Cache with No Data Storage</p> <h2>DESCRIPTION</h2>
<p>This trivial cache class supports the cache interface but doesn't store or retrieve any values.</p> <h3>Public Methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  $cache = Text::MicroMason::Cache::Null-&gt;new();
    </pre> </dd> 
<dt><b>get()</b></dt> 
<dd> <pre>  undef = $cache-&gt;get( $key );
    </pre> <p>Does nothing.</p> </dd> 
<dt><b>set()</b></dt> 
<dd> <pre>  $cache-&gt;set( $key, $value );
    </pre> <p>Returns the provided value.</p> </dd> 
<dt><b>clear()</b></dt> 
<dd> <pre>  $cache-&gt;clear();
    </pre> <p>Does nothing.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For uses of this cache class, see Text::MicroMason::ExecuteCache.</p>
<p>Additional cache classes are available in the Text::MicroMason::Cache:: namespace, or select other caching modules on CPAN that support the interface described in Cache::Cache.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
