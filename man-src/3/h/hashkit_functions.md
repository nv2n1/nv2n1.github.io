---

title: "hashkit_functions(3)"
name: "hashkit_functions"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hashkit_functions/"
description: "hashkit_functions – libhashkit Documentation"
---

<p>hashkit_functions – libhashkit Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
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

</dl><h2>DESCRIPTION</h2>
<p>These functions generate hash values from a key using a variety of algorithms. These functions can be used standalone, or will be used according to the algorithm set with <b>hashkit_set_function()</b> &lt;#_CPPv420hashkit_set_functionP10hashkit_st24hashkit_hash_algorithm_t&gt; or <b>hashkit_set_distribution_function()</b> &lt;#_CPPv433hashkit_set_distribution_functionP10hashkit_st24hashkit_hash_algorithm_t&gt;.</p>
<p>The <b>hashkit_hsieh()</b>, <b>hashkit_murmur()</b> and <b>hashkit_murmur3()</b> functions are only available if the library is built with the appropriate flag enabled.</p> <h2>RETURN VALUE</h2>
<p>A 32-bit hash value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libhashkit/">libhashkit</a>(3) &lt;https://linux.die.net/man/3/libhashkit&gt;</b> <b><a href="/docs/linux/man/3-hashkit_create/">hashkit_create</a>(3) &lt;https://linux.die.net/man/3/hashkit_create&gt;</b> <b>hashkit_function(3) &lt;https://linux.die.net/man/3/hashkit_function&gt;</b></p>
