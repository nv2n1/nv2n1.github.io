---
title: "memcached_flush(3)"
name: "memcached_flush"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_flush/"
description: "memcached_flush – libmemcached Documentation"
---

<p>memcached_flush – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t memcached_flush(memcached_st *ptr, time_t expiration)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> struct</li> <li><b>expiration</b> -- expiration as a unix timestamp or as relative expiration time in seconds</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_flush()</b> is used to wipe clean the contents of <b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> servers. It will either do this immediately or expire the content based on the expiration time passed to the method (a value of zero causes an immediate flush). The operation is not atomic to multiple servers, just atomic to a single server. That is, it will flush the servers in the order that they were added.</p> <h2>RETURN VALUE</h2>
<p>A value of type <b>memcached_return_t</b> is returned. On success that value will be <b>MEMCACHED_SUCCESS</b>. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3)</b></p>
