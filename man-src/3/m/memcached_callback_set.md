---

title: "memcached_callback_set(3)"
name: "memcached_callback_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_callback_set/"
description: "memcached_callback_set – libmemcached Documentation"
---

<p>memcached_callback_set – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t memcached_callback_set(memcached_st *ptr, memcached_callback_t flag, const void *data)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> struct</li> <li><b>flag</b> -- <b>memcached_callback_t</b> flag to set</li> <li><b>data</b> -- data corresponding to <b>flag</b></li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> indicating success</dd>
</dl><dl> 
<dt><b>void *memcached_callback_get(memcached_st *ptr, memcached_callback_t flag, memcached_return_t *error)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> struct</li> <li><b>flag</b> -- <b>memcached_callback_t</b> flag to query</li> <li><b>error</b> -- pointer to <b>memcached_return_t</b> indicating success</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>the <b>data</b> previously set</dd>
</dl><dl> 
<dt><b>typedef enum memcached_callback_t memcached_callback_t</b></dt> 

</dl><dl> 
<dt><b>enum memcached_callback_t</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_CLEANUP_FUNCTION</b></dt> 
<dd>When <b>memcached_free()</b> or <b>memcached_reset</b> is called this function will be executed. At the point of its execution all connections are closed. <p>Its signature is:</p> </dd>
</dl><dl> 
<dt><b>typedef memcached_return_t (*memcached_cleanup_fn)(const memcached_st *ptr)</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_CLONE_FUNCTION</b></dt> 
<dd>When <b>memcached_clone()</b> is called this function will be executed. <p>Its signature is:</p> </dd>
</dl><dl> 
<dt><b>typedef memcached_return_t (*memcached_clone_fn)(memcached_st *destination, const memcached_st *source)</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_PREFIX_KEY</b></dt> 
<dd>See <b>MEMCACHED_CALLBACK_NAMESPACE</b>.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_NAMESPACE</b></dt> 
<dd>You can set a value which will be used to create a domain for your keys. The value specified here will be prefixed to each of your keys. The value can not be greater then <b>MEMCACHED_MAX_NAMESPACE</b> - 1 and will reduce <b>MEMCACHED_MAX_KEY</b> by the value of your key. <p>The prefix key is only applied to the primary key, not the master key. <b>MEMCACHED_FAILURE</b> will be returned if no key is set. In the case of a key which is too long, <b>MEMCACHED_BAD_KEY_PROVIDED</b> will be returned.</p> <p>If you set a value with the value being NULL then the prefix key is disabled.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_USER_DATA</b></dt> 
<dd>This allows you to store a pointer to a specific piece of data. This can be retrieved from inside of <b>memcached_fetch_execute()</b>. Cloning a <b>memcached_st</b> will copy the pointer to the clone.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_MALLOC_FUNCTION</b></dt> 
<dd>Deprecated since version &lt;0.32: Use <b>memcached_set_memory_allocators()</b> instead.  </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_REALLOC_FUNCTION</b></dt> 
<dd>Deprecated since version &lt;0.32: Use <b>memcached_set_memory_allocators()</b> instead.  </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_FREE_FUNCTION</b></dt> 
<dd>Deprecated since version &lt;0.32: Use <b>memcached_set_memory_allocators()</b> instead.  </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_GET_FAILURE</b></dt> 
<dd>This function implements the read through cache behavior. On failure of retrieval this callback will be called. <p>You are responsible for populating the result object provided. This result object will then be stored in the server and returned to the calling process.</p> <p>You must clone the <b>memcached_st</b> in order to make use of it. The value will be stored only if you return <b>MEMCACHED_SUCCESS</b> or <b>MEMCACHED_BUFFERED</b>. Returning <b>MEMCACHED_BUFFERED</b> will cause the object to be buffered and not sent immediately (if this is the default behavior based on your connection setup this will happen automatically).</p> <p>The prototype for this is:</p> </dd>
</dl><dl> 
<dt><b>typedef memcached_return_t (*memcached_trigger_key)(memcached_st *ptr, char *key, size_t key_length, memcached_result_st *result)</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_DELETE_TRIGGER</b></dt> 
<dd>This function implements a trigger upon successful deletion of a key. The <b>memcached_st</b> structure will need to be cloned in order to make use of it. <p>The prototype for this is:</p> </dd>
</dl><dl> 
<dt><b>typedef memcached_return_t (*memcached_trigger_delete_key)(memcached_st *ptr, char *key, size_t key_length)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> can have callbacks set key execution points. These either provide function calls at points in the code, or return pointers to structures for particular usages.</p>
<p><b>memcached_callback_get()</b> takes a callback flag and returns the structure or function set by <b>memcached_callback_set()</b>.</p>
<p><b>memcached_callback_set()</b> changes the function/structure assigned by a callback flag. No connections are reset.</p>
<p>You can use <b>MEMCACHED_CALLBACK_USER_DATA</b> to provide custom context if required for any of the callbacks.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_callback_get()</b> returns the function or structure that was provided. Upon error, nothing is set, NULL is returned, and the <b>memcached_return_t</b> argument is set to <b>MEMCACHED_FAILURE</b>.</p>
<p><b>memcached_callback_set()</b> returns <b>MEMCACHED_SUCCESS</b> upon successful setting, otherwise <b>MEMCACHED_FAILURE</b> on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3)</b></p>
