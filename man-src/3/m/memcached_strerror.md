---

title: "memcached_strerror(3)"
name: "memcached_strerror"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_strerror/"
description: "memcached_strerror – libmemcached Documentation"
---

<p>memcached_strerror – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>const char *memcached_strerror(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; rc)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>rc</b> -- <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; value to query the string representation for</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>the string representation of <b>rc</b></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_strerror()</b> takes a <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; value and returns a string describing the error.</p>
<p>This string must not be modified by the application.</p>
<p><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; values are returned from nearly all <a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) functions.</p>
<p><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; values are of an enum type so that you can set up responses with switch/case and know that you are capturing all possible return values.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_strerror()</b> returns a string describing a <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b>memcached_return_t &lt;https://linux.die.net/man//memcached_return_t&gt;</b></p>
