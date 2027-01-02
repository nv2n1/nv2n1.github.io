---
title: "CHI::Driver::FastMmap(3)"
name: "chi-driver-fastmmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-driver-fastmmap/"
description: "CHI::Driver::FastMmap – Persistent interprocess cache via mmap'ed files"
---

<p>CHI::Driver::FastMmap – Persistent interprocess cache via mmap'ed files</p> <h2>VERSION</h2>
<p>version 0.61</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI;
    my $cache = CHI-&gt;new(
        driver     =&gt; 'FastMmap',
        root_dir   =&gt; '/path/to/cache/root',
        cache_size =&gt; '1m'
    );</code></pre><h2>DESCRIPTION</h2>
<p>This cache driver uses Cache::FastMmap to store data in an mmap'ed file. It is very fast, and can be used to share data between processes on a single host, though not between hosts.</p>
<p>To support namespaces, this driver takes a directory parameter rather than a file, and creates one Cache::FastMMap file for each namespace.</p>
<p>Because CHI handles serialization automatically, we pass the &quot;serializer&quot; flag as ''; and to conform to the CHI API, we pass &quot;unlink_on_exit&quot; as 0, so that all cache files are permanent.</p> <h2>REQUIREMENTS</h2>
<p>You will need to install Cache::FastMmap from CPAN to use this driver.</p> <h2>CONSTRUCTOR OPTIONS</h2>
<dl> 
<dt>root_dir</dt> 
<dd>Path to the directory that will contain the share files, one per namespace. Defaults to a directory called 'chi-driver-fastmmap' under the OS default temp directory (e.g. '/tmp' on UNIX).</dd> 
<dt>dir_create_mode</dt> 
<dd>Permissions mode to use when creating directories. Defaults to 0775.</dd>
</dl>
<p>Any other constructor options not recognized by CHI are passed along to Cache::FastMmap-&gt;new.</p> <h2>METHODS</h2>
<dl> 
<dt>fm_cache</dt> 
<dd>Returns a handle to the underlying Cache::FastMmap object. You can use this to call FastMmap-specific methods that are not supported by the general API, e.g.  <pre>    $self-&gt;fm_cache-&gt;get_and_set(&quot;key&quot;, sub { ... });
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>CHI</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
