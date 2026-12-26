---

title: "memcached_fetch(3)"
name: "memcached_fetch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_fetch/"
description: "memcached_fetch – Retrieving data from the server"
---

<p>memcached_fetch – Retrieving data from the server</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>char *memcached_fetch(memcached_st *ptr, char *key, size_t *key_length, size_t *value_length, uint32_t *flags, memcached_return_t *error)</b></dt> 
<dd>Deprecated since version 0.50: Use <b>memcached_fetch_result()</b> instead.  </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_fetch()</b> is used to fetch an individual value from the server. <b>memcached_mget()</b> must always be called before using this method. You must pass in a key and its length to fetch the object.</p>
<p>You must supply three pointer variables which will give you the state of the returned object:</p> <ul> <li>A <b>uint32_t</b> pointer to contain whatever flags you stored with the value,</li> <li>a <b>size_t</b> pointer which will be filled with size of of the object, and</li> <li>a <b>memcached_return_t</b> pointer to hold any error.</li>
</ul>
<p>The object will be returned upon success and NULL will be returned on failure.</p>
<p><b>MEMCACHED_END</b> is returned by the error value when all objects that have been found are returned. The final value upon <b>MEMCACHED_END</b> is a NULL pointer.</p>
<p>Values returned by <b>memcached_fetch()</b> must be freed by the caller.</p>
<p>All of the above functions are not tested when the <b>MEMCACHED_BEHAVIOR_USE_UDP</b> has been set. Executing any of these functions with this behavior on will result in <b>MEMCACHED_NOT_SUPPORTED</b> being returned, or for those functions which do not return a <b>memcached_return_t</b>, the error function parameter will be set to <b>MEMCACHED_NOT_SUPPORTED</b>.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_fetch()</b> sets error to to <b>MEMCACHED_END</b> upon successful conclusion.</p>
<p><b>MEMCACHED_NOTFOUND</b> will be return if no keys at all were found.</p>
<p><b>MEMCACHED_KEY_TOO_BIG</b> is set to error whenever <b>memcached_fetch()</b> was used and the key was set larger then <b>MEMCACHED_MAX_KEY</b>, which was the largest key allowed for the original memcached ascii server.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_fetch_result/">memcached_fetch_result</a>(3)</b></p>
