---

title: "memcached_replace_by_key(3)"
name: "memcached_replace_by_key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_replace_by_key/"
description: "memcached_replace_by_key – Storing and Replacing Data"
---

<p>memcached_replace_by_key – Storing and Replacing Data</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_set(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_add(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_replace(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_set_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_add_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_replace_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>memcached_set()</b>, <b>memcached_add()</b>, and <b>memcached_replace()</b> are all used to store information on the server. All methods take a key, and its length to store the object. Keys are currently limited to 250 characters when using either a version of <b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> which is 1.4 or below, or when using the text protocol. You must supply both a value and a length. Optionally you store the object. Keys are currently limited to 250 characters by the <a href="/docs/linux/man/1-memcached/">memcached</a>(1) server. You must supply both a value and a length. Optionally you may test an expiration time for the object and a 16 byte value (it is meant to be used as a bitmap). &quot;flags&quot; is a 4byte space that is stored alongside of the main value. Many sub libraries make use of this field, so in most cases users should avoid making use of it.</p>
<p><b>memcached_set()</b> will write an object to the server. If an object already exists it will overwrite what is in the server. If the object does not exist it will be written. If you are using the non-blocking mode this function will always return true unless a network error occurs.</p>
<p><b>memcached_replace()</b> replaces an object on the server. If the object is not found on the server an error occurs.</p>
<p><b>memcached_add()</b> adds an object to the server. If the object is found on the server an error occurs, otherwise the value is stored.</p>
<p><b>memcached_set_by_key()</b>, <b>memcached_add_by_key()</b>, and <b>memcached_replace_by_key()</b> methods all behave in a similar method as the non key methods. The difference is that they use their group_key parameter to map objects to particular servers.</p>
<p>If you are looking for performance, <b>memcached_set()</b> with non-blocking IO is the fastest way to store data on the server.</p>
<p>All of the above functions are tested with the <b>MEMCACHED_BEHAVIOR_USE_UDP</b> &lt;#_CPPv4N20memcached_behavior_t26MEMCACHED_BEHAVIOR_USE_UDPE&gt; behavior enabled. However, when using these operations with this behavior on, there are limits to the size of the payload being sent to the server. The reason for these limits is that the Memcached Server does not allow multi-datagram requests and the current server implementation sets a datagram size to 1400 bytes. Due to protocol overhead, the actual limit of the user supplied data is less than 1400 bytes and depends on the protocol in use, as well as the operation being executed. When running with the binary protocol, <b>MEMCACHED_BEHAVIOR_BINARY_PROTOCOL</b> &lt;#_CPPv4N20memcached_behavior_t34MEMCACHED_BEHAVIOR_BINARY_PROTOCOLE&gt;, the size of the key,value, flags and expiry combined may not exceed 1368 bytes. When running with the ASCII protocol, the exact limit fluctuates depending on which function is being executed and whether the function is a cas operation or not. For non-cas ASCII set operations, there are at least 1335 bytes available to split among the key, key_prefix, and value; for cas ASCII operations there are at least 1318 bytes available to split among the key, key_prefix and value. If the total size of the command, including overhead, exceeds 1400 bytes, a <b>MEMCACHED_WRITE_FAILURE</b> &lt;#_CPPv4N18memcached_return_t23MEMCACHED_WRITE_FAILUREE&gt; will be returned.</p> <h2>RETURN VALUE</h2>
<p>All methods return a value of type <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt;.</p>
<p>On success the value will be <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt;. Use <b>memcached_strerror()</b> &lt;#_CPPv418memcached_strerrorP12memcached_st18memcached_return_t&gt; to translate this value to a printable string.</p>
<p>For <b>memcached_replace()</b> and <b>memcached_add()</b>, <b>MEMCACHED_NOTSTORED</b> &lt;#_CPPv4N18memcached_return_t19MEMCACHED_NOTSTOREDE&gt; is a legitimate error in the case of a collision.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b> <b><a href="/docs/linux/man/3-memcached_prepend/">memcached_prepend</a>(3) &lt;https://linux.die.net/man/3/memcached_prepend&gt;</b> <b><a href="/docs/linux/man/3-memcached_append/">memcached_append</a>(3) &lt;https://linux.die.net/man/3/memcached_append&gt;</b> <b><a href="/docs/linux/man/3-memcached_cas/">memcached_cas</a>(3) &lt;https://linux.die.net/man/3/memcached_cas&gt;</b></p>
