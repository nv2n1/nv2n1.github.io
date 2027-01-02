---
title: "CHI::Driver::CacheCache(3)"
name: "chi-driver-cachecache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-driver-cachecache/"
description: "CHI::Driver::CacheCache – CHI wrapper for Cache::Cache"
---

<p>CHI::Driver::CacheCache – CHI wrapper for Cache::Cache</p> <h2>VERSION</h2>
<p>version 0.61</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI;
    my $cache = CHI-&gt;new(
        driver     =&gt; 'CacheCache',
        cc_class   =&gt; 'Cache::FileCache',
        cc_options =&gt; { cache_root =&gt; '/path/to/cache/root' },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This driver wraps any Cache::Cache cache.</p> <h2>CONSTRUCTOR OPTIONS</h2>
<p>When using this driver, the following options can be passed to CHI-&gt;<b>new()</b> in addition to the CHI.</p>
<dl> 
<dt>cc_class</dt> 
<dd>Name of Cache::Cache class to create, e.g. Cache::FileCache. Required.</dd> 
<dt>cc_options</dt> 
<dd>Hashref of options to pass to Cache::Cache constructor. Required.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CHI</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
