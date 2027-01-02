---
title: "Memcached::libmemcached::memcached_memory_allocators(3)"
name: "memcached-libmemcached-memcached_memory_allocators"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_memory_allocators/"
description: "memcached_set_memory_allocators, memcached_get_memory_allocators, memcached_set_memory_allocators_context – Manage memory allocator functions"
---

<p>memcached_set_memory_allocators, memcached_get_memory_allocators, memcached_set_memory_allocators_context – Manage memory allocator functions</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_return_t
    memcached_set_memory_allocators (memcached_st *ptr,
                                     memcached_malloc_fn mem_malloc,
                                     memcached_free_fn mem_free,
                                     memcached_realloc_fn mem_realloc,
                                     memcached_calloc_fn mem_calloc,
                                     void *context);
  void
    memcached_get_memory_allocators (memcached_st *ptr,
                                     memcached_malloc_fn *mem_malloc,
                                     memcached_free_fn *mem_free,
                                     memcached_realloc_fn *mem_realloc,
                                     memcached_calloc_fn *mem_calloc);
  void * 
    memcached_get_memory_allocators_context(const memcached_st *ptr);
  void *
    (*memcached_malloc_fn) (memcached_st *ptr, const size_t size,
                            void *context);
  void *
    (*memcached_realloc_fn) (memcached_st *ptr, void *mem,
                             const size_t size,
                             void *context);
  void
    (*memcached_free_fn) (memcached_st *ptr, void *mem,
                          void *context);
  void *
  (*memcached_calloc_fn) (memcached_st *ptr,
                          size_t nelem,
                          const size_t elsize,
                          void *context);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) allows you to specify your own memory allocators optimized for your application.</p>
<p><b>memcached_set_memory_allocators()</b> is used to set the memory allocators used by the memcached instance specified by ptr. Please note that you cannot override only one of the memory allocators, you have to specify a complete new set if you want to override one of them. All of the memory allocation functions should behave as specified in the C99 standard. Specify NULL as all functions to reset them to the default values.</p>
<p><b>memcached_get_memory_allocators()</b> is used to get the currently used memory allocators by a mamcached handle.</p>
<p><b>memcached_get_memory_allocators_context()</b> returns the void * that was passed in during the call to <b>memcached_set_memory_allocators()</b>.</p>
<p>The first argument to the memory allocator functions is a pointer to a memcached structure, the is passed as const and you will need to clone it in order to make use of any operation which would modify it.</p> <h2>NOTES</h2>
<p>In version 0.38 all functions were modified to have a context void pointer passed to them. This was so that customer allocators could have their own space for memory.</p> <h2>RETURN</h2>
<p><b>memcached_set_memory_allocators()</b> return MEMCACHED_SUCCESS upon success, and MEMCACHED_FAILURE if you don't pass a complete set of function pointers.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Trond Norbye, &lt;trond.norbye@gmail.com&gt; Brian Aker, &lt;brian@tangent.orf&lt;gt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_get_user_data/">memcached_get_user_data</a></b>(3) <b><a href="/docs/linux/man/3-memcached_set_user_data/">memcached_set_user_data</a></b>(3)</p>
