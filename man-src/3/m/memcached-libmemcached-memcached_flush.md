---
title: "Memcached::libmemcached::memcached_flush(3)"
name: "memcached-libmemcached-memcached_flush"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_flush/"
description: "memcached_flush – wipe contents of memcached servers"
---

<p>memcached_flush – wipe contents of memcached servers</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_return_t
    memcached_flush (memcached_st *ptr,
                     time_t expiration);</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_flush()</b> is used to wipe clean the contents of <b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) servers. It will either do this immediately or expire the content based on the expiration time passed to the method (a value of zero causes an immediate flush). The operation is not atomic to multiple servers, just atomic to a single server. That is, it will flush the servers in the order that they were added.</p> <h2>RETURN</h2>
<p>A value of type &quot;memcached_return_t&quot; is returned On success that value will be &quot;MEMCACHED_SUCCESS&quot;. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
