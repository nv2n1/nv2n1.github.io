---

title: "memcached_cas_by_key(3)"
name: "memcached_cas_by_key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_cas_by_key/"
description: "memcached_cas_by_key – Storing and Replacing Data"
---

<p>memcached_cas_by_key – Storing and Replacing Data</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_cas(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags, uint64_t cas)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_cas_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags, uint64_t cas)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>group_key</b> -- key namespace</li> <li><b>group_key_length</b> -- length of the <b>group_key</b> without any trailing zero</li> <li><b>key</b> -- the key to check</li> <li><b>key_length</b> -- the length of the <b>key</b> without any trailing zero</li> <li><b>value</b> -- the value to set</li> <li><b>value_length</b> -- the length of the <b>value</b> without any trailing zero</li> <li><b>expiration</b> -- expiration time as unix timestamp or relative time in seconds</li> <li><b>flags</b> -- 16 bit flags</li> <li><b>cas</b> -- the <b>cas</b> value to compare</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_cas()</b> overwrites data in the server as long as the <b>cas</b> value is still the same in the server. You can get the <b>cas</b> value of a result by calling <b>memcached_result_cas()</b> &lt;#_CPPv420memcached_result_casPK19memcached_result_st&gt; on a <b>memcached_result_st</b> &lt;#_CPPv419memcached_result_st&gt; structure.</p>
<p><b>memcached_cas_by_key()</b> method behaves in a similar way as the non key methods. The difference is that it uses the <b>group_key</b> parameter to map objects to particular servers.</p>
<p><b>memcached_cas()</b> is tested with the <b>MEMCACHED_BEHAVIOR_USE_UDP</b> &lt;#_CPPv4N20memcached_behavior_t26MEMCACHED_BEHAVIOR_USE_UDPE&gt; behavior enabled. However, when using these operations with this behavior on, there are limits to the size of the payload being sent to the server. The reason for these limits is that the Memcached Server does not allow multi-datagram requests and the current server implementation sets a datagram size to 1400 bytes. Due to protocol overhead, the actual limit of the user supplied data is less than 1400 bytes and depends on the protocol in use as, well as the operation being executed. When running with the binary protocol, <b>MEMCACHED_BEHAVIOR_BINARY_PROTOCOL</b> &lt;#_CPPv4N20memcached_behavior_t34MEMCACHED_BEHAVIOR_BINARY_PROTOCOLE&gt;, the size of the key,value, flags and expiry combined may not exceed 1368 bytes. When running with the ASCII protocol, the exact limit fluctuates depending on which function is being executed and whether the function is a cas operation or not. For non-cas ASCII set operations, there are at least 1335 bytes available to split among the key, key_prefix, and value; for cas ASCII operations there are at least 1318 bytes available to split among the key, key_prefix and value. If the total size of the command, including overhead, exceeds 1400 bytes, a <b>MEMCACHED_WRITE_FAILURE</b> &lt;#_CPPv4N18memcached_return_t23MEMCACHED_WRITE_FAILUREE&gt; will be returned.</p> <h2>RETURN VALUE</h2>
<p>All methods return a value of type <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt;. On success the value will be <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt;. Use <b>memcached_strerror()</b> &lt;#_CPPv418memcached_strerrorP12memcached_st18memcached_return_t&gt; to translate this value to a printable string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b> <b><a href="/docs/linux/man/3-memcached_set/">memcached_set</a>(3) &lt;https://linux.die.net/man/3/memcached_set&gt;</b> <b><a href="/docs/linux/man/3-memcached_append/">memcached_append</a>(3) &lt;https://linux.die.net/man/3/memcached_append&gt;</b> <b><a href="/docs/linux/man/3-memcached_add/">memcached_add</a>(3) &lt;https://linux.die.net/man/3/memcached_add&gt;</b> <b><a href="/docs/linux/man/3-memcached_prepend/">memcached_prepend</a>(3) &lt;https://linux.die.net/man/3/memcached_prepend&gt;</b> <b><a href="/docs/linux/man/3-memcached_replace/">memcached_replace</a>(3) &lt;https://linux.die.net/man/3/memcached_replace&gt;</b></p>
