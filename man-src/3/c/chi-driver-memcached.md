---
title: "CHI::Driver::Memcached(3)"
name: "chi-driver-memcached"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-driver-memcached/"
description: "CHI::Driver::Memcached – Distributed cache via memcached (memory cache daemon)"
---

<p>CHI::Driver::Memcached -- Distributed cache via memcached (memory cache daemon)</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI;
    my $cache = CHI-&gt;new(
        driver =&gt; 'Memcached',   # or 'Memcached::Fast', or 'Memcached::libmemcached'
        namespace =&gt; 'products',
        servers =&gt; [ "10.0.0.15:11211", "10.0.0.15:11212", "/var/sock/memcached",
        "10.0.0.17:11211", [ "10.0.0.17:11211", 3 ] ],
        debug =&gt; 0,
        compress_threshold =&gt; 10_000,
    );</code></pre><h2>DESCRIPTION</h2>
<p>A CHI driver that uses Cache::Memcached to store data in the specified memcached server(s).</p>
<p>CHI::Driver::Memcached::Fast and CHI::Driver::Memcached::libmemcached are also available as part of this distribution. They work with other Memcached clients and support a similar feature set. Documentation for all three modules is presented below.</p> <h2>CONSTRUCTOR OPTIONS</h2>
<p>Namespace, appended with &quot;:&quot;, is passed along to the Cached::Memcached::* constructor, along with any constructor options not recognized by CHI - for example <i>servers</i>, <i>compress_threshold</i> and <i>debug</i>.</p>
<p>If you need more control over the options passed to Cache::Memcached::*, you may specify a hash directly in &quot;memd_params&quot;.</p> <h2>METHODS</h2>
<p>Besides the standard CHI methods:</p>
<dl> 
<dt>memd</dt> 
<dd>Returns a handle to the underlying Cache::Memcached::* object. You can use this to call memcached-specific methods that are not supported by the general API, e.g.  <pre>    $self-&gt;memd-&gt;incr(&quot;key&quot;);
    my $stats = $self-&gt;memd-&gt;stats();
    </pre> </dd>
</dl> <h2>UNSUPPORTED METHODS</h2>
<p>These standard CHI methods cannot currently be supported by memcached, chiefly because there is no way to get a list of stored keys.</p>
<dl> 
<dt>dump_as_hash</dt> 
 
<dt>clear</dt> 
 
<dt>get_keys</dt> 
 
<dt>get_namespaces</dt> 
 
<dt>is_empty</dt> 
 
<dt>purge</dt> 

</dl> <h2>SUPPORT AND DOCUMENTATION</h2>
<p>Questions and feedback are welcome, and should be directed to the perl-cache mailing list:</p>

<pre>    http://groups.google.com/group/perl-cache-discuss
</pre>
<p>Bugs and feature requests will be tracked at RT:</p>

<pre>    http://rt.cpan.org/NoAuth/Bugs.html?Dist=CHI-Driver-Memcached
</pre>
<p>The latest source code can be browsed and fetched at:</p>

<pre>    http://github.com/jonswar/perl-chi-driver-memcached/tree/master
    git clone git://github.com/jonswar/perl-chi-driver-memcached.git
</pre> <h2>AUTHOR</h2>
<p>Jonathan Swartz</p> <h2>SEE ALSO</h2>
<p>CHI, Cache::Memcached, CHI::Driver::Memcached::Fast, CHI::Driver::Memcached::libmemcached</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2007 Jonathan Swartz.</p>
<p>CHI::Driver::Memcached is provided &quot;as is&quot; and without any express or implied warranties, including, without limitation, the implied warranties of merchantibility and fitness for a particular purpose.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
