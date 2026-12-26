---

title: "memcached_server_list_append(3)"
name: "memcached_server_list_append"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_server_list_append/"
description: "memcached_server_list_append – libmemcached Documentation"
---

<p>memcached_server_list_append – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>typedef struct memcached_instance_st memcached_instance_st</b></dt> 

</dl><dl> 
<dt><b>typedef struct memcached_server_st memcached_server_st</b></dt> 

</dl><dl> 
<dt><b>typedef struct memcached_server_st *memcached_server_list_st</b></dt> 

</dl><dl> 
<dt><b>void memcached_server_list_free(memcached_server_list_st list)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>list</b> -- instance of initialized <b>memcached_server_list_st</b> object</dd>
</dl><dl> 
<dt><b>memcached_server_list_st memcached_server_list_append(memcached_server_list_st list, const char *hostname, in_port_t port, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>list</b> -- instance of an existing <b>memcached_server_list_st</b> or nullptr to create one</li> <li><b>hostname</b> -- the hostname or path to the socket, defaults to localhost if null</li> <li><b>port</b> -- the port to use, defaults to 11211 if 0</li> <li><b>error</b> -- pointer to store any <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; error indicating success</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>new instance of <b>memcached_server_list_st</b> on success or nullptr on failure</dd>
</dl><dl> 
<dt><b>uint32_t memcached_server_list_count(memcached_server_list_st list)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>list</b> -- instance of <b>memcached_server_list_st</b></dd> 
<dt><b>Returns</b></dt> 
<dd>count of servers in the list</dd>
</dl><dl> 
<dt><b>const char *memcached_server_error(const memcached_instance_st *instance)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>instance</b> -- pointer to an initialized <b>memcached_instance_st</b> object</dd> 
<dt><b>Returns</b></dt> 
<dd>last error message sent from the server to the client</dd>
</dl><dl> 
<dt><b>void memcached_server_error_reset(const memcached_instance_st *list)</b></dt> 
<dd>Deprecated since version 0.39.  </dd>
</dl><dl> 
<dt><b>void memcached_servers_parse()</b></dt> 
<dd>Deprecated since version 0.39.  <p>See <b>memcached()</b> &lt;#_CPPv49memcachedPKc6size_t&gt;.</p> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> operates on a list of hosts which are stored in <b>memcached_server_st</b> structures. You should not modify these structures directly. Functions are provided to modify these structures.</p>
<p><b>memcached_server_list()</b> is used to provide an array of all defined hosts. This was incorrectly documented as &quot;requiring free&quot; up till version 0.39.</p>
<p><b>memcached_server_list_free()</b> deallocates all memory associated with the array of <b>memcached_server_st</b> that you passed to it.</p>
<p><b>memcached_server_list_append()</b> adds a server to the end of a <b>memcached_server_st</b> array. On error null will be returned and the <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; pointer you passed into the function will be set with the appropriate error. If the value of port is zero, it is set to the default port of a memcached server.</p>
<p>DEPRECATED <b>memcached_servers_parse()</b>, please see <b>memcached()</b> &lt;#_CPPv49memcachedPKc6size_t&gt;</p>
<p><b>memcached_server_error()</b> can be used to look at the text of the last error message sent by the server to to the client.</p>
<p>Before version 0.39 theses functions used a memcached_server_st *. In 0.39 memcached_server_st * was aliased to <b>memcached_server_list_st</b>. This was done for a style reason to help clean up some concepts in the code.</p> <h2>RETURN VALUE</h2>
<p>Varies, see particular functions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b>memcached_servers(3) &lt;https://linux.die.net/man/3/memcached_servers&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
