---
title: "Memcached::libmemcached::API(3)"
name: "memcached-libmemcached-api"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-api/"
description: "Memcached::libmemcached::API – Private volitile module"
---

<p>Memcached::libmemcached::API – Private volitile module</p> <h2>SYNOPSIS</h2>
<pre><code>    use Memcached::libmemcached::API;
    @function_names = libmemcached_functions();
    @constant_names = libmemcached_constants();
    @EXPORT_TAGS    = libmemcached_tags();</code></pre><h2>DESCRIPTION</h2>
<p>This module should be considered private. It may change or be removed in future.</p> <h2>FUNCTIONS</h2> <h3>libmemcached_functions</h3>
<pre>  @names = libmemcached_functions();
</pre>
<p>Returns a list of all the public functions in the libmemcached library.</p> <h3>libmemcached_constants</h3>
<pre>  @names = libmemcached_constants();
</pre>
<p>Returns a list of all the constants in the libmemcached library.</p> <h3>libmemcached_tags</h3>
<pre>  @tags = libmemcached_tags();
</pre>
<p>Returns a hash list of pairs of tag name and array references suitable for setting %EXPORT_TAGS.</p>
