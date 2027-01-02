---
title: "Memcached::libmemcached::memcached_delete(3)"
name: "memcached-libmemcached-memcached_delete"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_delete/"
description: "memcached_delete – Delete a key"
---

<p>memcached_delete – Delete a key</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_return_t
    memcached_delete (memcached_st *ptr,
                      const char *key, size_t key_length,
                      time_t expiration);
  memcached_return_t
  memcached_delete_by_key (memcached_st *ptr,
                           const char *master_key, size_t master_key_length,
                           const char *key, size_t key_length,
                           time_t expiration);</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_delete()</b> is used to delete a particular key. <b>memcached_delete_by_key()</b> works the same, but it takes a master key to find the given value.</p>
<p>Expiration works by placing the item into a delete queue, which means that it won't possible to retrieve it by the &quot;get&quot; command, but &quot;add&quot; and &quot;replace&quot; command with this key will also fail (the &quot;set&quot; command will succeed, however). After the time passes, the item is finally deleted from server memory.</p>
<p>Please note the the Danga memcached server removed support for expiration in the 1.4 version.</p> <h2>RETURN</h2>
<p>A value of type &quot;memcached_return_t&quot; is returned On success that value will be &quot;MEMCACHED_SUCCESS&quot;. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p>
<p>If you are using the non-blocking mode of the library, success only means that the message was queued for delivery.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
