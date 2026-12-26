---

title: "memcached_get_memory_allocators(3)"
name: "memcached_get_memory_allocators"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_get_memory_allocators/"
description: "memcached_get_memory_allocators – libmemcached Documentation"
---

<p>memcached_get_memory_allocators – libmemcached Documentation</p>
<p>Manage memory allocator functions</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_set_memory_allocators(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_malloc_fn mem_malloc, memcached_free_fn mem_free, memcached_realloc_fn mem_realloc, memcached_calloc_fn mem_calloc, void *context)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>mem_malloc</b> -- pointer to a <b>memcached_malloc_fn</b> callback</li> <li><b>mem_free</b> -- pointer to a <b>memcached_free_fn</b> callback</li> <li><b>mem_realloc</b> -- pointer to a <b>memcached_realloc_fn</b> callback</li> <li><b>mem_calloc</b> -- pointer to a <b>memcached_calloc_fn</b> callback</li> <li><b>context</b> -- pointer to a user supplied context</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>void memcached_get_memory_allocators(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_malloc_fn *mem_malloc, memcached_free_fn *mem_free, memcached_realloc_fn *mem_realloc, memcached_calloc_fn *mem_calloc)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>mem_malloc</b> -- pointer to store the address of the <b>memcached_malloc_fn</b> callback</li> <li><b>mem_free</b> -- pointer to store the address of the <b>memcached_free_fn</b> callback</li> <li><b>mem_realloc</b> -- pointer to store the address of the <b>memcached_realloc_fn</b> callback</li> <li><b>mem_calloc</b> -- pointer to store the address of the <b>memcached_calloc_fn</b> callback</li>
</ul><dl> 
<dt><b>void *memcached_get_memory_allocators_context(const memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd>pointer to the user supplied context</dd>
</dl><dl> 
<dt><b>typedef void *(*memcached_malloc_fn)(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const size_t size, void *context)</b></dt> 

</dl><dl> 
<dt><b>Param ptr</b></dt> 
<dd>pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Param size</b></dt> 
<dd>the number of bytes to allocate</dd> 
<dt><b>Param context</b></dt> 
<dd>pointer to the user supplied context</dd> 
<dt><b>Returns</b></dt> 
<dd>pointer to at least <b>size</b> bytes of allocated memory</dd>
</dl><dl> 
<dt><b>typedef void *(*memcached_realloc_fn)(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, void *mem, const size_t size, void *context)</b></dt> 

</dl><dl> 
<dt><b>Param ptr</b></dt> 
<dd>pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Param mem</b></dt> 
<dd>pointer to previously allocated memory</dd> 
<dt><b>Param size</b></dt> 
<dd>the number of bytes to allocate</dd> 
<dt><b>Param context</b></dt> 
<dd>pointer to the user supplied context</dd> 
<dt><b>Returns</b></dt> 
<dd>pointer to at least <b>size</b> bytes of allocated memory</dd>
</dl><dl> 
<dt><b>typedef void (*memcached_free_fn)(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, void *mem, void *context)</b></dt> 

</dl><dl> 
<dt><b>Param ptr</b></dt> 
<dd>pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Param mem</b></dt> 
<dd>pointer to previously allocated memory</dd> 
<dt><b>Param context</b></dt> 
<dd>pointer to the user supplied context</dd>
</dl><dl> 
<dt><b>typedef void *(*memcached_calloc_fn)(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, size_t nelem, const size_t elsize, void *context)</b></dt> 

</dl><dl> 
<dt><b>Param ptr</b></dt> 
<dd>pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Param nelem</b></dt> 
<dd>number of elements to allocate</dd> 
<dt><b>Param elsize</b></dt> 
<dd>the number of bytes to allocate per element</dd> 
<dt><b>Param context</b></dt> 
<dd>pointer to the user supplied context</dd> 
<dt><b>Returns</b></dt> 
<dd>pointer to at least <b>elsize</b> * <b>nelem</b> bytes of allocated and zeroed memory</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> allows you to specify your own memory allocators, optimized for your application. This enables libmemcached to be used inside of applications that have their own malloc implementation.</p>
<p><b>memcached_set_memory_allocators()</b> is used to set the memory allocators used by the memcached instance specified by ptr. Please note that you cannot override only one of the memory allocators, you have to specify a complete new set if you want to override one of them. All of the memory allocation functions should behave as specified in the C99 standard. Specify NULL as all functions to reset them to the default values.</p>
<p><b>memcached_get_memory_allocators()</b> is used to get the currently used memory allocators by a memcached handle.</p>
<p><b>memcached_get_memory_allocators_context()</b> returns the void * that was passed in during the call to <b>memcached_set_memory_allocators()</b>.</p>
<p>The first argument to the memory allocator functions is a pointer to a memcached structure, the is passed as const and you will need to clone it in order to make use of any operation which would modify it.</p> <h2>NOTES</h2>
<p>In version 0.38 all functions were modified to have a context void pointer passed to them. This was so that custom allocators could have their own space for memory.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_set_memory_allocators()</b> returns <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt; upon success, and <b>MEMCACHED_FAILURE</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_FAILUREE&gt; if you don't pass a complete set of function pointers.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
