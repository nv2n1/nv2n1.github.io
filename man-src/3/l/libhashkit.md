---

title: "libhashkit(3)"
name: "libhashkit"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libhashkit/"
description: "libhashkit – libhashkit Documentation"
---

<p>libhashkit – libhashkit Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libhashkit-1.0/hashkit.h&gt;</b></dt> 
<dd>Compile and link with -lhashkit.</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libhashkit</b> is a small and thread-safe client library that provides a collection of useful hashing algorithms.</p>
<p><b>libhashkit</b> is distributed with <b>libmemcached</b>.</p> <h3>Creating a hashkit structure</h3> <h3>SYNOPSIS</h3> <dl> 
<dt><b>#include &lt;libhashkit-1.0/hashkit.h&gt;</b></dt> 
<dd>Compile and link with -lhashkit</dd>
</dl><dl> 
<dt><b>typedef struct hashkit_st &lt;#_CPPv410hashkit_st&gt; hashkit_st</b></dt> 

</dl><dl> 
<dt><b>hashkit_st &lt;#_CPPv410hashkit_st&gt; *hashkit_create(hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>hash</b> -- memory address of a <b>hashkit_st</b> struct; if a nullptr is passed, the struct will be dynamically allocated by libhashkit</dd> 
<dt><b>Returns</b></dt> 
<dd>pointer to initialized <b>hashkit_st</b> structure</dd>
</dl>
<dl> 
<dt><b>hashkit_st &lt;#_CPPv410hashkit_st&gt; *hashkit_clone(hashkit_st &lt;#_CPPv410hashkit_st&gt; *destination, const hashkit_st &lt;#_CPPv410hashkit_st&gt; *ptr)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>destination</b> -- memory address of a <b>hashkit_st</b> struct; if a nullptr is passed, the struct will be dynamically allocated by libhashkit</li> <li><b>ptr</b> -- pointer of the <b>hashkit_st</b> struct to copy</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>pointer to a <b>hashkit_st</b> structure (<b>destination</b>, if not nullptr), initialized from <b>ptr</b></dd>
</dl>
<dl> 
<dt><b>void hashkit_free(hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> struct</dd>
</dl>
<dl> 
<dt><b>bool hashkit_is_allocated(const hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd>bool, whether the <b>hash</b> struct was dynamically allocated</dd>
</dl>
<h3>DESCRIPTION</h3>
<p>The <b>hashkit_create()</b> function initializes a hashkit object for use. If you pass a nullptr argument for hash, then the memory for the object is allocated. If you specify a pre-allocated piece of memory, that is initialized for use.</p>
<p>The <b>hashkit_clone()</b> function initializes a hashkit object much like <b>hashkit_create()</b>, but instead of using default settings it will use the settings of the ptr hashkit object.</p>
<p>The <b>hashkit_free()</b> frees any resources being consumed by the hashkit objects that were initialized with <b>hashkit_create()</b> or <b>hashkit_clone()</b>.</p>
<p>The <b>hashkit_is_allocated()</b> reports whether the memory was allocated for a hashkit object.</p> <h3>RETURN VALUE</h3>
<p><b>hashkit_create()</b> and <b>hashkit_clone()</b> will return nullptr on failure or pointer to <b>hashkit_st</b> on success.</p>
<p><b>hashkit_is_allocated()</b> returns true if the memory for the hashkit object was allocated inside of <b>hashkit_create()</b> or <b>hashkit_clone()</b>, otherwise it is false and was user-supplied memory.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/3-libhashkit/">libhashkit</a>(3) &lt;https://linux.die.net/man/3/libhashkit&gt;</b> <b><a href="/docs/linux/man/3-hashkit_value/">hashkit_value</a>(3) &lt;https://linux.die.net/man/3/hashkit_value&gt;</b> <b>hashkit_function3) &lt;https://linux.die.net/man//hashkit_function3)&gt;</b></p> <h3>Set Hash Function</h3> <h3>SYNOPSIS</h3> <dl> 
<dt><b>#include &lt;libhashkit-1.0/hashkit.h&gt;</b></dt> 
<dd>Compile and link with -lhashkit</dd>
</dl><dl> 
<dt><b>typedef uint32_t (*hashkit_hash_fn)(const char *key, size_t key_length, void *context)</b></dt> 

</dl> <dl> 
<dt><b>Param key</b></dt> 
<dd>the key to generate a hash of</dd> 
<dt><b>Param key_length</b></dt> 
<dd>the length of the <b>key</b> without any terminating zero byte</dd> 
<dt><b>Param context</b></dt> 
<dd>the custom hash function context set through <b>hashkit_set_custom_function()</b> or <b>hashkit_set_custom_distribution_function()</b></dd> 
<dt><b>Returns</b></dt> 
<dd>the custom hash function should return a hash value for <b>key</b> as an unsigned 32bit integer</dd>
</dl>
<dl> 
<dt><b>typedef enum hashkit_return_t &lt;#c.hashkit_return_t&gt; hashkit_return_t</b></dt> 

</dl><dl> 
<dt><b>enum hashkit_return_t</b></dt> 

</dl> <dl> 
<dt><b>enumerator HASHKIT_SUCCESS</b></dt> 
<dd>Operation succeeded.</dd>
</dl>

<dl> 
<dt><b>enumerator HASHKIT_FAILURE</b></dt> 
<dd>Operation failed.</dd>
</dl>

<dl> 
<dt><b>enumerator HASHKIT_MEMORY_ALLOCATION_FAILURE</b></dt> 
<dd>Memory allocation failed.</dd>
</dl>

<dl> 
<dt><b>enumerator HASHKIT_INVALID_HASH</b></dt> 
<dd>Invalid <b>hashkit_hash_algorithm_t</b> passed.</dd>
</dl>

<dl> 
<dt><b>enumerator HASHKIT_INVALID_ARGUMENT</b></dt> 
<dd>Invalid argument passed.</dd>
</dl>
<dl> 
<dt><b>typedef enum hashkit_hash_algorithm_t &lt;#c.hashkit_hash_algorithm_t&gt; hashkit_hash_algorithm_t</b></dt> 

</dl><dl> 
<dt><b>enum hashkit_hash_algorithm_t</b></dt> 

</dl> <dl> 
<dt><b>enumerator HASHKIT_HASH_DEFAULT</b></dt> 
<dd>Default hash algorithm (one_at_a_time).</dd>
</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_MD5</b></dt> 

</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_CRC</b></dt> 

</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_FNV1_64</b></dt> 

</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_FNV1A_64</b></dt> 

</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_FNV1_32</b></dt> 

</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_FNV1A_32</b></dt> 

</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_HSIEH</b></dt> 
<dd>Only available if <b>libhashkit</b> hash been built with HSIEH support.</dd>
</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_MURMUR</b></dt> 
<dd>Only available if <b>libhashkit</b> has been built with MURMUR support.</dd>
</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_MURMUR3</b></dt> 
<dd>Only available if <b>libhashkit</b> has been built with MURMUR support.</dd>
</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_JENKINS</b></dt> 

</dl>

<dl> 
<dt><b>enumerator HASHKIT_HASH_CUSTOM</b></dt> 
<dd>Use custom <b>hashkit_hash_fn</b> function set through <b>hashkit_set_custom_function()</b> or <b>hashkit_set_custom_distribution_function()</b>.</dd>
</dl>
<dl> 
<dt><b>hashkit_return_t &lt;#_CPPv416hashkit_return_t&gt; hashkit_set_function(hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash, hashkit_hash_algorithm_t &lt;#_CPPv424hashkit_hash_algorithm_t&gt; hash_algorithm)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> &lt;#_CPPv410hashkit_st&gt; struct</li> <li><b>hash_algorithm</b> -- valid <b>hashkit_hash_algorithm_t</b> constant</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>hashkit_return_t</b> indicating success or failure</dd>
</dl>
<dl> 
<dt><b>hashkit_return_t &lt;#_CPPv416hashkit_return_t&gt; hashkit_set_custom_function(hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash, hashkit_hash_fn &lt;#_CPPv415hashkit_hash_fn&gt; function, void *context)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>hash</b> -- pointer to initialized <b>hashkit_st</b> &lt;#_CPPv410hashkit_st&gt; struct</li> <li><b>function</b> -- <b>hashkit_hash_fn</b> function pointer to use as hash function for <b>HASHKIT_HASH_CUSTOM</b></li> <li><b>context</b> -- pointer to an opaque user managed context for the custom hash function</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>hashkit_return_t</b> indicating success or failure</dd>
</dl>
<dl> 
<dt><b>hashkit_hash_algorithm_t &lt;#_CPPv424hashkit_hash_algorithm_t&gt; hashkit_get_function(const hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> &lt;#_CPPv410hashkit_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd><b>hashkit_hash_algorithm_t</b> indicating the currently set hash algorithm to use</dd>
</dl>
<dl> 
<dt><b>hashkit_return_t &lt;#_CPPv416hashkit_return_t&gt; hashkit_set_distribution_function(hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash, hashkit_hash_algorithm_t &lt;#_CPPv424hashkit_hash_algorithm_t&gt; hash_algorithm)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> &lt;#_CPPv410hashkit_st&gt; struct</li> <li><b>hash_algorithm</b> -- valid <b>hashkit_hash_algrothm_t</b> constant</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>hashkit_return_t</b> indicating success or failure</dd>
</dl>
<dl> 
<dt><b>hashkit_return_t &lt;#_CPPv416hashkit_return_t&gt; hashkit_set_custom_distribution_function(hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash, hashkit_hash_fn &lt;#_CPPv415hashkit_hash_fn&gt; function, void *context)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>hash</b> -- pointer to initialized <b>hashkit_st</b> &lt;#_CPPv410hashkit_st&gt; struct</li> <li><b>function</b> -- <b>hashkit_hash_fn</b> function pointer to use as distribution hash function for <b>HASHKIT_HASH_CUSTOM</b></li> <li><b>context</b> -- pointer to an opaque user managed context for the custom distribution hash function</li>
</ul>
<dl> 
<dt><b>hashkit_hash_algorithm_t &lt;#_CPPv424hashkit_hash_algorithm_t&gt; hashkit_get_distribution_function(const hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> &lt;#_CPPv410hashkit_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd><b>hashkit_hash_algorithm_t</b> indicating the currently set distribution hash algorithm to use</dd>
</dl>
<h3>DESCRIPTION</h3>
<p>These functions are used to set and retrieve the key and distribution hash functions.</p> <h3>RETURN VALUE</h3>
<p><b>hashkit_set_function()</b>, <b>hashkit_set_custom_function()</b> and the distribution equivalents return <b>hashkit_return_t::HASHKIT_SUCCESS</b> on success.</p>
<p><b>hashkit_get_function()</b> and <b>hashkit_get_distribution_function()</b> return <b>hashkit_hash_algorithm_t</b> indicating the hash function used.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/3-libhashkit/">libhashkit</a>(3) &lt;https://linux.die.net/man/3/libhashkit&gt;</b> <b><a href="/docs/linux/man/3-hashkit_create/">hashkit_create</a>(3) &lt;https://linux.die.net/man/3/hashkit_create&gt;</b> <b><a href="/docs/linux/man/3-hashkit_functions/">hashkit_functions</a>(3) &lt;https://linux.die.net/man/3/hashkit_functions&gt;</b></p> <h3>Available Hashes</h3> <h3>SYNOPSIS</h3> <dl> 
<dt><b>#include &lt;libhashkit-1.0/hashkit.h&gt;</b></dt> 
<dd>Compile and link with -lhashkit</dd>
</dl><dl> 
<dt><b>uint32_t hashkit_default(const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>uint32_t hashkit_fnv1_64(const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>uint32_t hashkit_fnv1a_64(const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>uint32_t hashkit_fnv1_32(const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>uint32_t hashkit_fnv1a_32(const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>uint32_t hashkit_crc32(const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>uint32_t hashkit_hsieh(const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>uint32_t hashkit_murmur(const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>uint32_t hashkit_murmur3(const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>uint32_t hashkit_jenkins(const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>uint32_t hashkit_md5(const char *key, size_t key_length)</b></dt> 

</dl><h3>DESCRIPTION</h3>
<p>These functions generate hash values from a key using a variety of algorithms. These functions can be used standalone, or will be used according to the algorithm set with <b>hashkit_set_function()</b> &lt;#_CPPv420hashkit_set_functionP10hashkit_st24hashkit_hash_algorithm_t&gt; or <b>hashkit_set_distribution_function()</b> &lt;#_CPPv433hashkit_set_distribution_functionP10hashkit_st24hashkit_hash_algorithm_t&gt;.</p>
<p>The <b>hashkit_hsieh()</b>, <b>hashkit_murmur()</b> and <b>hashkit_murmur3()</b> functions are only available if the library is built with the appropriate flag enabled.</p> <h3>RETURN VALUE</h3>
<p>A 32-bit hash value.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/3-libhashkit/">libhashkit</a>(3) &lt;https://linux.die.net/man/3/libhashkit&gt;</b> <b><a href="/docs/linux/man/3-hashkit_create/">hashkit_create</a>(3) &lt;https://linux.die.net/man/3/hashkit_create&gt;</b> <b>hashkit_function(3) &lt;https://linux.die.net/man/3/hashkit_function&gt;</b></p> <h3>Generate hash value</h3> <h3>SYNOPSIS</h3> <dl> 
<dt><b>#include &lt;libhashkit-1.0/hashkit.h&gt;</b></dt> 
<dd>Compile and link with -lhashkit</dd>
</dl><dl> 
<dt><b>uint32_t hashkit_value(hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash, const char *key, size_t key_length)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> &lt;#_CPPv410hashkit_st&gt; struct</li> <li><b>key</b> -- the key to genereate a hash of</li> <li><b>key_length</b> -- the length of the <b>key</b> without any terminating zero byte</li>
</ul>
<h3>DESCRIPTION</h3>
<p>The <b>hashkit_value()</b> function generates a 32-bit hash value from the given key and key_length. The hash argument is an initialized hashkit object, and distribution type and hash function is used from this object while generating the value.</p> <h3>RETURN VALUE</h3>
<p>A 32-bit hash value.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/3-libhashkit/">libhashkit</a>(3) &lt;https://linux.die.net/man/3/libhashkit&gt;</b> <b><a href="/docs/linux/man/3-hashkit_create/">hashkit_create</a>(3) &lt;https://linux.die.net/man/3/hashkit_create&gt;</b> <b>hashkit_function(3) &lt;https://linux.die.net/man/3/hashkit_function&gt;</b> <b><a href="/docs/linux/man/3-hashkit_functions/">hashkit_functions</a>(3) &lt;https://linux.die.net/man/3/hashkit_functions&gt;</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-hashkit_create/">hashkit_create</a>(3) &lt;https://linux.die.net/man/3/hashkit_create&gt;</b> <b>hashkit_function(3) &lt;https://linux.die.net/man/3/hashkit_function&gt;</b> <b><a href="/docs/linux/man/3-hashkit_functions/">hashkit_functions</a>(3) &lt;https://linux.die.net/man/3/hashkit_functions&gt;</b> <b><a href="/docs/linux/man/3-hashkit_value/">hashkit_value</a>(3) &lt;https://linux.die.net/man/3/hashkit_value&gt;</b></p>
