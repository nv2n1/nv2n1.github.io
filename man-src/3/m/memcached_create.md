---

title: "memcached_create(3)"
name: "memcached_create"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_create/"
description: "memcached_create – libmemcached Documentation"
---

<p>memcached_create – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>typedef struct memcached_st memcached_st</b></dt> 

</dl><dl> 
<dt><b>memcached_st *memcached_create(memcached_st *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to user-allocated <b>memcached_st</b> struct or null pointer</dd> 
<dt><b>Returns</b></dt> 
<dd>pointer to initialized <b>memcached_st</b> struct</dd>
</dl><dl> 
<dt><b>void memcached_free(memcached_st *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> struct to destroy and possibly free</dd>
</dl><dl> 
<dt><b>memcached_st *memcached_clone(memcached_st *destination, memcached_st *source)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>destination</b> -- pointer to user-allocated <b>memcached_st</b> struct or null pointer</li> <li><b>source</b> -- pointer to initialized <b>memcached_st</b> struct to copy from</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>pointer to newly initialized <b>destination</b>, copied from <b>source</b></dd>
</dl><dl> 
<dt><b>void memcached_servers_reset(memcached_st *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> struct</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_create()</b> is used to create a <b>memcached_st</b> structure that will then be used by other <b>libmemcached</b> functions to communicate with the server. You should either pass a statically declared <b>memcached_st</b> to <b>memcached_create()</b> or a NULL. If a NULL passed in then a structure is allocated for you.</p>
<p>Please note, when you write new application use <b>memcached()</b> &lt;#_CPPv49memcachedPKc6size_t&gt; over <b>memcached_create()</b>.</p>
<p><b>memcached_clone()</b> is similar to <b>memcached_create()</b> but it copies the defaults and list of servers from the source <b>memcached_st</b> pointer. If you pass a null as the argument for the source to clone, it is the same as a call to <b>memcached_create()</b>. If the destination argument is NULL a <b>memcached_st</b> will be allocated for you.</p>
<p><b>memcached_servers_reset()</b> allows you to zero out the list of servers that the <b>memcached_st</b> has.</p>
<p>To clean up memory associated with a <b>memcached_st</b> structure you should pass it to <b>memcached_free()</b> when you are finished using it. <b>memcached_free()</b> is the only way to make sure all memory is deallocated when you finish using the structure.</p>
<p>You may wish to avoid using <b>memcached_create()</b> or <b>memcached_clone()</b> with a stack based allocation. The most common issues related to ABI safety involve heap allocated structures.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_create()</b> returns a pointer to the <b>memcached_st</b> that was created (or initialized). On an allocation failure, it returns NULL.</p>
<p><b>memcached_clone()</b> returns a pointer to the <b>memcached_st</b> that was created (or initialized). On an allocation failure, it returns NULL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b></p>
