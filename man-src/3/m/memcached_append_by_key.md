---

title: "memcached_append_by_key(3)"
name: "memcached_append_by_key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_append_by_key/"
description: "memcached_append_by_key – Appending to or Prepending Data"
---

<p>memcached_append_by_key – Appending to or Prepending Data</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached-1.0/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t memcached_prepend(memcached_st *ptr, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t memcached_append(memcached_st *ptr, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t memcached_prepend_by_key(memcached_st *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t memcached_append_by_key(memcached_st *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, const char *value, size_t value_length, time_t expiration, uint32_t flags)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> struct</li> <li><b>group_key</b> -- key namespace</li> <li><b>group_key_length</b> -- length of the key namespace without any terminating zero</li> <li><b>key</b> -- the key</li> <li><b>key_length</b> -- length of the key without any terminating zero</li> <li><b>value</b> -- the value to append/prepend</li> <li><b>value_length</b> -- the length of the value without any terminating zero</li> <li><b>expiration</b> -- expiration as a unix timestamp or as relative expiration time in seconds</li> <li><b>flags</b> -- 16 bit flags</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_prepend()</b> and memcached_append are used to modify information on a server. All methods take a <b>key</b>, and <b>key_length</b> to store the object. Keys are currently limited to 250 characters when using either a version of memcached which is 1.4 or below, or when using the text protocol. You must supply both a value and a length. Optionally you may set an expiration time for the object and a 16 bit value (it is meant to be used as a bitmap). <b>flags</b> is a 4 byte space that is stored along the main value. Many sub libraries make use of this field, so in most cases users should avoid making use of it.</p>
<p><b>memcached_prepend()</b> places a segment of data before the last piece of data stored. Currently expiration and key are not used in the server.</p>
<p><b>memcached_append()</b> places a segment of data at the end of the last piece of data stored. Currently expiration and key are not used in the server.</p>
<p><b>memcached_prepend_by_key()</b> and <b>memcached_append_by_key()</b> methods both behave in a similar manner as the non key methods. The difference is that they use their group_key parameter to map objects to particular servers.</p>
<p>If you are looking for performance, <b>memcached_set()</b> with non-blocking IO is the fastest way to store data on the server.</p>
<p>All of the above functions are tested with the <b>MEMCACHED_BEHAVIOR_USE_UDP</b> behavior enabled. However, when using these operations with this behavior on, there are limits to the size of the payload being sent to the server. The reason for these limits is that the Memcached Server does not allow multi-datagram requests and the current server implementation sets a datagram size to 1400 bytes. Due to protocol overhead, the actual limit of the user supplied data is less than 1400 bytes and depends on the protocol in use as, well as the operation being executed. When running with the binary protocol, <b>MEMCACHED_BEHAVIOR_BINARY_PROTOCOL</b>, the size of the key,value, flags and expiry combined may not exceed 1368 bytes. When running with the ASCII protocol, the exact limit fluctuates depending on which function is being executed and whether the function is a cas operation or not. For non-cas ASCII set operations, there are at least 1335 bytes available to split among the key, key_prefix, and value; for cas ASCII operations there are at least 1318 bytes available to split among the key, key_prefix and value. If the total size of the command, including overhead, exceeds 1400 bytes, a <b>MEMCACHED_WRITE_FAILURE</b> will be returned.</p> <h2>RETURN VALUE</h2>
<p>All methods return a value of type <b>memcached_return_t</b>. On success the value will be <b>MEMCACHED_SUCCESS</b>.</p>
<p>Use <b>memcached_strerror()</b> to translate this value to a printable string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_set/">memcached_set</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_add/">memcached_add</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_cas/">memcached_cas</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_replace/">memcached_replace</a>(3)</b></p>
