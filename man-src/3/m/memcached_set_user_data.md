---

title: "memcached_set_user_data(3)"
name: "memcached_set_user_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_set_user_data/"
description: "memcached_set_user_data – libmemcached Documentation"
---

<p>memcached_set_user_data – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>void *memcached_get_user_data(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd>opaque pointer to the user supplied data</dd>
</dl><dl> 
<dt><b>void *memcached_set_user_data(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, void *data)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>data</b> -- opaque pointer to user supplied data</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>opaque pointer to the previously set <b>data</b></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> allows you to store a pointer to a user specific data inside the memcached_st structure.</p>
<p><b>memcached_set_user_data()</b> is used to set the user specific data in the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure.</p>
<p><b>memcached_get_user_data()</b> is used to retrieve the user specific data in the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_set_user_data()</b> returns the previous value of the user specific data.</p>
<p><b>memcached_get_user_data()</b> returns the current value of the user specific data.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b></p>
