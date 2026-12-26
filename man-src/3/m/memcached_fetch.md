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
<dt><b>char *memcached_fetch(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, char *key, size_t *key_length, size_t *value_length, uint32_t *flags, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 
<dd>Deprecated since version 0.50: Use <b>memcached_fetch_result()</b> &lt;#_CPPv422memcached_fetch_resultP12memcached_stP19memcached_result_stP18memcached_return_t&gt; instead.  </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_fetch()</b> is used to fetch an individual value from the server. <b>memcached_mget()</b> &lt;#_CPPv414memcached_mgetP12memcached_stPPCKcPK6size_t6size_t&gt; must always be called before using this method. You must pass in a key and its length to fetch the object.</p>
<p>You must supply three pointer variables which will give you the state of the returned object:</p> <ul> <li>A <b>uint32_t</b> pointer to contain whatever flags you stored with the value,</li> <li>a <b>size_t</b> pointer which will be filled with size of of the object, and</li> <li>a <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; pointer to hold any error.</li>
</ul>
<p>The object will be returned upon success and NULL will be returned on failure.</p>
<p><b>MEMCACHED_END</b> &lt;#_CPPv4N18memcached_return_t13MEMCACHED_ENDE&gt; is returned by the error value when all objects that have been found are returned. The final value upon <b>MEMCACHED_END</b> &lt;#_CPPv4N18memcached_return_t13MEMCACHED_ENDE&gt; is a NULL pointer.</p>
<p>Values returned by <b>memcached_fetch()</b> must be freed by the caller.</p>
<p>All of the above functions are not tested when the <b>MEMCACHED_BEHAVIOR_USE_UDP</b> &lt;#_CPPv4N20memcached_behavior_t26MEMCACHED_BEHAVIOR_USE_UDPE&gt; has been set. Executing any of these functions with this behavior on will result in <b>MEMCACHED_NOT_SUPPORTED</b> &lt;#_CPPv4N18memcached_return_t23MEMCACHED_NOT_SUPPORTEDE&gt; being returned, or for those functions which do not return a <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt;, the error function parameter will be set to <b>MEMCACHED_NOT_SUPPORTED</b> &lt;#_CPPv4N18memcached_return_t23MEMCACHED_NOT_SUPPORTEDE&gt;.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_fetch()</b> sets error to to <b>MEMCACHED_END</b> &lt;#_CPPv4N18memcached_return_t13MEMCACHED_ENDE&gt; upon successful conclusion.</p>
<p><b>MEMCACHED_NOTFOUND</b> &lt;#_CPPv4N18memcached_return_t18MEMCACHED_NOTFOUNDE&gt; will be return if no keys at all were found.</p>
<p><b>MEMCACHED_KEY_TOO_BIG</b> &lt;#_CPPv4N18memcached_return_t21MEMCACHED_KEY_TOO_BIGE&gt; is set to error whenever <b>memcached_fetch()</b> was used and the key was set larger then <b>MEMCACHED_MAX_KEY</b>, which was the largest key allowed for the original memcached ascii server.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b> <b><a href="/docs/linux/man/3-memcached_fetch_result/">memcached_fetch_result</a>(3) &lt;https://linux.die.net/man/3/memcached_fetch_result&gt;</b></p>
