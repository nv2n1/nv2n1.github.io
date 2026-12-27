---
title: "memcached_result_key_length(3)"
name: "memcached_result_key_length"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_result_key_length/"
description: "memcached_result_key_length – Working with result sets"
---

<p>memcached_result_key_length – Working with result sets</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcachedutil -lmemcached</dd>
</dl><dl> 
<dt><b>typedef struct memcached_result_st memcached_result_st</b></dt> 

</dl><dl> 
<dt><b>memcached_result_st *memcached_result_create(memcached_st *ptr, memcached_result_st *result)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> struct</li> <li><b>result</b> -- pointer to an <b>memcached_result_st</b> instance to initialize or nullptr to allocate a new instance</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>pointer to initialized <b>memcached_result_st</b> instance</dd>
</dl><dl> 
<dt><b>void memcached_result_free(memcached_result_st *result)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</dd>
</dl><dl> 
<dt><b>const char *memcached_result_key_value(memcached_result_st *result)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd>the key value associated with the current result object</dd>
</dl><dl> 
<dt><b>size_t memcached_result_key_length(const memcached_result_st *result)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd>the key length associated with the current result object</dd>
</dl><dl> 
<dt><b>const char *memcached_result_value(memcached_result_st *result)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd>the result value associated with the current result object</dd>
</dl><dl> 
<dt><b>char *memcached_result_take_value(memcached_result_st *result)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd>the result value associated with the current result object</dd>
</dl><dl> 
<dt><b>size_t memcached_result_length(const memcached_result_st *result)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd>the result length associated with the current result object</dd>
</dl><dl> 
<dt><b>uint32_t memcached_result_flags(const memcached_result_st *result)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd>the flags associated with the current result object</dd>
</dl><dl> 
<dt><b>uint64_t memcached_result_cas(const memcached_result_st *result)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd>the cas associated with the current result object</dd>
</dl><dl> 
<dt><b>memcached_return_t memcached_result_set_value(memcached_result_st *result, const char *value, size_t length)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</li> <li><b>value</b> -- byte array to set the value of the current result object to</li> <li><b>length</b> -- the length of <b>value</b> wothout any terminating zero</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> indicating success</dd>
</dl><dl> 
<dt><b>void memcached_result_set_flags(memcached_result_st *result, uint32_t flags)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</li> <li><b>flags</b> -- a new value for the flags field</li>
</ul><dl> 
<dt><b>void memcached_result_set_expiration(memcached_result_st *result, time_t expiration)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>result</b> -- pointer to initialized <b>memcached_result_st</b> struct</li> <li><b>expiration</b> -- a new value for the expiration field</li>
</ul><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> can optionally return a <b>memcached_result_st</b> which acts as a result object. The result objects have added benefits over the character pointer return values, in that they are forward compatible with new return items that future memcached servers may implement (the best current example of this is the CAS return item). The structures can also be reused, which will save on calls to <b><a href="/docs/linux/man/3-malloc/">malloc</a>(3)</b>. It is suggested that you use result objects over char * return functions.</p>
<p>The structure of <b>memcached_result_st</b> has been encapsulated, you should not write code directly accessing members of the structure.</p>
<p><b>memcached_result_create()</b> will either allocate memory for a <b>memcached_result_st</b> or will initialize a structure passed to it.</p>
<p><b>memcached_result_free()</b> will deallocate any memory attached to the structure. If the structure was also allocated, it will deallocate it.</p>
<p><b>memcached_result_key_value()</b> returns the key value associated with the current result object.</p>
<p><b>memcached_result_key_length()</b> returns the key length associated with the current result object.</p>
<p><b>memcached_result_value()</b> returns the result value associated with the current result object.</p>
<p><b>memcached_result_take_value()</b> returns and hands over the result value associated with the current result object. You must call <b><a href="/docs/linux/man/3-free/">free</a>(3)</b> to release this value, unless you have made use of a custom allocator. Use of a custom allocator requires that you create your own custom free() to release it.</p>
<p><b>memcached_result_length()</b> returns the result length associated with the current result object.</p>
<p><b>memcached_result_flags()</b> returns the flags associated with the current result object.</p>
<p><b>memcached_result_cas()</b> returns the cas associated with the current result object. This value will only be available if the server tests it.</p>
<p><b>memcached_result_set_value()</b> takes a byte array and a size and sets the result to this value. This function is used for trigger responses.</p>
<p><b>memcached_result_set_flags()</b> takes a result structure and stores a new value for the flags field.</p>
<p><b>memcached_result_set_expiration()</b> takes a result structure and stores a new value for the expiration field (this is only used by read through triggers).</p> <h2>RETURN VALUE</h2>
<p>Varies, see particular functions. All structures must have <b>memcached_result_free()</b> called on them for cleanup purposes. Failure to do this will result in leaked memory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3)</b> <b>memcached_memory_allocators(3)</b></p>
