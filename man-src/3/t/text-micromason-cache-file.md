---
title: "Text::MicroMason::Cache::File(3)"
name: "text-micromason-cache-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-cache-file/"
description: "Text::MicroMason::Cache::File – Basic Cache with File-Based Expiration"
---

<p>Text::MicroMason::Cache::File – Basic Cache with File-Based Expiration</p> <h2>DESCRIPTION</h2>
<p>This simple cache class expects the keys provided to it to be file pathnames, and considers the cached value to have expired if the corresponding file is changed.</p>
<p>It does not perform the following functions: cache size limiting, or deep copying of complex values.</p> <h3>Public Methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  $cache = Text::MicroMason::Cache::File-&gt;new();
    </pre> </dd> 
<dt><b>get()</b></dt> 
<dd> <pre>  $value = $cache-&gt;get( $filename );
    </pre> <p>Retrieves the value associated with this key, or undef if there is no value.</p> </dd> 
<dt><b>set()</b></dt> 
<dd> <pre>  $cache-&gt;set( $filename, $value );
    </pre> <p>Stores the provided value in association with this key.</p> </dd> 
<dt><b>clear()</b></dt> 
<dd> <pre>  $cache-&gt;clear();
    </pre> <p>Removes all data from the cache.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For uses of this cache class, see Text::MicroMason::CompileCache.</p>
<p>Additional cache classes are available in the Text::MicroMason::Cache:: namespace, or select other caching modules on CPAN that support the interface described in Cache::Cache.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
