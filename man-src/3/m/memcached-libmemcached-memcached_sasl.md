---
title: "Memcached::libmemcached::memcached_sasl(3)"
name: "memcached-libmemcached-memcached_sasl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_sasl/"
description: "memcached_set_sasl_callbacks, memcached_get_sasl_callbacks, memcached_sasl_set_auth_data, memcached_destroy_sasl_auth_data – SASL support"
---

<p>memcached_set_sasl_callbacks, memcached_get_sasl_callbacks, memcached_sasl_set_auth_data, memcached_destroy_sasl_auth_data – SASL support</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  void memcached_set_sasl_callbacks(memcached_st *ptr,
                                    const sasl_callback_t *callbacks)
  const sasl_callback_t *memcached_get_sasl_callbacks(memcached_st *ptr)
  memcached_return memcached_set_sasl_auth_data(memcached_st *ptr,
                                                const char *username,
                                                const char *password)
  memcached_return memcached_destroy_sasl_auth_data(memcached_st *ptr)</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) allows you to plug in your own callbacks function used by libsasl to perform SASL authentication.</p>
<p>Please note that SASL requires the memcached binary protocol, and you have to specify the callbacks before you connect to the server.</p>
<p><b>memcached_set_sasl_auth_data()</b> is a helper function for you defining the basic functionality for you, but it will store the username and password in memory. If you choose to use this method you have to call memcached_destroy_sasl_auth_data before calling memcached_free to avoid a memory leak. You should NOT call memcached_destroy_sasl_auth_data if you specify your own callback function with <b>memcached_set_sasl_callbacks()</b>.</p>
<p>You as a client user have to initialize libsasl by using sasl_client_init before enabling it in libmemcached, and you have to shut down libsasl by calling <b>sasl_done()</b> when you are done using SASL from libmemcached.</p> <h2>RETURN</h2>
<p><b>memcached_get_sasl_callbacks()</b> returns the callbacks currently used by this memcached handle. <b>memcached_get_sasl_set_auth_data()</b> returns MEMCACHED_SUCCESS upon success.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://libmemcached.org/&gt;</p> <h2>AUTHOR</h2>
<p>Trond Norbye, &lt;trond.norbye@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3)</p>
