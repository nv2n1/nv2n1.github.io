---
title: "Catalyst::Plugin::Cache::Backend::Memory(3)"
name: "catalyst-plugin-cache-backend-memory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-cache-backend-memory/"
description: "Catalyst::Plugin::Cache::Backend::Memory – Stupid memory based caching backend."
---

<p>Catalyst::Plugin::Cache::Backend::Memory – Stupid memory based caching backend.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst::Plugin::Cache::Backend::Memory;
    my $m = Catalyst::Plugin::Cache::Backend::Memory-&gt;new;
    $m-&gt;set( foo =&gt; "thing" );</code></pre><h2>DESCRIPTION</h2>
<p>This backend uses Storable to cache data in memory.</p>
<p>In combination with an engine like FastCGI/mod_perl/prefork which calls <b>fork()</b> your cache will get async because child processes don't share cache in memory.</p>
