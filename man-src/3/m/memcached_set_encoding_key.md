---
title: "memcached_set_encoding_key(3)"
name: "memcached_set_encoding_key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_set_encoding_key/"
description: "memcached_set_encoding_key – libmemcached Documentation"
---

<p>memcached_set_encoding_key – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t memcached_set_encoding_key(memcached_st *ptr, const char *str, const size_t length)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> struct</li> <li><b>str</b> -- the key to use</li> <li><b>length</b> -- the length of <b>key</b> without any terminating zero</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_set_encoding_key()</b> sets the key that will be used to encrypt and decrypt data as it is sent and received from the server.</p>
<p>Currently only AES is is supported.</p> <h2>RETURN VALUE</h2>
<p>A value of type <b>memcached_return_t</b> is returned. On success that value will be <b>MEMCACHED_SUCCESS</b>. Use <b>memcached_strerror()</b> to translate this value to a printable string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3)</b></p>
