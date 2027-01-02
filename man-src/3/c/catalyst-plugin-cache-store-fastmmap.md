---
title: "Catalyst::Plugin::Cache::Store::FastMmap(3)"
name: "catalyst-plugin-cache-store-fastmmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-cache-store-fastmmap/"
description: "Catalyst::Plugin::Cache::Store::FastMmap – DEPRECATED - FastMmap cache store for Catalyst::Plugin::Cache."
---

<p>Catalyst::Plugin::Cache::Store::FastMmap – DEPRECATED - FastMmap cache store for Catalyst::Plugin::Cache.</p> <h2>SYNOPSIS</h2>
<pre><code>    # instead of using this plugin, you can now do this:
    use Catalyst qw/
        Cache
    /;
    __PACKAGE__-&gt;config( cache =&gt; {
        backend =&gt; {
            class =&gt; "Cache:FastMmap",
            share_file =&gt; "/path/to/file",
            cache_size =&gt; "16m",
        },
    });</code></pre><h2>STATUS</h2>
<p>This plugin is deprecated because Cache::FastMmap no longer needs to be wrapped to store plain values. It is still available on the CPAN for backwards compatibility and will still work with newer versions of Cache::FastMmap with a slight performance degredation.</p> <h2>DESCRIPTION</h2>
<p>This store plugin is a bit of a wrapper for Cache::FastMmap.</p>
<p>While you could normally just configure with</p>

<pre>    backend =&gt; {
        class =&gt; &quot;Cache::FastMmap&quot;,
        share_file =&gt; ...,
    }
</pre>
<p>Cache::FastMmap can't store plain values by default. This module ships with a subclass that will wrap all values in a scalar reference before storing.</p>
<p>This store plugin will try to provide a default &quot;share_file&quot; as well, that won't clash with other apps.</p> <h2>CONFIGURATION</h2>
<p>See &quot;CONFIGURATION&quot; in Catalyst::Plugin::Cache for a general overview of cache plugin configuration.</p>
<p>This plugin just takes a hash reference in the backend field and passes it on to Cache::FastMmap.</p> <h2>SEE ALSO</h2>
<p>Catalyst::Plugin::Cache, Cache::FastMmap.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman, &quot;nothingmuch@woobling.org&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) Yuval Kogman, 2006. All rights reserved.</p>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself, as well as under the terms of the MIT license.</p>
