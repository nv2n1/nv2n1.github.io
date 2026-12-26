---

title: "memcached_server_cursor(3)"
name: "memcached_server_cursor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_server_cursor/"
description: "memcached_server_cursor – libmemcached Documentation"
---

<p>memcached_server_cursor – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>uint32_t memcached_server_count(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd>number of configured servers</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_server_add(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *hostname, in_port_t port)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>hostname</b> -- hostname or IP address of the TCP server to add</li> <li><b>port</b> -- port of the TCP server</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_server_add_udp(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *hostname, in_port_t port)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>hostname</b> -- hostname or IP address of the UDP server to add</li> <li><b>port</b> -- port of the UDP server</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_server_add_unix_socket(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *socket)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>socket</b> -- path to the UNIX socket of the server to add</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_server_push(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const memcached_server_st *list)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>list</b> -- pre-configured list of servers to push</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>const memcached_instance_st *memcached_server_by_key(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *key, size_t key_length, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>key</b> -- key to hash and lookup a server</li> <li><b>key_length</b> -- length of <b>key</b> without any terminating zero</li> <li><b>error</b> -- pointer to <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>the server instance to be used for storing/retrieving <b>key</b></dd>
</dl><dl> 
<dt><b>const memcached_instance_st *memcached_server_get_last_disconnect(const memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd>the instance of the last server for which there was a connection problem</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_server_cursor(const memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const memcached_server_fn *callback, void *context, uint32_t number_of_callbacks)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>callback</b> -- list of <b>memcached_server_fn</b> to be called for each server instance</li> <li><b>context</b> -- pointer to user supplied context for the callback</li> <li><b>number_of_callbacks</b> -- number of callbacks supplied</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>typedef memcached_return_t &lt;#_CPPv418memcached_return_t&gt; (*memcached_server_fn)(const memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const memcached_instance_st *server, void *context)</b></dt> 

</dl><dl> 
<dt><b>Param ptr</b></dt> 
<dd>pointer to the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Param server</b></dt> 
<dd>pointer to <b>memcached_instance_st</b></dd> 
<dt><b>Param context</b></dt> 
<dd>pointer to user supplied context</dd> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> performs operations on a list of hosts. The order of these hosts determine routing to keys. Functions are provided to add keys to <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structures. To manipulate lists of servers see <b>memcached_server_st</b>.</p>
<p><b>memcached_server_count()</b> provides you a count of the current number of servers being used by a <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure.</p>
<p><b>memcached_server_add()</b> pushes a single TCP server into the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure. This server will be placed at the end. Duplicate servers are allowed, so duplication is not checked. Executing this function with the <b>MEMCACHED_BEHAVIOR_USE_UDP</b> &lt;#_CPPv4N20memcached_behavior_t26MEMCACHED_BEHAVIOR_USE_UDPE&gt; behavior set will result in a <b>MEMCACHED_INVALID_HOST_PROTOCOL</b> &lt;#_CPPv4N18memcached_return_t31MEMCACHED_INVALID_HOST_PROTOCOLE&gt;.</p>
<p><b>memcached_server_add_udp()</b> pushes a single UDP server into the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure. This server will be placed at the end. Duplicate servers are allowed, so duplication is not checked. Executing this function without setting the <b>MEMCACHED_BEHAVIOR_USE_UDP</b> &lt;#_CPPv4N20memcached_behavior_t26MEMCACHED_BEHAVIOR_USE_UDPE&gt; behavior will result in a <b>MEMCACHED_INVALID_HOST_PROTOCOL</b> &lt;#_CPPv4N18memcached_return_t31MEMCACHED_INVALID_HOST_PROTOCOLE&gt;.</p>
<p><b>memcached_server_add_unix_socket()</b> pushes a single UNIX socket into the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure. This UNIX socket will be placed at the end. Duplicate servers are allowed, so duplication is not checked. The length of the filename must be one character less than <b>MEMCACHED_MAX_HOST_LENGTH</b>.</p>
<p><b>memcached_server_push()</b> pushes an array of <b>memcached_server_st</b> into the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure. These servers will be placed at the end. Duplicate servers are allowed, so duplication is not checked. A copy is made of structure so the list provided (and any operations on the list) are not saved.</p>
<p><b>memcached_server_by_key()</b> allows you to provide a key and retrieve the server which would be used for assignment.</p>
<p><b>memcached_server_get_last_disconnect()</b> returns a pointer to the last server for which there was a connection problem. It does not mean this particular server is currently dead but if the library is reporting a server is, the returned server is a very good candidate.</p>
<p><b>memcached_server_cursor()</b> takes a memcached_st and loops through the list of hosts currently in the cursor calling the list of callback functions provided. You can optionally pass in a value via context which will be provided to each callback function. An error return from any callback will terminate the loop. <b>memcached_server_cursor()</b> is passed the original caller <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; in its current state.</p> <h2>RETURN VALUE</h2>
<p>Varies, see particular functions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b>memcached_server_st(3) &lt;https://linux.die.net/man/3/memcached_server_st&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
