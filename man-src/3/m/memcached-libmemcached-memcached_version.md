---
title: "Memcached::libmemcached::memcached_version(3)"
name: "memcached-libmemcached-memcached_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_version/"
description: "memcached_lib_version, memcached_version – Get library version"
---

<p>memcached_lib_version, memcached_version – Get library version</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  const char *
    memcached_lib_version (void) 
  memcached_return_t
    memcached_version (memcached_st *ptr)</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_lib_version()</b> is used to return a simple version string representing the libmemcached version (version of the client library, not server)</p>
<p><b>memcached_version()</b> is used to set the major, minor, and micro versions of each memcached server being used by the memcached_st connection structure. It returns the memcached server return code.</p> <h2>RETURN</h2>
<p>A string with the version of libmemcached driver is returned from <b>memcached_lib_version()</b></p>
<p>A value of type &quot;memcached_return_t&quot; is returned from <b>memcached_version()</b> On success that value will be &quot;MEMCACHED_SUCCESS&quot;. If called with the &quot;MEMCACHED_BEHAVIOR_USE_UDP&quot; behavior set, the value &quot;MEMCACHED_NOT_SUPPORTED&quot; will be returned. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
