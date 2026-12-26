---

title: "memcached_flush_buffers(3)"
name: "memcached_flush_buffers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_flush_buffers/"
description: "memcached_flush_buffers – libmemcached Documentation"
---

<p>memcached_flush_buffers – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t memcached_flush_buffers(memcached_st *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_flush_buffers()</b> is used in conjunction with <b>MEMCACHED_BEHAVIOR_BUFFER_REQUESTS</b> to flush all buffers by sending the buffered commands to the server for processing.</p> <h2>RETURN VALUE</h2>
<p>A value of type <b>memcached_return_t</b> is returned. On success that value will be <b>MEMCACHED_SUCCESS</b>. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3)</b> <b>memcached_behavior(3)</b></p>
