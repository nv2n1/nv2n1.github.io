---
title: "Memcached::libmemcached::memcached_generate_hash_value(3)"
name: "memcached-libmemcached-memcached_generate_hash_value"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_generate_hash_value/"
description: "memcached_generate_hash_value – Hash a key value"
---

<p>memcached_generate_hash_value – Hash a key value</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  uint32_t
    memcached_generate_hash_value (const char *key,
                                   size_t key_length,
                                   memcached_hash_t hash_algorithm);
  uint32_t 
    memcached_generate_hash (memcached_st *ptr,
                             const char *key, 
                             size_t key_length);</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_generate_hash_value()</b> allows you to hash a key using one of the hash functions defined in the library. This method is provided for the convenience of higher-level language bindings and is not necessary for normal memcache operations.</p>
<p>The allowed hash algorithm constants are listed in the manpage for <b>memcached_behavior_set()</b>.</p>
<p><b>memcached_generate_hash()</b> takes a memcached_st struture and produces the hash value that would have been generated based on the defaults of the memcached_st structure.</p>
<p>As of version 0.36 all hash methods have been placed into the library <b><a href="/docs/linux/man/3-libhashkit/">libhashkit</a></b>(3) which is linked with <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3).</p> <h2>RETURN</h2>
<p>A 32-bit integer which is the result of hashing the given key. For 64-bit hash algorithms, only the least-significant 32 bits are returned.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_behavior_set/">memcached_behavior_set</a></b>(3) <b><a href="/docs/linux/man/3-libhashkit/">libhashkit</a></b>(3)</p>
