---

title: "memcached_exist_by_key(3)"
name: "memcached_exist_by_key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_exist_by_key/"
description: "memcached_exist_by_key – libmemcached Documentation"
---

<p>memcached_exist_by_key – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t memcached_exist(memcached_st *ptr, char *key, size_t *key_length)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t memcached_exist_by_key(memcached_st *ptr, char *group_key, size_t *group_key_length, char *key, size_t *key_length)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> struct</li> <li><b>group_key</b> -- the key namespace</li> <li><b>group_key_length</b> -- length of the <b>group_key</b> without any terminating zero</li> <li><b>key</b> -- the key to check</li> <li><b>key_length</b> -- length of the <b>key</b> without any terminating zero</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> indicating success</dd>
</dl><p>Added in version 0.53.</p><h2>DESCRIPTION</h2>
<p><b>memcached_exist()</b> can be used to check if a key exists.</p> <h2>RETURN VALUE</h2> <dl> 
<dt><b><b>MEMCACHED_SUCCESS</b></b></dt> 
<dd>The key exists.</dd> 
<dt><b><b>MEMCACHED_NOTFOUND</b></b></dt> 
<dd>The key was not found.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3)</b></p>
