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
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_exist(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, char *key, size_t *key_length)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_exist_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, char *group_key, size_t *group_key_length, char *key, size_t *key_length)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>group_key</b> -- the key namespace</li> <li><b>group_key_length</b> -- length of the <b>group_key</b> without any terminating zero</li> <li><b>key</b> -- the key to check</li> <li><b>key_length</b> -- length of the <b>key</b> without any terminating zero</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><p>Added in version 0.53.</p><h2>DESCRIPTION</h2>
<p><b>memcached_exist()</b> can be used to check if a key exists.</p> <h2>RETURN VALUE</h2> <dl> 
<dt><b><b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt;</b></dt> 
<dd>The key exists.</dd> 
<dt><b><b>MEMCACHED_NOTFOUND</b> &lt;#_CPPv4N18memcached_return_t18MEMCACHED_NOTFOUNDE&gt;</b></dt> 
<dd>The key was not found.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
