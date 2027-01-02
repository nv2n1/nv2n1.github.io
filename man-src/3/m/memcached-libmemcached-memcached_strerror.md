---
title: "Memcached::libmemcached::memcached_strerror(3)"
name: "memcached-libmemcached-memcached_strerror"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_strerror/"
description: "memcached_strerror – Get error string"
---

<p>memcached_strerror – Get error string</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  const char *
    memcached_strerror (memcached_st *ptr,
                        memcached_return_t rc);</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_strerror()</b> takes a &quot;memcached_return_t&quot; value and returns a string describing the error.</p>
<p>This string must not be modified by the application.</p>
<p>&quot;memcached_return_t&quot; values are returned from nearly all <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) functions.</p>
<p>&quot;memcached_return_t&quot; values are of an enum type so that you can set up responses with switch/case and know that you are capturing all possible return values.</p> <h2>RETURN</h2>
<p><b>memcached_strerror()</b> returns a string describing a &quot;memcached_return_t&quot; value.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3)</p>
