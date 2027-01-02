---
title: "Catalyst::Plugin::Cache::Backend::FastMmap(3)"
name: "catalyst-plugin-cache-backend-fastmmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-cache-backend-fastmmap/"
description: "Catalyst::Plugin::Cache::Backend::FastMmap – A thin wrapper for Cache::FastMmap that can handle non refs."
---

<p>Catalyst::Plugin::Cache::Backend::FastMmap – A thin wrapper for Cache::FastMmap that can handle non refs.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Catalyst::Plugin::Cache::Backend::FastMmap;
    my $cache_obj = Catalyst::Plugin::Cache::Backend::FastMmap-&gt;new;
    $cache_obj-&gt;set( key =&gt; [qw/blah blah blah/] );
    $cache_obj-&gt;set( key =&gt; "this_works_too" ); # non references can also be stored</code></pre>
