---

title: "libmemcached_check_configuration(3)"
name: "libmemcached_check_configuration"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmemcached_check_configuration/"
description: "libmemcached_check_configuration – libmemcached Documentation"
---

<p>libmemcached_check_configuration – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached-1.0/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>memcached_st &lt;#_CPPv412memcached_st&gt; *memcached(const char *string, size_t string_length)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>string</b> -- configuration string</li> <li><b>string_length</b> -- length of the configuration string without any terminating zero</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>allocated and initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; libmemcached_check_configuration(const char *option_string, size_t length, char *error_buffer, size_t error_buffer_size)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>option_string</b> -- configuration string</li> <li><b>length</b> -- length of the configuration string without any terminating zero</li> <li><b>error_buffer</b> -- buffer used to store any error message</li> <li><b>error_buffer_size</b> -- available size of the <b>error_buffer</b></li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> implements a custom language for configuring and modifying servers. By passing in an option string you can generate a <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; object that you can use in your application directly.</p> <h3>General Options:</h3> <dl> 
<dt><b>--SERVER=&lt;servername&gt;:&lt;optional_port&gt;/?&lt;optional_weight&gt;</b></dt> 
<dd>Provide a servername to be used by the client. <p>Providing a weight will cause weighting to occur with all hosts with each server getting a default weight of 1.</p> </dd>
</dl><dl> 
<dt><b>--SOCKET=\&quot;&lt;filepath&gt;/?&lt;optional_weight&gt;\&quot;</b></dt> 
<dd>Provide a filepath to a UNIX socket file. Providing a weight will cause weighting to occur with all hosts with each server getting a default weight of 1.</dd>
</dl><dl> 
<dt><b>--VERIFY-KEY</b></dt> 
<dd>Verify that keys that are being used fit within the design of the protocol being used.</dd>
</dl><dl> 
<dt><b>--REMOVE_FAILED_SERVERS</b></dt> 
<dd>Enable the behavior <b>MEMCACHED_BEHAVIOR_REMOVE_FAILED_SERVERS</b> &lt;#_CPPv4N20memcached_behavior_t40MEMCACHED_BEHAVIOR_REMOVE_FAILED_SERVERSE&gt;.</dd>
</dl><dl> 
<dt><b>--BINARY-PROTOCOL</b></dt> 
<dd>Force all connections to use the binary protocol.</dd>
</dl><dl> 
<dt><b>--BUFFER-REQUESTS</b></dt> 
<dd>Please see <b>MEMCACHED_BEHAVIOR_BUFFER_REQUESTS</b> &lt;#_CPPv4N20memcached_behavior_t34MEMCACHED_BEHAVIOR_BUFFER_REQUESTSE&gt;.</dd>
</dl><dl> 
<dt><b>--CONFIGURE-FILE=</b></dt> 
<dd>Provide a configuration file to be used to load requests. Beware that by using a configuration file <b>libmemcached</b> will reset <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; based on information only contained in the file.</dd>
</dl><dl> 
<dt><b>--CONNECT-TIMEOUT=</b></dt> 
<dd>See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for <b>MEMCACHED_BEHAVIOR_CONNECT_TIMEOUT</b> &lt;#_CPPv4N20memcached_behavior_t34MEMCACHED_BEHAVIOR_CONNECT_TIMEOUTE&gt;.</dd>
</dl><dl> 
<dt><b>--DISTRIBUTION=</b></dt> 
<dd>Set the distribution model used by the client. See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for more details.</dd>
</dl><dl> 
<dt><b>--HASH=</b></dt> 
<dd>Set the hashing algorithm used for placing keys on servers.</dd>
</dl><dl> 
<dt><b>--HASH-WITH-NAMESPACE</b></dt> 
<dd>When enabled the prefix key will be added to the key when determining which server to store the data in.</dd>
</dl><dl> 
<dt><b>--NOREPLY</b></dt> 
<dd>Enable &quot;no reply&quot; for all calls that support this. It is highly recommended that you use this option with the binary protocol only.</dd>
</dl><dl> 
<dt><b>--NUMBER-OF-REPLICAS=</b></dt> 
<dd>Set the number of servers that keys will be replicated to.</dd>
</dl><dl> 
<dt><b>--RANDOMIZE-REPLICA-READ</b></dt> 
<dd>Select randomly the server within the replication pool to read from.</dd>
</dl><dl> 
<dt><b>--SORT-HOSTS</b></dt> 
<dd>When adding new servers always calculate their distribution based on sorted naming order.</dd>
</dl><dl> 
<dt><b>--SUPPORT-CAS</b></dt> 
<dd>See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for <b>MEMCACHED_BEHAVIOR_SUPPORT_CAS</b> &lt;#_CPPv4N20memcached_behavior_t30MEMCACHED_BEHAVIOR_SUPPORT_CASE&gt;</dd>
</dl><dl> 
<dt><b>--USE-UDP</b></dt> 
<dd>See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for <b>MEMCACHED_BEHAVIOR_USE_UDP</b> &lt;#_CPPv4N20memcached_behavior_t26MEMCACHED_BEHAVIOR_USE_UDPE&gt;</dd>
</dl><dl> 
<dt><b>--NAMESPACE=</b></dt> 
<dd>A namespace is a container that provides context for keys, only other requests that know the namespace can access these values. This is accomplished by prepending the namespace value to all keys.</dd>
</dl><h3>Memcached Pool Options:</h3> <dl> 
<dt><b>--POOL-MIN</b></dt> 
<dd>Initial size of pool.</dd>
</dl><dl> 
<dt><b>--POOL-MAX</b></dt> 
<dd>Maximize size of the pool.</dd>
</dl><h3>I/O Options:</h3> <dl> 
<dt><b>--TCP-NODELAY</b></dt> 
<dd>See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for <b>MEMCACHED_BEHAVIOR_TCP_NODELAY</b> &lt;#_CPPv4N20memcached_behavior_t30MEMCACHED_BEHAVIOR_TCP_NODELAYE&gt;</dd>
</dl><dl> 
<dt><b>--TCP-KEEPALIVE</b></dt> 
<dd>See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for <b>MEMCACHED_BEHAVIOR_TCP_KEEPALIVE</b></dd>
</dl><dl> 
<dt><b>--RETRY-TIMEOUT=</b></dt> 
<dd>See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for <b>MEMCACHED_BEHAVIOR_RETRY_TIMEOUT</b> &lt;#_CPPv4N20memcached_behavior_t32MEMCACHED_BEHAVIOR_RETRY_TIMEOUTE&gt;</dd>
</dl><dl> 
<dt><b>--SERVER-FAILURE-LIMIT=</b></dt> 
<dd>See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for <b>MEMCACHED_BEHAVIOR_SERVER_FAILURE_LIMIT</b> &lt;#_CPPv4N20memcached_behavior_t39MEMCACHED_BEHAVIOR_SERVER_FAILURE_LIMITE&gt;</dd>
</dl><dl> 
<dt><b>--SND-TIMEOUT=</b></dt> 
<dd>See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for <b>MEMCACHED_BEHAVIOR_SND_TIMEOUT</b> &lt;#_CPPv4N20memcached_behavior_t30MEMCACHED_BEHAVIOR_SND_TIMEOUTE&gt;</dd>
</dl><dl> 
<dt><b>--SOCKET-RECV-SIZE=</b></dt> 
<dd>See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for <b>MEMCACHED_BEHAVIOR_SOCKET_RECV_SIZE</b> &lt;#_CPPv4N20memcached_behavior_t35MEMCACHED_BEHAVIOR_SOCKET_RECV_SIZEE&gt;</dd>
</dl><dl> 
<dt><b>--SOCKET-SEND-SIZE=</b></dt> 
<dd>See <b>memcached_behavior_set()</b> &lt;#_CPPv422memcached_behavior_setP12memcached_st20memcached_behavior_t8uint64_t&gt; for <b>MEMCACHED_BEHAVIOR_SOCKET_SEND_SIZE</b> &lt;#_CPPv4N20memcached_behavior_t35MEMCACHED_BEHAVIOR_SOCKET_SEND_SIZEE&gt;</dd>
</dl><dl> 
<dt><b>--POLL-TIMEOUT=</b></dt> 
<dd>Set the timeout used by <b><a href="/docs/linux/man/3-poll/">poll</a>(3) &lt;https://linux.die.net/man/3/poll&gt;</b>.</dd>
</dl><dl> 
<dt><b>--IO-BYTES-WATERMARK=</b></dt> 

