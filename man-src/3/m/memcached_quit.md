---

title: "memcached_quit(3)"
name: "memcached_quit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_quit/"
description: "memcached_quit – libmemcached Documentation"
---

<p>memcached_quit – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>void memcached_quit(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_quit()</b> will disconnect you from all currently connected servers. It will also reset the state of the connection (i.e., any <b>memcached_fetch()</b> &lt;#_CPPv415memcached_fetchP12memcached_stPcP6size_tP6size_tP8uint32_tP18memcached_return_t&gt; you are in the middle of will be terminated). This function is called automatically when you call <b>memcached_free()</b> &lt;#_CPPv414memcached_freeP12memcached_st&gt; on the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure.</p>
<p>You do not need to call this on your own. All operations to change server hashes and parameters will handle connections to the server for you. This function is provided mainly so that you can timeout your connections or reset connections during the middle of a <b>memcached_fetch()</b> &lt;#_CPPv415memcached_fetchP12memcached_stPcP6size_tP6size_tP8uint32_tP18memcached_return_t&gt;.</p> <h2>RETURN VALUE</h2>
<p>A value of type <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; is returned On success that value will be <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt;. Use <b>memcached_strerror()</b> &lt;#_CPPv418memcached_strerrorP12memcached_st18memcached_return_t&gt; to translate this value to a printable string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
