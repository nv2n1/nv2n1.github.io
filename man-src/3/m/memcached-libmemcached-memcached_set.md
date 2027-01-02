---
title: "Memcached::libmemcached::memcached_set(3)"
name: "memcached-libmemcached-memcached_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_set/"
description: "memcached_set, memcached_add, memcached_replace – Store value on server"
---

<p>memcached_set, memcached_add, memcached_replace – Store value on server</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_return_t
    memcached_set (memcached_st *ptr,
                   const char *key, size_t key_length, 
                   const char *value, size_t value_length, 
                   time_t expiration,
                   uint32_t flags);
  memcached_return_t
    memcached_add (memcached_st *ptr,
                   const char *key, size_t key_length,
                   const char *value, size_t value_length, 
                   time_t expiration,
                   uint32_t flags);
  memcached_return_t
    memcached_replace (memcached_st *ptr,
                       const char *key, size_t key_length,
                       const char *value, size_t value_length, 
                       time_t expiration,
                       uint32_t flags);
  memcached_return_t 
    memcached_prepend(memcached_st *ptr, 
                      const char *key, size_t key_length,
                      const char *value, size_t value_length, 
                      time_t expiration,
                      uint32_t flags)
  memcached_return_t 
    memcached_append(memcached_st *ptr, 
                     const char *key, size_t key_length,
                      const char *value, size_t value_length, 
                      time_t expiration,
                      uint32_t flags)
  memcached_return_t 
    memcached_cas(memcached_st *ptr, 
                  const char *key, size_t key_length,
                  const char *value, size_t value_length, 
                  time_t expiration,
                  uint32_t flags,
                  uint64_t cas);
  memcached_return_t 
    memcached_set_by_key(memcached_st *ptr, 
                         const char *master_key, size_t master_key_length, 
                         const char *key, size_t key_length, 
                         const char *value, size_t value_length, 
                         time_t expiration,
                         uint32_t flags);
  memcached_return_t 
    memcached_add_by_key(memcached_st *ptr, 
                         const char *master_key, size_t master_key_length,
                         const char *key, size_t key_length,
                         const char *value, size_t value_length, 
                         time_t expiration,
                         uint32_t flags);
  memcached_return_t 
    memcached_replace_by_key(memcached_st *ptr, 
                             const char *master_key, size_t master_key_length,
                             const char *key, size_t key_length,
                             const char *value, size_t value_length, 
                             time_t expiration,
                             uint32_t flags);
  memcached_return_t 
    memcached_prepend_by_key(memcached_st *ptr, 
                             const char *master_key, size_t master_key_length,
                             const char *key, size_t key_length,
                             const char *value, size_t value_length, 
                             time_t expiration,
                             uint32_t flags);
  memcached_return_t 
    memcached_append_by_key(memcached_st *ptr, 
                            const char *master_key, size_t master_key_length,
                            const char *key, size_t key_length,
                            const char *value, size_t value_length, 
                            time_t expiration,
                            uint32_t flags);
  memcached_return_t 
    memcached_cas_by_key(memcached_st *ptr, 
                         const char *master_key, size_t master_key_length,
                         const char *key, size_t key_length,
                         const char *value, size_t value_length, 
                         time_t expiration,
                         uint32_t flags,
                         uint64_t cas);</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_set()</b>, <b>memcached_add()</b>, and <b>memcached_replace()</b> are all used to store information on the server. All methods take a key, and its length to store the object. Keys are currently limited to 250 characters by the <b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) server. You must also supply a value and a length. Optionally you may support an expiration time for the object and a 16 byte value (it is meant to be used as a bitmap).</p>
<p><b>memcached_set()</b> will write an object to the server. If an object already exists it will overwrite what is in the server. If the object does not exist it will be written. If you are using the non-blocking mode this function will always return true unless a network error occurs.</p>
<p><b>memcached_replace()</b> replaces an object on the server. If the object is not found on the server an error occurs.</p>
<p><b>memcached_add()</b> adds an object to the server. If the object is found on the server an error occurs, otherwise the value is stored.</p>
<p><b>memcached_prepend()</b> places a segment of data before the last piece of data stored. Currently expiration and key are not used in the server.</p>
<p><b>memcached_append()</b> places a segment of data at the end of the last piece of data stored. Currently expiration and key are not used in the server.</p>
<p><b>memcached_cas()</b> overwrites data in the server as long as the &quot;cas&quot; value is still the same in the server. You can get the cas value of a result by calling <b>memcached_result_cas()</b> on a <b><a href="/docs/linux/man/3-memcached_result_st/">memcached_result_st</a></b>(3) structure. At the point that this note was written cas is still buggy in memached. Turning on support for it in <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) is optional. Please see <b>memcached_set()</b> for information on how to do this.</p>
<p><b>memcached_set_by_key()</b>, <b>memcached_add_by_key()</b>, <b>memcached_replace_by_key()</b>, <b>memcached_prepend_by_key()</b>, <b>memcached_append_by_key_by_key()</b>, <b>memcached_cas_by_key()</b> methods all behave in a similar method as the non key methods. The difference is that they use their master_key parameter to map objects to particular servers.</p>
<p>If you are looking for performance, <b>memcached_set()</b> with non-blocking IO is the fastest way to store data on the server.</p>
<p>All of the above functions are supported with the &quot;MEMCACHED_BEHAVIOR_USE_UDP&quot; behavior enabled. But when using these operations with this behavior on, there are limits to the size of the payload being sent to the server. The reason for these limits is that the Memcahed Server does not allow multi-datagram requests and the current server implementation sets a datagram size to 1400 bytes. Due to protocol overhead, the actual limit of the user supplied data is less than 1400 bytes and depends on the protocol in use as well as the operation being executed. When running with the binary protocol, &quot; MEMCACHED_BEHAVIOR_BINARY_PROTOCOL&quot;, the size of the key,value, flags and expiry combined may not exceed 1368 bytes. When running with the ASCII protocol, the exact limit fluctuates depending on which function is being executed and whether the function is a cas operation or not. For non-cas ASCII set operations, there are at least 1335 bytes available to split among the key, key_prefix, and value; for cas ASCII operations there are at least 1318 bytes available to split among the key, key_prefix and value. If the total size of the command, including overhead, exceeds 1400 bytes, a &quot;MEMCACHED_WRITE_FAILURE&quot; will be returned.</p> <h2>RETURN</h2>
<p>All methods return a value of type &quot;memcached_return_t&quot;. On success the value will be &quot;MEMCACHED_SUCCESS&quot;. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p>
<p>For <b>memcached_replace()</b> and <b>memcached_add()</b>, &quot;MEMCACHED_NOTSTORED&quot; is a legitmate error in the case of a collision.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b>libmemached</b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
