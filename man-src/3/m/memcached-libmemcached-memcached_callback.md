---
title: "Memcached::libmemcached::memcached_callback(3)"
name: "memcached-libmemcached-memcached_callback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_callback/"
description: "memcached_callback_get, memcached_callback_set – Get and set a callback"
---

<p>memcached_callback_get, memcached_callback_set – Get and set a callback</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  memcached_return_t 
    memcached_callback_set (memcached_st *ptr, 
                            memcached_callback_t flag, 
                            void *data);
  void *
    memcached_callback_get (memcached_st *ptr, 
                            memcached_callback_t flag,
                            memcached_return_t *error);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) can have callbacks set key execution points. These either provide function calls at points in the code, or return pointers to structures for particular usages.</p>
<p><b>memcached_callback_get()</b> takes a callback flag and returns the structure or function set by <b>memcached_callback_set()</b>.</p>
<p><b>memcached_callback_set()</b> changes the function/structure assigned by a callback flag. No connections are reset.</p>
<p>You can use MEMCACHED_CALLBACK_USER_DATA to provide custom context if required for any of the callbacks</p>
<dl> 
<dt>MEMCACHED_CALLBACK_CLEANUP_FUNCTION</dt> 
<dd>When <b>memcached_delete()</b> is called this function will be executed. At the point of its execution all connections have been closed.</dd> 
<dt>MEMCACHED_CALLBACK_CLONE_FUNCTION</dt> 
<dd>When <b>memcached_delete()</b> is called this function will be executed. At the point of its execution all connections have been closed.</dd> 
<dt>MEMCACHED_CALLBACK_PREFIX_KEY</dt> 
<dd>You can set a value which will be used to create a domain for your keys. The value specified here will be prefixed to each of your keys. The value can not be greater then MEMCACHED_PREFIX_KEY_MAX_SIZE - 1 and will reduce MEMCACHED_MAX_KEY by the value of your key. The prefix key is only applied to the primary key, not the master key. MEMCACHED_FAILURE will be returned if no key is set. In the case of a key which is too long MEMCACHED_BAD_KEY_PROVIDED will be returned.</dd> 
<dt>MEMCACHED_CALLBACK_USER_DATA</dt> 
<dd>This allows you to store a pointer to a specifc piece of data. This can be retrieved from inside of <b>memcached_fetch_execute()</b>. Cloning a memcached_st will copy the pointer to the clone.</dd> 
<dt>MEMCACHED_CALLBACK_MALLOC_FUNCTION</dt> 
<dd>DEPRECATED: use memcached_set_memory_allocators instead.</dd> 
<dt>MEMCACHED_CALLBACK_REALLOC_FUNCTION</dt> 
<dd>DEPRECATED: use memcached_set_memory_allocators instead.</dd> 
<dt>MEMCACHED_CALLBACK_FREE_FUNCTION</dt> 
<dd>DEPRECATED: use memcached_set_memory_allocators instead.</dd> 
<dt>MEMCACHED_CALLBACK_GET_FAILURE</dt> 
<dd>This function implements the read through cache behavior. On failure of retrieval this callback will be called. You are responsible for populating the result object provided. This result object will then be stored in the server and returned to the calling process. You must clone the memcached_st in order to make use of it. The value will be stored only if you return MEMCACHED_SUCCESS or MEMCACHED_BUFFERED. Returning MEMCACHED_BUFFERED will cause the object to be buffered and not sent immediately (if this is the default behavior based on your connection setup this will happen automatically). <p>The prototype for this is: memcached_return_t (*memcached_trigger_key)(memcached_st *ptr, char *key, size_t key_length, memcached_result_st *result);</p> </dd> 
<dt>MEMCACHED_CALLBACK_DELETE_TRIGGER</dt> 
<dd>This function implements a trigger upon successful deletion of a key. The memcached_st structure will need to be cloned in order to make use of it. <p>The prototype for this is: typedef memcached_return_t (*memcached_trigger_delete_key)(memcached_st *ptr, char *key, size_t key_length);</p> </dd>
</dl> <h2>RETURN</h2>
<p><b>memcached_callback_get()</b> return the function or structure that was provided. Upon error, nothing is set, null is returned, and the memcached_return_t argument is set to MEMCACHED_FAILURE.</p>
<p><b>memcached_callback_set()</b> returns MEMCACHED_SUCCESS upon successful setting, otherwise MEMCACHED_FAILURE on error.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
