---

title: "memcached_delete_by_key(3)"
name: "memcached_delete_by_key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_delete_by_key/"
description: "memcached_delete_by_key – libmemcached Documentation"
---

<p>memcached_delete_by_key – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t memcached_delete(memcached_st *ptr, const char *key, size_t key_length, time_t expiration)</b></dt> 

</dl><dl> 
<dt><b>memcached_return_t memcached_delete_by_key(memcached_st *ptr, const char *group_key, size_t group_key_length, const char *key, size_t key_length, time_t expiration)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> struct</li> <li><b>group_key</b> -- key namespace</li> <li><b>group_key_length</b> -- length of the <b>group_key</b> without any terminating zero</li> <li><b>key</b> -- the key to delete</li> <li><b>key_length</b> -- the length og the <b>key</b> without any terminating zero</li> <li><b>expiration</b> -- obsolete since <b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> version 1.4</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_delete()</b> is used to delete a particular key. <b>memcached_delete_by_key()</b> works the same, but it takes a master key to find the given value.</p>
<p>Expiration works by placing the item into a delete queue, which means that it won't be possible to retrieve it by the &quot;get&quot; command. The &quot;add&quot; and &quot;replace&quot; commands with this key will also fail (the &quot;set&quot; command will succeed, however). After the time passes, the item is finally deleted from server memory.</p>
<p>Please note the the memcached server removed tests for expiration in the 1.4 version.</p> <h2>RETURN VALUE</h2>
<p>A value of type <b>memcached_return_t</b> is returned On success that value will be <b>MEMCACHED_SUCCESS</b>. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p>
<p>If you are using the non-blocking mode of the library, success only means that the message was queued for delivery.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3)</b></p>
