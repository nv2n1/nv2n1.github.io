---
title: "Memcached::libmemcached::memcached_result_st(3)"
name: "memcached-libmemcached-memcached_result_st"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_result_st/"
description: "Memcached::libmemcached::memcached_result_st – Work with memcached_result_st"
---

<p>memcached_result_create, memcached_result_free, memcached_result_key_value, memcached_result_key_length, memcached_result_value, memcached_result_length, memcached_result_flags, memcached_result_cas – Work with memcached_result_st</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_result_st *
    memcached_result_create (memcached_st *ptr,
                             memcached_result_st *result);
  void memcached_result_free (memcached_result_st *result);
  const char * memcached_result_key_value (memcached_result_st *result);
  size_t memcached_result_key_length (const memcached_result_st *result);
  const char *memcached_result_value (memcached_result_st *ptr);
  size_t memcached_result_length (const memcached_result_st *ptr);
  uint32_t memcached_result_flags (const memcached_result_st *result)
  uint64_t memcached_result_cas (const memcached_result_st *result);
  memcached_return_t
    memcached_result_set_value (memcached_result_st *ptr,
                                const char *value, size_t length)
  void memcached_result_set_flags (memcached_result_st *ptr, uint32_t flags)
  void memcached_result_set_expiration (memcached_result_st *ptr, time_t)</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) can optionally return a memcached_result_st which acts as a result object. The result objects have added benefits over the character pointer returns in that they are forward compatible with new return items that future memcached servers may implement (the best current example of this is the CAS return item). The structures can also be reused which will save on calls to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3). It is suggested that you use result objects over char * return functions.</p>
<p>The structure of memcached_result_st has been encapsulated, you should not write code to directly access members of the structure.</p>
<p><b>memcached_result_create()</b> will either allocate memory for a memcached_result_st or will initialize a structure passed to it.</p>
<p><b>memcached_result_free()</b> will deallocate any memory attached to the structure. If the structure was also alloacted, it will deallocate it.</p>
<p><b>memcached_result_key_value()</b> returns the key value associated with the current result object.</p>
<p><b>memcached_result_key_length()</b> returns the key length associated with the current result object.</p>
<p><b>memcached_result_value()</b> returns the result value associated with the current result object.</p>
<p><b>memcached_result_length()</b> returns the result length associated with the current result object.</p>
<p><b>memcached_result_flags()</b> returns the flags associated with the current result object.</p>
<p><b>memcached_result_cas()</b> returns the cas associated with the current result object. This value will only be available if the server supports it.</p>
<p><b>memcached_result_set_value()</b> takes a byte array and a size and sets the result to this value. This function is used for trigger responses.</p>
<p>void <b>memcached_result_set_flags()</b> takes a result structure and stores a new value for the flags field.</p>
<p>void memcached_result_set_expiration(A) takes a result structure and stores a new value for the expiration field (this is only used by read through triggers).</p>
<p>You may wish to avoid using <b><a href="/docs/linux/man/3-memcached_result_create/">memcached_result_create</a></b>(3) with a stack based allocation. The most common issues related to ABI safety involve heap allocated structures.</p> <h2>RETURN</h2>
<p>Varies, see particular functions. All structures must have <b>memcached_result_free()</b> called on them for cleanup purposes. Failure to do this will result in leaked memory.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
