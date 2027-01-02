---
title: "Memcached::libmemcached::memcached_dump(3)"
name: "memcached-libmemcached-memcached_dump"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_dump/"
description: "memcached_dump – get a list of keys found on memcached servers"
---

<p>memcached_dump – get a list of keys found on memcached servers</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_return_t
    memcached_dump (memcached_st *ptr, 
                    memcached_dump_fn *function, 
                    void *context, 
                    uint32_t number_of_callbacks);
  typedef memcached_return_t (*memcached_dump_fn)(memcached_st *ptr,  
                                                  const char *key, 
                                                  size_t key_length, 
                                                  void *context);</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_dump()</b> is used to get a list of keys found <b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) servers. Because <b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) does not guarantee to dump all keys you can not assume you have fetched all keys from the server. The function takes an array of callbacks that it will use to execute on keys as they are found.</p>
<p>Currently the binar protocol is not supported.</p> <h2>RETURN</h2>
<p>A value of type &quot;memcached_return_t&quot; is returned On success that value will be &quot;MEMCACHED_SUCCESS&quot;. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
