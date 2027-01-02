---
title: "Memcached::libmemcached::memcached_auto(3)"
name: "memcached-libmemcached-memcached_auto"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_auto/"
description: "memcached_increment, memcached_decrement, memcached_increment_with_initial, memcached_decrement_with_initial – Manipulate counters"
---

<p>memcached_increment, memcached_decrement, memcached_increment_with_initial, memcached_decrement_with_initial – Manipulate counters</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_return_t
    memcached_increment (memcached_st *ptr, 
                         const char *key, size_t key_length,
                         unsigned int offset,
                         uint64_t *value);
  memcached_return_t
    memcached_decrement (memcached_st *ptr, 
                         const char *key, size_t key_length,
                         unsigned int offset,
                         uint64_t *value);
  memcached_return_t
    memcached_increment_with_initial (memcached_st *ptr,
                                      const char *key,
                                      size_t key_length,
                                      uint64_t offset,
                                      uint64_t initial,
                                      time_t expiration,
                                      uint64_t *value);
  memcached_return_t
    memcached_decrement_with_initial (memcached_st *ptr,
                                      const char *key,
                                      size_t key_length,
                                      uint64_t offset,
                                      uint64_t initial,
                                      time_t expiration,
                                      uint64_t *value);
  memcached_return_t
    memcached_increment_by_key (memcached_st *ptr, 
                                const char *master_key, size_t master_key_length,
                                const char *key, size_t key_length,
                                unsigned int offset,
                                uint64_t *value);
  memcached_return_t
    memcached_decrement_by_key (memcached_st *ptr, 
                                const char *master_key, size_t master_key_length,
                                const char *key, size_t key_length,
                                unsigned int offset,
                                uint64_t *value);
  memcached_return_t
    memcached_increment_with_initial_by_key (memcached_st *ptr,
                                             const char *master_key,
                                             size_t master_key_length,
                                             const char *key,
                                             size_t key_length,
                                             uint64_t offset,
                                             uint64_t initial,
                                             time_t expiration,
                                             uint64_t *value);
  memcached_return_t
    memcached_decrement_with_initial_by_key (memcached_st *ptr,
                                             const char *master_key,
                                             size_t master_key_length,
                                             const char *key,
                                             size_t key_length,
                                             uint64_t offset,
                                             uint64_t initial,
                                             time_t expiration,
                                             uint64_t *value);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) servers have the ability to increment and decrement keys (overflow and underflow are not detected). This gives you the ability to use memcached to generate shared sequences of values.</p>
<p><b>memcached_increment()</b> takes a key and keylength and increments the value by the offset passed to it. The value is then returned via the unsigned int value pointer you pass to it.</p>
<p><b>memcached_decrement()</b> takes a key and keylength and decrements the value by the offset passed to it. The value is then returned via the unsigned int value pointer you pass to it.</p>
<p><b>memcached_increment_with_initial()</b> takes a key and keylength and increments the value by the offset passed to it. If the object specified by key does not exist, one of two things may happen: If the expiration value is MEMCACHED_EXPIRATION_NOT_ADD, the operation will fail. For all other expiration values, the operation will succeed by seeding the value for that key with a initial value to expire with the provided expiration time. The flags will be set to zero.The value is then returned via the unsigned int value pointer you pass to it.</p>
<p><b>memcached_decrement_with_initial()</b> takes a key and keylength and decrements the value by the offset passed to it. If the object specified by key does not exist, one of two things may happen: If the expiration value is MEMCACHED_EXPIRATION_NOT_ADD, the operation will fail. For all other expiration values, the operation will succeed by seeding the value for that key with a initial value to expire with the provided expiration time. The flags will be set to zero.The value is then returned via the unsigned int value pointer you pass to it.</p>
<p><b>memcached_increment_by_key()</b>, <b>memcached_decrement_by_key()</b>, <b>memcached_increment_with_initial_by_key()</b>, and <b>memcached_decrement_with_initial_by_key()</b> are master key equivalents of the above.</p> <h2>RETURN</h2>
<p>A value of type &quot;memcached_return_t&quot; is returned. On success that value will be &quot;MEMCACHED_SUCCESS&quot;. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
