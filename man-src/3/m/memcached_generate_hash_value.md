---

title: "memcached_generate_hash_value(3)"
name: "memcached_generate_hash_value"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_generate_hash_value/"
description: "memcached_generate_hash_value – Generating hash values directly"
---

<p>memcached_generate_hash_value – Generating hash values directly</p>
<p>Hash a key value</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcachedutil -lmemcached</dd>
</dl><dl> 
<dt><b>uint32_t memcached_generate_hash_value(const char *key, size_t key_length, memcached_hash_t hash_algorithm)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>key</b> -- the key to generate a hash of</li> <li><b>key_length</b> -- the length of the <b>key</b> without any terminating zero</li> <li><b>hash_algorithm</b> -- <b>memcached_hash_t</b>, the algorithm to use</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>a 32 bit hash value</dd>
</dl><dl> 
<dt><b>uint32_t memcached_generate_hash(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>key</b> -- the key to generate a hash of</li> <li><b>key_length</b> -- the length of the <b>key</b> without any terminating zero</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>a 32 bit hash value</dd>
</dl><dl> 
<dt><b>typedef enum memcached_hash_t memcached_hash_t</b></dt> 

</dl><dl> 
<dt><b>enum memcached_hash_t</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_DEFAULT</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_MD5</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_CRC</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_FNV1_64</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_FNV1A_64</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_FNV1_32</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_FNV1A_32</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_HSIEH</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_MURMUR</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_JENKINS</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_MURMUR3</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_HASH_CUSTOM</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>memcached_generate_hash_value()</b> allows you to hash a key using one of the hash functions defined in the library. This method is provided for the convenience of higher-level language bindings and is not necessary for normal memcache operations.</p>
<p>Support for <b>MEMCACHED_HASH_HSIEH</b> is a compile time option that is disabled by default. To enable tests for this hashing algorithm, configure and build libmemcached with the Hsieh hash enabled.</p>
<p><b>memcached_generate_hash()</b> takes a <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure and produces the hash value that would have been generated based on the defaults of <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt;.</p>
<p>As of version 0.36 all hash methods have been placed into the library <a href="/docs/linux/man/3-libhashkit/">libhashkit</a>(3) which is linked with <a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3). For more information please see its documentation.</p> <h2>RETURN VALUE</h2>
<p>A 32-bit integer which is the result of hashing the given key. For 64-bit hash algorithms, only the least-significant 32 bits are returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
