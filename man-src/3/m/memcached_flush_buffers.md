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
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_flush_buffers(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_flush_buffers()</b> is used in conjunction with <b>MEMCACHED_BEHAVIOR_BUFFER_REQUESTS</b> &lt;#_CPPv4N20memcached_behavior_t34MEMCACHED_BEHAVIOR_BUFFER_REQUESTSE&gt; to flush all buffers by sending the buffered commands to the server for processing.</p> <h2>RETURN VALUE</h2>
<p>A value of type <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; is returned. On success that value will be <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt;. Use <b>memcached_strerror()</b> &lt;#_CPPv418memcached_strerrorP12memcached_st18memcached_return_t&gt; to translate this value to a printable string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b> <b>memcached_behavior(3) &lt;https://linux.die.net/man/3/memcached_behavior&gt;</b></p>
