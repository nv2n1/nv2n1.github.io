---
title: "Memcached::libmemcached::memcached_pool(3)"
name: "memcached-libmemcached-memcached_pool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_pool/"
description: "memcached_pool_create, memcached_pool_destroy, memcached_pool_push, memcached_pool_pop – Manage pools"
---

<p>memcached_pool_create, memcached_pool_destroy, memcached_pool_push, memcached_pool_pop – Manage pools</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcachedutil, -lmemcachedutil)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;libmemcached/memcached_pool.h&gt;
  memcached_pool_st *
    memcached_pool_create(memcached_st* mmc, int initial, int max);
  memcached_st *
    memcached_pool_destroy(memcached_pool_st* pool);
  memcached_st *
    memcached_pool_pop (memcached_pool_st* pool, bool block, memcached_return_t *rc);
  memcached_return_t
    memcached_pool_push(memcached_pool_st* pool, memcached_st *mmc);
  memcached_st *memcached_create (memcached_st *ptr);
  memcached_return_t
    memcached_pool_behavior_set(memcached_pool_st *pool,
                                memcached_behavior_t flag,
                                uint64_t data)
  memcached_return_t
    memcached_pool_behavior_get(memcached_pool_st *pool,
                                memcached_behavior_t flag,
                                uint64_t *value)</code></pre><h2>DESCRIPTION</h2>
<p><b>memcached_pool_create()</b> is used to create a connection pool of objects you may use to remove the overhead of using memcached_clone for short lived &quot;memcached_st&quot; objects. The mmc argument should be an initialised &quot;memcached_st&quot; structure, and a successfull invocation of memcached_pool_create takes full ownership of the variable (until it is released by memcached_pool_destroy). The &quot;initial&quot; argument specifies the initial size of the connection pool, and the &quot;max&quot; argument specifies the maximum size the connection pool should grow to. Please note that the library will allocate a fixed size buffer scaled to the max size of the connection pool, so you should not pass MAXINT or some other large number here.</p>
<p><b>memcached_pool_destroy()</b> is used to destroy the connection pool created with <b>memcached_pool_create()</b> and release all allocated resources. It will return the pointer to the &quot;memcached_st&quot; structure passed as an argument to <b>memcached_pool_create()</b>, and returns the ownership of the pointer to the caller.</p>
<p><b>memcached_pool_pop()</b> is used to grab a connection structure from the connection pool. The block argument specifies if the function should block and wait for a connection structure to be available if we try to exceed the maximum size.</p>
<p><b>memcached_pool_push()</b> is used to return a connection structure back to the pool.</p>
<p><b>memcached_pool_behavior_set()</b> and <b>memcached_pool_behagior_get()</b> is used to get/set behavior flags on all connections in the pool.</p> <h2>RETURN</h2>
<p><b>memcached_pool_create()</b> returns a pointer to the newly created memcached_pool_st structure. On an allocation failure, it returns NULL.</p>
<p><b>memcached_pool_destroy()</b> returns the pointer (and ownership) to the memcached_st structure used to create the pool. If connections are in use it returns NULL.</p>
<p><b>memcached_pool_pop()</b> returns a pointer to a memcached_st structure from the pool (or NULL if an allocation cannot be satisfied).</p>
<p><b>memcached_pool_push()</b> returns MEMCACHED_SUCCESS upon success.</p>
<p><b>memcached_pool_behavior_get()</b> and <b>memcached_pool_behavior_get()</b> returns MEMCACHED_SUCCESS upon success.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Trond Norbye, &lt;trond.norbye@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_create/">memcached_create</a></b>(3) <b><a href="/docs/linux/man/3-memcached_free/">memcached_free</a></b>(3) <b><a href="/docs/linux/man/3-libmemcachedutil/">libmemcachedutil</a></b>(3) <b><a href="/docs/linux/man/3-memcached_behavior_get/">memcached_behavior_get</a></b>(3) <b><a href="/docs/linux/man/3-memcached_behavior_set/">memcached_behavior_set</a></b>(3)</p>
