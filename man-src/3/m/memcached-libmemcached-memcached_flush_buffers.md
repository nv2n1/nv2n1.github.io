---
title: "Memcached::libmemcached::memcached_flush_buffers(3)"
name: "memcached-libmemcached-memcached_flush_buffers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_flush_buffers/"
description: "memcached_flush_buffers – Flush buffers and send buffered commands"
---

<p>memcached_flush_buffers – Flush buffers and send buffered commands</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_return_t
    memcached_flush_buffers (memcached_st *ptr);</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_flush_buffers()</b> is used in conjunction with MEMCACHED_BEHAVIOR_BUFFER_REQUESTS (see <b><a href="/docs/linux/man/3-memcached_behavior/">memcached_behavior</a></b>(3)) to flush all buffers by sending the buffered commands to the server for processing.</p> <h2>RETURN</h2>
<p>A value of type &quot;memcached_return_t&quot; is returned On success that value will be &quot;MEMCACHED_SUCCESS&quot;. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Trond Norbye, &lt;trond.norbye@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3) <b><a href="/docs/linux/man/3-memcached_behavior/">memcached_behavior</a></b>(3)</p>
