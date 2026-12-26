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
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_callback_set(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_callback_t flag, const void *data)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>flag</b> -- <b>memcached_callback_t</b> flag to set</li> <li><b>data</b> -- data corresponding to <b>flag</b></li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>void *memcached_callback_get(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_callback_t flag, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>flag</b> -- <b>memcached_callback_t</b> flag to query</li> <li><b>error</b> -- pointer to <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>the <b>data</b> previously set</dd>
</dl><dl> 
<dt><b>typedef enum memcached_callback_t memcached_callback_t</b></dt> 

</dl><dl> 
<dt><b>enum memcached_callback_t</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_CLEANUP_FUNCTION</b></dt> 
<dd>When <b>memcached_free()</b> &lt;#_CPPv414memcached_freeP12memcached_st&gt; or <b>memcached_reset</b> is called this function will be executed. At the point of its execution all connections are closed. <p>Its signature is:</p> </dd>
</dl><dl> 
<dt><b>typedef memcached_return_t &lt;#_CPPv418memcached_return_t&gt; (*memcached_cleanup_fn)(const memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_CLONE_FUNCTION</b></dt> 
<dd>When <b>memcached_clone()</b> &lt;#_CPPv415memcached_cloneP12memcached_stP12memcached_st&gt; is called this function will be executed. <p>Its signature is:</p> </dd>
</dl><dl> 
<dt><b>typedef memcached_return_t &lt;#_CPPv418memcached_return_t&gt; (*memcached_clone_fn)(memcached_st &lt;#_CPPv412memcached_st&gt; *destination, const memcached_st &lt;#_CPPv412memcached_st&gt; *source)</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_PREFIX_KEY</b></dt> 
<dd>See <b>MEMCACHED_CALLBACK_NAMESPACE</b>.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_NAMESPACE</b></dt> 
<dd>You can set a value which will be used to create a domain for your keys. The value specified here will be prefixed to each of your keys. The value can not be greater then <b>MEMCACHED_MAX_NAMESPACE</b> &lt;#c.MEMCACHED_MAX_NAMESPACE&gt; - 1 and will reduce <b>MEMCACHED_MAX_KEY</b> &lt;#c.MEMCACHED_MAX_KEY&gt; by the value of your key. <p>The prefix key is only applied to the primary key, not the master key. <b>MEMCACHED_FAILURE</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_FAILUREE&gt; will be returned if no key is set. In the case of a key which is too long, <b>MEMCACHED_BAD_KEY_PROVIDED</b> &lt;#_CPPv4N18memcached_return_t26MEMCACHED_BAD_KEY_PROVIDEDE&gt; will be returned.</p> <p>If you set a value with the value being NULL then the prefix key is disabled.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_USER_DATA</b></dt> 
<dd>This allows you to store a pointer to a specific piece of data. This can be retrieved from inside of <b>memcached_fetch_execute()</b> &lt;#_CPPv423memcached_fetch_executeP12memcached_stP20memcached_execute_fnPv8uint32_t&gt;. Cloning a <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; will copy the pointer to the clone.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_MALLOC_FUNCTION</b></dt> 
<dd>Deprecated since version &lt;0.32: Use <b>memcached_set_memory_allocators()</b> &lt;#_CPPv431memcached_set_memory_allocatorsP12memcached_st19memcached_malloc_fn17memcached_free_fn20memcached_realloc_fn19memcached_calloc_fnPv&gt; instead.  </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_REALLOC_FUNCTION</b></dt> 
<dd>Deprecated since version &lt;0.32: Use <b>memcached_set_memory_allocators()</b> &lt;#_CPPv431memcached_set_memory_allocatorsP12memcached_st19memcached_malloc_fn17memcached_free_fn20memcached_realloc_fn19memcached_calloc_fnPv&gt; instead.  </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_FREE_FUNCTION</b></dt> 
<dd>Deprecated since version &lt;0.32: Use <b>memcached_set_memory_allocators()</b> &lt;#_CPPv431memcached_set_memory_allocatorsP12memcached_st19memcached_malloc_fn17memcached_free_fn20memcached_realloc_fn19memcached_calloc_fnPv&gt; instead.  </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_GET_FAILURE</b></dt> 
<dd>This function implements the read through cache behavior. On failure of retrieval this callback will be called. <p>You are responsible for populating the result object provided. This result object will then be stored in the server and returned to the calling process.</p> <p>You must clone the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; in order to make use of it. The value will be stored only if you return <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt; or <b>MEMCACHED_BUFFERED</b> &lt;#_CPPv4N18memcached_return_t18MEMCACHED_BUFFEREDE&gt;. Returning <b>MEMCACHED_BUFFERED</b> &lt;#_CPPv4N18memcached_return_t18MEMCACHED_BUFFEREDE&gt; will cause the object to be buffered and not sent immediately (if this is the default behavior based on your connection setup this will happen automatically).</p> <p>The prototype for this is:</p> </dd>
</dl><dl> 
<dt><b>typedef memcached_return_t &lt;#_CPPv418memcached_return_t&gt; (*memcached_trigger_key)(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, char *key, size_t key_length, memcached_result_st &lt;#_CPPv419memcached_result_st&gt; *result)</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_CALLBACK_DELETE_TRIGGER</b></dt> 
<dd>This function implements a trigger upon successful deletion of a key. The <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure will need to be cloned in order to make use of it. <p>The prototype for this is:</p> </dd>
</dl><dl> 
<dt><b>typedef memcached_return_t &lt;#_CPPv418memcached_return_t&gt; (*memcached_trigger_delete_key)(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, char *key, size_t key_length)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> can have callbacks set key execution points. These either provide function calls at points in the code, or return pointers to structures for particular usages.</p>
<p><b>memcached_callback_get()</b> takes a callback flag and returns the structure or function set by <b>memcached_callback_set()</b>.</p>
<p><b>memcached_callback_set()</b> changes the function/structure assigned by a callback flag. No connections are reset.</p>
<p>You can use <b>MEMCACHED_CALLBACK_USER_DATA</b> to provide custom context if required for any of the callbacks.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_callback_get()</b> returns the function or structure that was provided. Upon error, nothing is set, NULL is returned, and the <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; argument is set to <b>MEMCACHED_FAILURE</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_FAILUREE&gt;.</p>
<p><b>memcached_callback_set()</b> returns <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt; upon successful setting, otherwise <b>MEMCACHED_FAILURE</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_FAILUREE&gt; on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
