---
title: "hashkit_set_custom_distribution_function(3)"
name: "hashkit_set_custom_distribution_function"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hashkit_set_custom_distribution_function/"
description: "hashkit_set_custom_distribution_function – libhashkit Documentation"
---

<p>hashkit_set_custom_distribution_function – libhashkit Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libhashkit-1.0/hashkit.h&gt;</b></dt> 
<dd>Compile and link with -lhashkit</dd>
</dl><dl> 
<dt><b>typedef uint32_t (*hashkit_hash_fn)(const char *key, size_t key_length, void *context)</b></dt> 

</dl><dl> 
<dt><b>Param key</b></dt> 
<dd>the key to generate a hash of</dd> 
<dt><b>Param key_length</b></dt> 
<dd>the length of the <b>key</b> without any terminating zero byte</dd> 
<dt><b>Param context</b></dt> 
<dd>the custom hash function context set through <b>hashkit_set_custom_function()</b> or <b>hashkit_set_custom_distribution_function()</b></dd> 
<dt><b>Returns</b></dt> 
<dd>the custom hash function should return a hash value for <b>key</b> as an unsigned 32bit integer</dd>
</dl><dl> 
<dt><b>typedef enum hashkit_return_t hashkit_return_t</b></dt> 

</dl><dl> 
<dt><b>enum hashkit_return_t</b></dt> 

</dl><dl> 
<dt><b>enumerator HASHKIT_SUCCESS</b></dt> 
<dd>Operation succeeded.</dd>
</dl><dl> 
<dt><b>enumerator HASHKIT_FAILURE</b></dt> 
<dd>Operation failed.</dd>
</dl><dl> 
<dt><b>enumerator HASHKIT_MEMORY_ALLOCATION_FAILURE</b></dt> 
<dd>Memory allocation failed.</dd>
</dl><dl> 
<dt><b>enumerator HASHKIT_INVALID_HASH</b></dt> 
<dd>Invalid <b>hashkit_hash_algorithm_t</b> passed.</dd>
</dl><dl> 
<dt><b>enumerator HASHKIT_INVALID_ARGUMENT</b></dt> 
<dd>Invalid argument passed.</dd>
</dl><dl> 
<dt><b>typedef enum hashkit_hash_algorithm_t hashkit_hash_algorithm_t</b></dt> 

</dl><dl> 
<dt><b>enum hashkit_hash_algorithm_t</b></dt> 

</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_DEFAULT</b></dt> 
<dd>Default hash algorithm (one_at_a_time).</dd>
</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_MD5</b></dt> 

</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_CRC</b></dt> 

</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_FNV1_64</b></dt> 

</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_FNV1A_64</b></dt> 

</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_FNV1_32</b></dt> 

</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_FNV1A_32</b></dt> 

</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_HSIEH</b></dt> 
<dd>Only available if <b>libhashkit</b> hash been built with HSIEH support.</dd>
</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_MURMUR</b></dt> 
<dd>Only available if <b>libhashkit</b> has been built with MURMUR support.</dd>
</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_MURMUR3</b></dt> 
<dd>Only available if <b>libhashkit</b> has been built with MURMUR support.</dd>
</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_JENKINS</b></dt> 

</dl><dl> 
<dt><b>enumerator HASHKIT_HASH_CUSTOM</b></dt> 
<dd>Use custom <b>hashkit_hash_fn</b> function set through <b>hashkit_set_custom_function()</b> or <b>hashkit_set_custom_distribution_function()</b>.</dd>
</dl><dl> 
<dt><b>hashkit_return_t hashkit_set_function(hashkit_st *hash, hashkit_hash_algorithm_t hash_algorithm)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> struct</li> <li><b>hash_algorithm</b> -- valid <b>hashkit_hash_algorithm_t</b> constant</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>hashkit_return_t</b> indicating success or failure</dd>
</dl><dl> 
<dt><b>hashkit_return_t hashkit_set_custom_function(hashkit_st *hash, hashkit_hash_fn function, void *context)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>hash</b> -- pointer to initialized <b>hashkit_st</b> struct</li> <li><b>function</b> -- <b>hashkit_hash_fn</b> function pointer to use as hash function for <b>HASHKIT_HASH_CUSTOM</b></li> <li><b>context</b> -- pointer to an opaque user managed context for the custom hash function</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>hashkit_return_t</b> indicating success or failure</dd>
</dl><dl> 
<dt><b>hashkit_hash_algorithm_t hashkit_get_function(const hashkit_st *hash)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd><b>hashkit_hash_algorithm_t</b> indicating the currently set hash algorithm to use</dd>
</dl><dl> 
<dt><b>hashkit_return_t hashkit_set_distribution_function(hashkit_st *hash, hashkit_hash_algorithm_t hash_algorithm)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> struct</li> <li><b>hash_algorithm</b> -- valid <b>hashkit_hash_algrothm_t</b> constant</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>hashkit_return_t</b> indicating success or failure</dd>
</dl><dl> 
<dt><b>hashkit_return_t hashkit_set_custom_distribution_function(hashkit_st *hash, hashkit_hash_fn function, void *context)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>hash</b> -- pointer to initialized <b>hashkit_st</b> struct</li> <li><b>function</b> -- <b>hashkit_hash_fn</b> function pointer to use as distribution hash function for <b>HASHKIT_HASH_CUSTOM</b></li> <li><b>context</b> -- pointer to an opaque user managed context for the custom distribution hash function</li>
</ul><dl> 
<dt><b>hashkit_hash_algorithm_t hashkit_get_distribution_function(const hashkit_st *hash)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd><b>hashkit_hash_algorithm_t</b> indicating the currently set distribution hash algorithm to use</dd>
</dl><h2>DESCRIPTION</h2>
<p>These functions are used to set and retrieve the key and distribution hash functions.</p> <h2>RETURN VALUE</h2>
<p><b>hashkit_set_function()</b>, <b>hashkit_set_custom_function()</b> and the distribution equivalents return <b>hashkit_return_t::HASHKIT_SUCCESS</b> on success.</p>
<p><b>hashkit_get_function()</b> and <b>hashkit_get_distribution_function()</b> return <b>hashkit_hash_algorithm_t</b> indicating the hash function used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libhashkit/">libhashkit</a>(3)</b> <b><a href="/docs/linux/man/3-hashkit_create/">hashkit_create</a>(3)</b> <b><a href="/docs/linux/man/3-hashkit_functions/">hashkit_functions</a>(3)</b></p>
