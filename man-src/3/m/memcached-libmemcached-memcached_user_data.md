---
title: "Memcached::libmemcached::memcached_user_data(3)"
name: "memcached-libmemcached-memcached_user_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_user_data/"
description: "memcached_set_user_data, memcached_get_user_data – Manage user specific data"
---

<p>memcached_set_user_data, memcached_get_user_data – Manage user specific data</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  void *memcached_get_user_data (memcached_st *ptr);
  void *memcached_set_user_data (memcached_st *ptr, void *data);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) allows you to store a pointer to a user specific data inside the memcached_st structure.</p>
<p><b>memcached_set_user_data()</b> is used to set the user specific data in the memcached_st structure.</p>
<p><b>memcached_get_user_data()</b> is used to retrieve the user specific data in the memcached_st structure.</p> <h2>RETURN</h2>
<p><b>memcached_set_user_data()</b> returns the previous value of the user specific data.</p>
<p><b>memcached_get_user_data()</b> returns the current value uf the user specific data.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Trond Norbye, &lt;trond.norbye@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3)</p>
