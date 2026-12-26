---

title: "libmemcachedutil(3)"
name: "libmemcachedutil"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmemcachedutil/"
description: "libmemcachedutil – libmemcached Documentation"
---

<p>libmemcachedutil – libmemcached Documentation</p>
<p>Utility library for libmemcached</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcachedutil-1.0/util.h&gt;</b></dt> 
<dd>Compile and link with -lmemcachedutil -lmemcached</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libmemcachedutil</b> is a small and thread-safe client library that provides extra functionality built on top of <b>libmemcached</b>.</p> <h2>THREADS AND PROCESSES</h2>
<p>Do not try to access an instance of <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; from multiple threads at the same time. If you want to access memcached from multiple threads you should either clone the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt;, or use the memcached pool implementation. See <b>memcached_pool()</b> &lt;#_CPPv414memcached_poolPKc6size_t&gt;.</p> <h3>Working with memcached pools</h3> <h3>SYNOPSIS</h3> <dl> 
<dt><b>#include &lt;libmemcachedutil-1.0/pool.h&gt;</b></dt> 
<dd>Compile and link with -lmemcachedutil -lmemcached</dd>
</dl><dl> 
<dt><b>typedef struct memcached_pool_st &lt;#_CPPv417memcached_pool_st&gt; memcached_pool_st</b></dt> 