</dl><dl> 
<dt><b>--IO-KEY-PREFETCH=</b></dt> 

</dl><dl> 
<dt><b>--IO-MSG-WATERMARK=</b></dt> 

</dl><dl> 
<dt><b>--TCP-KEEPIDLE</b></dt> 

</dl><dl> 
<dt><b>--RCV-TIMEOUT=</b></dt> 

</dl><h3>Other Options:</h3> <dl> 
<dt><b>INCLUDE</b></dt> 
<dd>Include a file in configuration. Unlike <b>--CONFIGURE-FILE=</b> this will not reset <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt;.</dd>
</dl><dl> 
<dt><b>RESET</b></dt> 
<dd>Reset <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; and continue to process.</dd>
</dl><dl> 
<dt><b>END</b></dt> 
<dd>End configuration processing.</dd>
</dl><dl> 
<dt><b>ERROR</b></dt> 
<dd>End configuration processing and throw an error.</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>LIBMEMCACHED</b></dt> 

</dl><h2>RETURN VALUE</h2>
<p><b>memcached()</b> returns a pointer to the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; that was created (or initialized). On an allocation failure, it returns NULL.</p> <h2>EXAMPLE</h2> 
<pre>const char *config_string=
  &quot;--SERVER=host10.example.com &quot;
  &quot;--SERVER=host11.example.com &quot;
  &quot;--SERVER=host10.example.com&quot;;
memcached_st *memc= memcached(config_string, strlen(config_string));
{
  // ...
}
memcached_free(memc);
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
