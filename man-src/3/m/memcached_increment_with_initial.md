---

title: "memcached_increment_with_initial(3)"
name: "memcached_increment_with_initial"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_increment_with_initial/"
description: "memcached_increment_with_initial – Incrementing and Decrementing Values"
---

<p>memcached_increment_with_initial – Incrementing and Decrementing Values</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_increment(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, uint32_t offset, uint64_t *value)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_decrement(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, uint32_t offset, uint64_t *value)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_increment_with_initial(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, uint64_t offset, uint64_t initial, time_t expiration, uint64_t *value)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_decrement_with_initial(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, uint64_t offset, uint64_t initial, time_t expiration, uint64_t *value)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_increment_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, uint32_t offset, uint64_t *value)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_decrement_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, uint32_t offset, uint64_t *value)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_increment_with_initial_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, uint64_t offset, uint64_t initial, time_t expiration, uint64_t *value)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_decrement_with_initial_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, uint64_t offset, uint64_t initial, time_t expiration, uint64_t *value)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>group_key</b> -- key namespace</li> <li><b>group_key_length</b> -- length of the key namespace without any terminating zero</li> <li><b>key</b> -- the key</li> <li><b>key_length</b> -- length of the key without any terminating zero</li> <li><b>offset</b> -- offset to increment/decrement</li> <li><b>initial</b> -- initial value if <b>key</b> does not exist and <b>expiration</b> is not <b>MEMCACHED_EXPIRATION_NOT_ADD</b></li> <li><b>expiration</b> -- expiration as a unix timestamp or as relative expiration time in seconds</li> <li><b>value</b> -- the resulting value after initialization/increment/decrement</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> servers have the ability to increment and decrement keys (overflow and underflow are not detected). This gives you the ability to use memcached to generate shared sequences of values.</p>
<p><b>memcached_increment()</b> takes a <b>key</b> and <b>key_length</b> and increments the value by the <b>offset</b> passed to it. The value is then returned via the uint32_t <b>value</b> pointer you pass to it.</p>
<p><b>memcached_decrement()</b> takes a <b>key</b> and <b>key_length</b> and decrements the value by the <b>offset</b> passed to it. The value is then returned via the uint32_t <b>value</b> pointer you pass to it.</p>
<p><b>memcached_increment_with_initial()</b> takes a <b>key</b> and <b>key_length</b> and increments the value by the <b>offset</b> passed to it. If the object specified by <b>key</b> does not exist, one of two things may happen: If the <b>expiration</b> value is <b>MEMCACHED_EXPIRATION_NOT_ADD</b> &lt;#c.MEMCACHED_EXPIRATION_NOT_ADD&gt;, the operation will fail. For all other <b>expiration</b> values, the operation will succeed by seeding the value for that key with a initial value to expire with the provided expiration time. The <b>flags</b> will be set to zero. The value is then returned via the uint32_t <b>value</b> pointer you pass to it. <b>memcached_increment_with_initial</b> is only available when using the binary protocol.</p>
<p><b>memcached_decrement_with_initial()</b> takes a <b>key</b> and <b>key_length</b> and decrements the value by the <b>offset</b> passed to it. If the object specified by <b>key</b> does not exist, one of two things may happen: If the <b>expiration</b> value is <b>MEMCACHED_EXPIRATION_NOT_ADD</b> &lt;#c.MEMCACHED_EXPIRATION_NOT_ADD&gt;, the operation will fail. For all other <b>expiration</b> values, the operation will succeed by seeding the value for that key with a initial value to expire with the provided expiration time. The <b>flags</b> will be set to zero. The value is then returned via the uint32_t <b>value</b> pointer you pass to it. <b>memcached_decrement_with_initial()</b> is only available when using the binary protocol.</p>
<p><b>memcached_increment_by_key()</b>, <b>memcached_decrement_by_key()</b>, <b>memcached_increment_with_initial_by_key()</b>, and <b>memcached_decrement_with_initial_by_key()</b> are master key equivalents of the above.</p> <h2>RETURN VALUE</h2>
<p>A value of type <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; is returned. On success that value will be <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt;. Use <b>memcached_strerror()</b> &lt;#_CPPv418memcached_strerrorP12memcached_st18memcached_return_t&gt; to translate this value to a printable string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
