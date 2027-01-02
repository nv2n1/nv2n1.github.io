---
title: "CHI::CacheObject(3)"
name: "chi-cacheobject"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-cacheobject/"
description: "CHI::CacheObject – Contains information about cache entries"
---

<p>CHI::CacheObject – Contains information about cache entries</p> <h2>VERSION</h2>
<p>version 0.61</p> <h2>SYNOPSIS</h2>
<pre><code>    my $object = $cache-&gt;get_object($key);
    
    my $key        = $object-&gt;key();
    my $value      = $object-&gt;value();
    my $expires_at = $object-&gt;expires_at();
    my $created_at = $object-&gt;created_at();
    if ($object-&gt;is_expired()) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>The CHI method returns this object if the key exists. The object will be returned even if the entry has expired, as long as it has not been removed.</p>
<p>There is currently no public API for creating one of these objects directly.</p> <h2>METHODS</h2>
<p>All methods are read-only. The get_* methods are provided for backward compatibility with Cache::Cache's Cache::Object.</p>
<dl> 
<dt>key</dt> 
<dd>The key.</dd> 
<dt>value</dt> 
<dd>The value.</dd> 
<dt>expires_at</dt> 
 
<dt>get_expires_at</dt> 
<dd>Epoch time at which item expires.</dd> 
<dt>created_at</dt> 
 
<dt>get_created_at</dt> 
<dd>Epoch time at which item was last written to.</dd> 
<dt>is_expired</dt> 
<dd>Returns boolean indicating whether item has expired. This may be probabilistically determined if an &quot;expires_variance&quot; was used.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CHI</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
