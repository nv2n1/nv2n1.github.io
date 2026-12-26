---

title: "memcached_stat_servername(3)"
name: "memcached_stat_servername"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_stat_servername/"
description: "memcached_stat_servername – libmemcached Documentation"
---

<p>memcached_stat_servername – libmemcached Documentation</p>
<p>Get memcached statistics</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>typedef struct memcached_stat_st memcached_stat_st</b></dt> 

</dl><dl> 
<dt><b>typedef memcached_return_t &lt;#_CPPv418memcached_return_t&gt; (*memcached_stat_fn)(const memcached_instance_st *server, const char *key, size_t key_length, const char *value, size_t value_length, void *context)</b></dt> 

</dl><dl> 
<dt><b>Param server</b></dt> 
<dd>pointer to the <b>memcached_instance_st</b> being stat'ed</dd> 
<dt><b>Param key</b></dt> 
<dd>the current key</dd> 
<dt><b>Param key_length</b></dt> 
<dd>the length of the <b>key</b> without any terminating zero</dd> 
<dt><b>Param value</b></dt> 
<dd>the value read</dd> 
<dt><b>Param value_length</b></dt> 
<dd>the length of the value without any terminating zero</dd> 
<dt><b>Param context</b></dt> 
<dd>pointer to the user supplied context</dd> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>memcached_stat_st *memcached_stat(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, char *args, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to an initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>args</b> -- particular state object to query</li> <li><b>error</b> -- pointer to <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>array of <b>memcached_stat_st</b> objects for all available servers</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_stat_servername(memcached_stat_st *stat, char *args, const char *hostname, in_port_t port)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>stat</b> -- pointer to a <b>memcached_stat_st</b> struct to fill</li> <li><b>args</b> -- particular state object to query</li> <li><b>hostname</b> -- the hostname or IP address of the server to stat</li> <li><b>port</b> -- the port of the server to stat</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>char *memcached_stat_get_value(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_stat_st *stat, const char *key, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>stat</b> -- pointer to initialized <b>memcached_stat_st</b> struct</li> <li><b>key</b> -- the statistic to query</li> <li><b>error</b> -- pointer to <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>string value of the statistic</dd>
</dl><dl> 
<dt><b>char **memcached_stat_get_keys(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_stat_st *stat, memcached_return_t &lt;#_CPPv418memcached_return_t&gt; *error)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>stat</b> -- pointer to initialized <b>memcached_stat_st</b> struct</li> <li><b>error</b> -- pointer to <b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>array of default keys probably available in the statistics</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_stat_execute(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *args, memcached_stat_fn func, void *context)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>args</b> -- particular state object to query</li> <li><b>func</b> -- <b>memcached_stat_fn</b> callback</li> <li><b>context</b> -- pointer to user supplied context</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indication success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> has the ability to query a <b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> server (or collection of servers) for their current state. Queries to find state return a <b>memcached_stat_st</b> structure. You are responsible for freeing this structure. While it is possible to access the structure directly it is not advisable. <b>memcached_stat_get_value()</b> has been provided to query the structure.</p>
<p><b>memcached_stat_execute()</b> uses the servers found in <b>memcached_stat_st</b> and executes a &quot;stat&quot; command on each server. args is an optional argument that can be passed in to modify the behavior of &quot;stats&quot;. You will need to supply a callback function that will be supplied each pair of values returned by the memcached server.</p>
<p><b>memcached_stat()</b> fetches an array of <b>memcached_stat_st</b> structures containing the state of all available memcached servers. The return value must be freed by the calling application. If called with the <b>MEMCACHED_BEHAVIOR_USE_UDP</b> &lt;#_CPPv4N20memcached_behavior_t26MEMCACHED_BEHAVIOR_USE_UDPE&gt; behavior set, a NULL value is returned and the error parameter is set to <b>MEMCACHED_NOT_SUPPORTED</b> &lt;#_CPPv4N18memcached_return_t23MEMCACHED_NOT_SUPPORTEDE&gt;.</p>
<p><b>memcached_stat_servername()</b> can be used standalone without a <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; to obtain the state of a particular server. &quot;args&quot; is used to define a particular state object (a list of these are not provided for by either the <b>memcached_stat_get_keys()</b> call nor are they defined in the memcached protocol). You must specify the hostname and port of the server you want to obtain information on.</p>
<p><b>memcached_stat_get_value()</b> returns the value of a particular state key. You specify the key you wish to obtain. The key must be null terminated.</p>
<p><b>memcached_stat_get_keys()</b> returns a list of keys that the server has state objects on. You are responsible for freeing this list.</p>
<p>A command line tool, <b>memstat</b>, is provided so that you do not have to write an application to do this.</p> <h2>RETURN VALUE</h2>
<p>Varies, see particular functions.</p>
<p>Any method returning a <b>memcached_stat_st</b> expects you to free the memory allocated for it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
