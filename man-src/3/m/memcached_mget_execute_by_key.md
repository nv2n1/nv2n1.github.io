---

title: "memcached_mget_execute_by_key(3)"
name: "memcached_mget_execute_by_key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_mget_execute_by_key/"
description: "memcached_mget_execute_by_key – Retrieving data from the server"
---

<p>memcached_mget_execute_by_key – Retrieving data from the server</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_result_st &lt;#_CPPv419memcached_result_st&gt; *memcached_fetch_result(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_result_st &lt;#_CPPv419memcached_result_st&gt; *result, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 

</dl><dl> 
<dt><b>char *memcached_get(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, size_t *value_length, uint32_t *flags, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_mget(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *const *keys, const size_t *key_length, size_t number_of_keys)</b></dt> 

</dl><dl> 
<dt><b>char *memcached_get_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, size_t *value_length, uint32_t *flags, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_mget_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *const *keys, const size_t *key_length, size_t number_of_keys)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_fetch_execute(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_execute_fn *callback, void *context, uint32_t number_of_callbacks)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_mget_execute(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *const *keys, const size_t *key_length, size_t number_of_keys, memcached_execute_fn *callback, void *context, uint32_t number_of_callbacks)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_mget_execute_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *group_key, size_t group_key_length, const char *const *keys, const size_t *key_length, size_t number_of_keys, memcached_execute_fn *callback, void *context, uint32_t number_of_callbacks)</b></dt> 

</dl><dl> 
<dt><b>typedef memcached_return_t &lt;#_CPPv418memcached_return_t&gt; (*memcached_execute_fn)(const memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_result_st &lt;#_CPPv419memcached_result_st&gt; *result, void *context)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>memcached_get()</b> is used to fetch an individual value from the server. You must pass in a key and its length to fetch the object. You must supply three pointer variables which will give you the state of the returned object. A <b>uint32_t</b> pointer to contain whatever flags you stored with the value, a <b>size_t</b> pointer which will be filled with size of of the object, and a <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; pointer to hold any error. The object will be returned upon success and NULL will be returned on failure. Any object returned by <b>memcached_get()</b> must be released by the caller application.</p>
<p><b>memcached_mget()</b> is used to select multiple keys at once. For multiple key operations it is always faster to use this function. This function always works asynchronously.</p>
<p>To retrieve data after a successful execution of <b>memcached_mget()</b>, you will need to call <b>memcached_fetch_result()</b>. You should continue to call this function until it returns a NULL (i.e. no more values). If you need to quit in the middle of a <b>memcached_mget()</b> call, you can execute a <b>memcached_quit()</b> &lt;#_CPPv414memcached_quitP12memcached_st&gt;, those this is not required.</p>
<p><b>memcached_fetch_result()</b> is used to fetch an individual value from the server. <b>memcached_mget()</b> must always be called before using this method. You must pass in a key and its length to fetch the object. You must supply three pointer variables which will give you the state of the returned object. A <b>uint32_t</b> pointer to contain whatever flags you stored with the value, a <b>size_t</b> pointer which will be filled with size of of the object, and a <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; pointer to hold any error. The object will be returned upon success and NULL will be returned on failure. <b>MEMCACHED_END</b> &lt;#_CPPv4N18memcached_return_t13MEMCACHED_ENDE&gt; is returned by the *error value when all objects that have been found have been returned. The final value upon <b>MEMCACHED_END</b> &lt;#_CPPv4N18memcached_return_t13MEMCACHED_ENDE&gt; is null.</p>
<p><b>memcached_fetch_result()</b> is used to return a <b>memcached_result_st</b> &lt;#_CPPv419memcached_result_st&gt; structure from a memcached server. The result object is forward compatible with changes to the server. For more information please refer to the <b>memcached_result_st</b> &lt;#_CPPv419memcached_result_st&gt; help. This function will dynamically allocate a result structure for you if you do not pass one to the function.</p>
<p><b>memcached_fetch_execute()</b> is a callback function for result sets. Instead of returning the results to you for processing, it passes each of the result sets to the list of functions you provide. It passes to the function a <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; that can be cloned for use in the called function (it can not be used directly). It also passes a result set which does not need to be freed. Finally it passes a &quot;context&quot;. This is just a pointer to a memory reference you supply the calling function. Currently only one value is being passed to each function call. In the future there will be an option to allow this to be an array.</p>
<p><b>memcached_mget_execute()</b> and <b>memcached_mget_execute_by_key()</b> is similar to <b>memcached_mget()</b>, but it may trigger the supplied callbacks with result sets while sending out the queries. If you try to perform a really large multiget with <b>memcached_mget()</b> you may encounter a deadlock in the OS kernel (it will fail to write data to the socket because the input buffer is full). <b>memcached_mget_execute()</b> solves this problem by processing some of the results before continuing sending out requests. Please note that this function is only available in the binary protocol.</p>
<p><b>memcached_get_by_key()</b> and <b>memcached_mget_by_key()</b> behave in a similar nature as <b>memcached_get()</b> and <b>memcached_mget()</b>. The difference is that they take a master key that is used for determining which server an object was stored if key partitioning was used for storage.</p>
<p>All of the above functions are not tested when the <b>MEMCACHED_BEHAVIOR_USE_UDP</b> &lt;#_CPPv4N20memcached_behavior_t26MEMCACHED_BEHAVIOR_USE_UDPE&gt; has been set. Executing any of these functions with this behavior on will result in <b>MEMCACHED_NOT_SUPPORTED</b> &lt;#_CPPv4N18memcached_return_t23MEMCACHED_NOT_SUPPORTEDE&gt; being returned, or for those functions which do not return a <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt;, the error function parameter will be set to <b>MEMCACHED_NOT_SUPPORTED</b> &lt;#_CPPv4N18memcached_return_t23MEMCACHED_NOT_SUPPORTEDE&gt;.</p> <h2>RETURN VALUE</h2>
<p>All objects retrieved via <b>memcached_get()</b> or <b>memcached_get_by_key()</b> must be freed with <b><a href="/docs/linux/man/3-free/">free</a>(3) &lt;https://linux.die.net/man/3/free&gt;</b>.</p>
<p><b>memcached_get()</b> will return NULL on error. You must look at the value of error to determine what the actual error was.</p>
<p><b>memcached_fetch_execute()</b> return <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt; if all keys were successful. <b>MEMCACHED_NOTFOUND</b> &lt;#_CPPv4N18memcached_return_t18MEMCACHED_NOTFOUNDE&gt; will be returned if no keys at all were found.</p>
<p><b>memcached_fetch_result()</b> sets error to <b>MEMCACHED_END</b> &lt;#_CPPv4N18memcached_return_t13MEMCACHED_ENDE&gt; upon successful conclusion. <b>MEMCACHED_NOTFOUND</b> &lt;#_CPPv4N18memcached_return_t18MEMCACHED_NOTFOUNDE&gt; will be returned if no keys at all were found.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
