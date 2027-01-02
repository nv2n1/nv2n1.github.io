---
title: "Catalyst::Plugin::Cache::Store(3)"
name: "catalyst-plugin-cache-store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-cache-store/"
description: "Catalyst::Plugin::Cache::Store – how to write a Cache store plugin."
---

<p>Catalyst::Plugin::Cache::Store – how to write a Cache store plugin.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Catalyst::Plugin::Cache::Store::Frobnicator;
    sub setup_frobnicator_cache_backend {
        my ( $app, $name, $config ) = @_;
        ....
        
        $app-&gt;register_cache_backend( $name =&gt; $cache_object );
    }</code></pre><h2>DESCRIPTION</h2>
<p>In order to write a cache store plugin, all you need is to implement a method following the naming convention:</p>

<pre>    setup_&lt;&lt;lower case store name&gt;&gt;_cache_backend {
    }
</pre>
<p>For example &quot;setup_fastmmap_cache_backend&quot; for Catalyst::Plugin::Cache::Store::FastMmap.</p>
<p>and call &quot;register_cache_backend&quot; from within that.</p>
<p>The method will get the backend name and configuration as it's first and second arguments.</p>
<p>All invocation of the setup methods will be automatic, based on the configuration. However, the plugin must be loaded by the user.</p>
<p>Note that store plugins are only necessary if some configuration defaults that are catalyst specific need to be provided.</p>
<p>For most cases simply using a cache class instead of a plugin is sufficient.</p>