</dl><dl> 
<dt><b>memcached_pool_st &lt;#_CPPv417memcached_pool_st&gt; *memcached_pool(const char *option_string, size_t option_string_length)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>option_string</b> -- configuration &lt;&gt; string</li> <li><b>option_string_length</b> -- length of <b>options_string</b> without any trailing zero byte</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>allocated and initialized <b>memcached_pool_st</b> instance on success or nullptr on failure</dd>
</dl>
<dl> 
<dt><b>memcached_st &lt;#_CPPv412memcached_st&gt; *memcached_pool_destroy(memcached_pool_st &lt;#_CPPv417memcached_pool_st&gt; *pool)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>pool</b> -- initialized <b>memcached_pool_st</b> instance to free</dd> 
<dt><b>Returns</b></dt> 
<dd>pointer to the 'master' <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; instance by legacy</dd>
</dl>
<dl> 
<dt><b>memcached_st &lt;#_CPPv412memcached_st&gt; *memcached_pool_fetch(memcached_pool_st &lt;#_CPPv417memcached_pool_st&gt; *pool, struct timespec *relative_time, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *rc)</b></dt> 
<dd>Added in version 0.53: Synonym for memcached_pool_pop  </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>pool</b> -- initialized <b>memcached_pool_st</b> instance</li> <li><b>relative_time</b> -- time to block thread and wait for a connection to become available when pool size is exceeded, unless nullptr</li> <li><b>rc</b> -- out pointer to <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt;</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>pointer to an available <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; instance</dd>
</dl>
<dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_pool_release(memcached_pool_st &lt;#_CPPv417memcached_pool_st&gt; *pool, memcached_st &lt;#_CPPv412memcached_st&gt; *mmc)</b></dt> 
<dd>Added in version 0.53: Synonym for memcached_pool_push.  </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>pool</b> -- initialized <b>memcached_pool_st</b> instance</li> <li><b>mmc</b> -- the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; instance to return to the pool</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl>
<dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_pool_behavior_set(memcached_pool_st &lt;#_CPPv417memcached_pool_st&gt; *pool, memcached_behavior_t &lt;#_CPPv420memcached_behavior_t&gt; flag, uint64_t data)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>pool</b> -- initialized <b>memcached_pool_st</b> instance</li> <li><b>flag</b> -- the behavior &lt;&gt; to change</li> <li><b>value</b> -- the value to set for <b>flag</b></li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl>
<dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_pool_behavior_get(memcached_pool_st &lt;#_CPPv417memcached_pool_st&gt; *pool, memcached_behavior_t &lt;#_CPPv420memcached_behavior_t&gt; flag, uint64_t *value)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>pool</b> -- initialized <b>memcached_pool_st</b> instance</li> <li><b>flag</b> -- the behavior &lt;&gt; to read</li> <li><b>value</b> -- out pointer to receive the set value of <b>flag</b></li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl>
<dl> 
<dt><b>memcached_pool_st &lt;#_CPPv417memcached_pool_st&gt; *memcached_pool_create(memcached_st &lt;#_CPPv412memcached_st&gt; *mmc, int initial, int max)</b></dt> 
<dd>Deprecated since version 0.46: Use <b>memcached_pool()</b>  </dd>
</dl><dl> 
<dt><b>memcached_st &lt;#_CPPv412memcached_st&gt; *memcached_pool_pop(memcached_pool_st &lt;#_CPPv417memcached_pool_st&gt; *pool, bool block, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *rc)</b></dt> 
<dd>Deprecated since version 0.53: Use <b>memcached_pool_fetch()</b>  </dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_pool_push(memcached_pool_st &lt;#_CPPv417memcached_pool_st&gt; *pool, memcached_st &lt;#_CPPv412memcached_st&gt; *mmc)</b></dt> 
<dd>Deprecated since version 0.53: Use <b>memcached_pool_release()</b>  </dd>
</dl><h3>DESCRIPTION</h3>
<p><b>memcached_pool()</b> is used to create a connection pool of objects you may use to remove the overhead of using memcached_clone for short lived <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; objects. Please see libmemcached Configuration &lt;&gt; for details on the format of the configuration string.</p>
<p><b>memcached_pool_destroy()</b> is used to destroy the connection pool created with <b>memcached_pool_create()</b> and release all allocated resources. It will return the pointer to the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure passed as an argument to <b>memcached_pool_create()</b>, and returns the ownership of the pointer to the caller when created with <b>memcached_pool_create()</b>, otherwise NULL is returned..</p>
<p><b>memcached_pool_fetch()</b> is used to fetch a connection structure from the connection pool. The relative_time argument specifies if the function should block and wait for a connection structure to be available if we try to exceed the maximum size. You need to specify time in relative time.</p>
<p><b>memcached_pool_release()</b> is used to return a connection structure back to the pool.</p>
<p><b>memcached_pool_behavior_get()</b> and <b>memcached_pool_behavior_set()</b> is used to get/set behavior flags on all connections in the pool.</p>
<p>Both <b>memcached_pool_release()</b> and <b>memcached_pool_fetch()</b> are thread safe.</p> <h3>RETURN VALUE</h3>
<p><b>memcached_pool_destroy()</b> returns the pointer (and ownership) to the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure used to create the pool. If connections are in use it returns NULL.</p>
<p><b>memcached_pool_pop()</b> returns a pointer to a <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure from the pool (or NULL if an allocation cannot be satisfied).</p>
<p><b>memcached_pool_release()</b> returns <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt; upon success.</p>
<p><b>memcached_pool_behavior_get()</b> and <b>memcached_pool_behavior_get()</b> return <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt; upon success.</p>
<p><b>memcached_pool_fetch()</b> may return <b>MEMCACHED_TIMEOUT</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_TIMEOUTE&gt; if a timeout occurs while waiting for a free <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; instance, <b>MEMCACHED_NOTFOUND</b> &lt;#_CPPv4N18memcached_return_t18MEMCACHED_NOTFOUNDE&gt; if no <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; instance was available, respectively.</p>
<p><b>Note:</b></p> <p>If any method returns <b>MEMCACHED_IN_PROGRESS</b> then a lock on the pool could not be obtained.</p><p>If any of the parameters passed to any of these functions is invalid, <b>MEMCACHED_INVALID_ARGUMENTS</b> &lt;#_CPPv4N18memcached_return_t27MEMCACHED_INVALID_ARGUMENTSE&gt; will be returned.</p>
<h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached_configuration/">libmemcached_configuration</a>(3) &lt;https://linux.die.net/man/3/libmemcached_configuration&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_pool/">memcached_pool</a>(3) &lt;https://linux.die.net/man/3/memcached_pool&gt;</b> <b><a href="/docs/linux/man/3-memcached_pool_destroy/">memcached_pool_destroy</a>(3) &lt;https://linux.die.net/man/3/memcached_pool_destroy&gt;</b> <b><a href="/docs/linux/man/3-memcached_pool_pop/">memcached_pool_pop</a>(3) &lt;https://linux.die.net/man/3/memcached_pool_pop&gt;</b> <b><a href="/docs/linux/man/3-memcached_pool_push/">memcached_pool_push</a>(3) &lt;https://linux.die.net/man/3/memcached_pool_push&gt;</b></p>
