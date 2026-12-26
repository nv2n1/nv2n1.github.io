---

title: "memcached_lib_version(3)"
name: "memcached_lib_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_lib_version/"
description: "memcached_lib_version – libmemcached Documentation"
---

<p>memcached_lib_version – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>const char *memcached_lib_version(void)</b></dt> 

</dl><dl> 
<dt><b>Returns</b></dt> 
<dd>version string of <b>libmemcached</b></dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_version(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>memcached_lib_version()</b> is used to return a simple version string representing the <b>libmemcached</b> version (client library, not server).</p>
<p><b>memcached_version()</b> is used to set the major, minor, and micro versions of each memcached server being used by the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; connection structure. It returns the memcached server return code.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_lib_version()</b> returns a string with the version of the libmemcached driver.</p>
<p>A value of <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; is returned from :func:'memcached_version'</p>
<p>On success that value will be <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt;.</p>
<p>If called with the <b>MEMCACHED_BEHAVIOR_USE_UDP</b> &lt;#_CPPv4N20memcached_behavior_t26MEMCACHED_BEHAVIOR_USE_UDPE&gt; behavior set, the value <b>MEMCACHED_NOT_SUPPORTED</b> &lt;#_CPPv4N18memcached_return_t23MEMCACHED_NOT_SUPPORTEDE&gt; will be returned.</p>
<p>Use <b>memcached_strerror()</b> &lt;#_CPPv418memcached_strerrorP12memcached_st18memcached_return_t&gt; to translate this value to a printable string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
