---

title: "memcached_last_error_message(3)"
name: "memcached_last_error_message"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_last_error_message/"
description: "memcached_last_error_message – libmemcached Documentation"
---

<p>memcached_last_error_message – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_last_error(const memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success of last operation</dd>
</dl><dl> 
<dt><b>const char *memcached_last_error_message(const memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd>message describing the status of last operation</dd>
</dl><dl> 
<dt><b>int memcached_last_error_errno(const memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd><b><a href="/docs/linux/man/3-errno/">errno</a>(3) &lt;https://linux.die.net/man/3/errno&gt;</b> (if any) of last operation</dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieve error codes and messages.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_last_error()</b> returns the last error code.</p>
<p><b>memcached_last_error_message()</b> returns the last error message. If this error came from a specific server, its hostname and port will be provided in the error message. Any error message will be returned as 'const char *' which does not need to be de-allocated. NULL will be returned if no error has occurred.</p>
<p><b>memcached_last_error_errno()</b> returns any last local error code obtained from <b><a href="/docs/linux/man/3-errno/">errno</a>(3) &lt;https://linux.die.net/man/3/errno&gt;</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-errno/">errno</a>(3) &lt;https://linux.die.net/man/3/errno&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
