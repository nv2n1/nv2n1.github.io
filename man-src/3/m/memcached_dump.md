---

title: "memcached_dump(3)"
name: "memcached_dump"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_dump/"
description: "memcached_dump – libmemcached Documentation"
---

<p>memcached_dump – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>typedef memcached_return_t &lt;#_CPPv418memcached_return_t&gt; (*memcached_dump_fn)(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, void *context)</b></dt> 

</dl><dl> 
<dt><b>Param ptr</b></dt> 
<dd>pointer to <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; object</dd> 
<dt><b>Param key</b></dt> 
<dd>key string being dumped</dd> 
<dt><b>Param key_length</b></dt> 
<dd>length of the key without any terminating zero</dd> 
<dt><b>Param context</b></dt> 
<dd>pointer to the user supplied context</dd> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_dump(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_dump_fn *function, void *context, uint32_t number_of_callbacks)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>function</b> -- pointer to <b>number_of_callbacks</b> <b>memcached_dump_fn</b> callbacks</li> <li><b>context</b> -- pointer to a user managed context</li> <li><b>number_of_callbacks</b> -- number of callbacks in the <b>function</b> array</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_dump()</b> is used to get a list of keys found in <b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> servers. Because memcached does not guarantee to dump all keys you can not assume you have fetched all keys from the server. The function takes an array of callbacks that it will use to execute on keys as they are found.</p>
<p>Currently the binary protocol is not tested.</p> <h2>RETURN VALUE</h2>
<p>A value of type <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; is returned. On success that value will be <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt;. Use <b>memcached_strerror()</b> &lt;#_CPPv418memcached_strerrorP12memcached_st18memcached_return_t&gt; to translate this value to a printable string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
