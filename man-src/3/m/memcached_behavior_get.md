---

title: "memcached_behavior_get(3)"
name: "memcached_behavior_get"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_behavior_get/"
description: "memcached_behavior_get – libmemcached Documentation"
---

<p>memcached_behavior_get – libmemcached Documentation</p>
<p>Manipulate the behavior of a memcached_st structure.</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>uint64_t memcached_behavior_get(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_behavior_t flag)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>flag</b> -- <b>memcached_behavior_t</b> to query</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>the vaue set for <b>flag</b></dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_behavior_set(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, memcached_behavior_t flag, uint64_t data)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>flag</b> -- <b>memcached_behavior_t</b> to set</li> <li><b>data</b> -- the value to set for <b>flag</b></li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><p>Changed in version 0.17: The data argument of memcached_behavior_set() was changed from taking a pointer to data value, to taking a uin64_t.</p><dl> 
<dt><b>typedef enum memcached_behavior_t memcached_behavior_t</b></dt> 

</dl><dl> 
<dt><b>enum memcached_behavior_t</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_USE_UDP</b></dt> 
<dd>Causes <b>libmemcached</b> to use the UDP transport when communicating with a memcached server. Not all I/O operations are tested when this behavior is enabled. <p>The following operations will return <b>MEMCACHED_NOT_SUPPORTED</b> &lt;#_CPPv4N18memcached_return_t23MEMCACHED_NOT_SUPPORTEDE&gt; when executed with <b>MEMCACHED_BEHAVIOR_USE_UDP</b> enabled:</p> </dd>
</dl><ul> <li><b>memcached_version()</b> &lt;#_CPPv417memcached_versionP12memcached_st&gt;,</li> <li><b>memcached_stat()</b> &lt;#_CPPv414memcached_statP12memcached_stPcP18memcached_return_t&gt;,</li> <li><b>memcached_get()</b> &lt;#_CPPv413memcached_getP12memcached_stPKc6size_tP6size_tP8uint32_tP18memcached_return_t&gt;,</li> <li><b>memcached_get_by_key()</b> &lt;#_CPPv420memcached_get_by_keyP12memcached_stPKc6size_tPKc6size_tP6size_tP8uint32_tP18memcached_return_t&gt;,</li> <li><b>memcached_mget()</b> &lt;#_CPPv414memcached_mgetP12memcached_stPPCKcPK6size_t6size_t&gt;,</li> <li><b>memcached_mget_by_key()</b> &lt;#_CPPv421memcached_mget_by_keyP12memcached_stPKc6size_tPPCKcPK6size_t6size_t&gt;,</li> <li><b>memcached_fetch()</b> &lt;#_CPPv415memcached_fetchP12memcached_stPcP6size_tP6size_tP8uint32_tP18memcached_return_t&gt;,</li> <li><b>memcached_fetch_result()</b> &lt;#_CPPv422memcached_fetch_resultP12memcached_stP19memcached_result_stP18memcached_return_t&gt;,</li> <li><b>memcached_fetch_execute()</b> &lt;#_CPPv423memcached_fetch_executeP12memcached_stP20memcached_execute_fnPv8uint32_t&gt;.</li>
</ul><p>All other operations are tested but are executed in a 'fire-and-forget' mode, in which once the client has executed the operation, no attempt will be made to ensure the operation has been received and acted on by the server.</p><p>libmemcached does not allow TCP and UDP servers to be shared within the same libmemcached client 'instance'. An attempt to add a TCP server when this behavior is enabled will result in a MEMCACHED_INVALID_HOST_PROTOCOL &lt;#_CPPv4N18memcached_return_t31MEMCACHED_INVALID_HOST_PROTOCOLE&gt;, as will attempting to add a UDP server when this behavior has not been enabled.</p><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_NO_BLOCK</b></dt> 
<dd>This enables <b>SO_LINGER</b> only, so the <b><a href="/docs/linux/man/2-close/">close</a>(2) &lt;https://linux.die.net/man/2/close&gt;</b> call on the socket returns immediately. I/O is always handled asynchronously in recent versions of <b>libmemcached</b>.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_SND_TIMEOUT</b></dt> 
<dd>This sets the microsecond behavior of the socket against the SO_SNDTIMEO flag.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_RCV_TIMEOUT</b></dt> 
<dd>This sets the microsecond behavior of the socket against the SO_RCVTIMEO flag.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_TCP_NODELAY</b></dt> 
<dd>Disables Nagle's algorithm. See RFC 896 &lt;https://tools.ietf.org/html/rfc896&gt;.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_HASH</b></dt> 
<dd>Set the <b>hash algorithm</b> &lt;#_CPPv416memcached_hash_t&gt; used for keys. <p>Each hash has its advantages and its weaknesses. If you don't know or don't care, just go with the default.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_DISTRIBUTION</b></dt> 
<dd>Setting a <b>memcached_server_distribution_t</b> you can enable different means of distributing values to servers. <p>The default method is <b>MEMCACHED_DISTRIBUTION_MODULA</b> (hash of the key modulo number of servers).</p> <p>You can enable consistent hashing by setting <b>MEMCACHED_DISTRIBUTION_CONSISTENT</b>. Consistent hashing delivers better distribution and allows servers to be added to the cluster with minimal cache losses.</p> <p>Currently <b>MEMCACHED_DISTRIBUTION_CONSISTENT</b> is an alias for the value <b>MEMCACHED_DISTRIBUTION_CONSISTENT_KETAMA</b>.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_CACHE_LOOKUPS</b></dt> 

</dl><p>Deprecated since version 0.46(?): DNS lookups are now always cached until an error occurs with the server.</p><p>Memcached can cache named lookups so that DNS lookups are made only once.</p><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_SUPPORT_CAS</b></dt> 
<dd>Support CAS operations (this is not enabled by default at this point in the server since it imposes a slight performance penalty).</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_KETAMA</b></dt> 
<dd>Sets the default distribution to <b>MEMCACHED_DISTRIBUTION_CONSISTENT_KETAMA</b> and the hash to <b>MEMCACHED_HASH_MD5</b> &lt;#_CPPv4N16memcached_hash_t18MEMCACHED_HASH_MD5E&gt;.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_KETAMA_WEIGHTED</b></dt> 
<dd>Sets the default distribution to <b>MEMCACHED_DISTRIBUTION_CONSISTENT_KETAMA</b> with the weighted tests. Makes the default hashing algorithm for keys use <b>MEMCACHED_HASH_MD5</b> &lt;#_CPPv4N16memcached_hash_t18MEMCACHED_HASH_MD5E&gt;.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_KETAMA_HASH</b></dt> 
<dd>Sets the <b>hashing algorithm</b> &lt;#_CPPv416memcached_hash_t&gt; for host mapping on continuum.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_KETAMA_COMPAT</b></dt> 
<dd>Sets the compatibility mode. The value can be set to either <b>MEMCACHED_KETAMA_COMPAT_LIBMEMCACHED</b> (this is the default) or <b>MEMCACHED_KETAMA_COMPAT_SPY</b> to be compatible with the SPY Memcached client for Java.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_POLL_TIMEOUT</b></dt> 
<dd>Modify the timeout in milliseconds value that is used by poll. The default value is -1. An signed int must be passed to <b>memcached_behavior_set()</b> to change this value (this requires casting). For <b>memcached_behavior_get()</b> a 'signed int' value will be cast and returned as 'unsigned long long'.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_USER_DATA</b></dt> 
<dd>Deprecated since version &lt;: 0.30  </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_BUFFER_REQUESTS</b></dt> 
<dd>Enabling buffered IO causes commands to &quot;buffer&quot; instead of being sent. Any action that gets data causes this buffer to be be sent to the remote connection. Quiting the connection or closing down the connection will also cause the buffered data to be pushed to the remote connection.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_VERIFY_KEY</b></dt> 
<dd>Enabling this will cause <b>libmemcached</b> to test all keys to verify that they are valid keys.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_SORT_HOSTS</b></dt> 
<dd>Enabling this will cause hosts that are added to be placed in the host list in sorted order. This will defeat consistent hashing.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_CONNECT_TIMEOUT</b></dt> 
<dd>Set the timeout during socket connection in milliseconds. Specifying -1 means an infinite time‐out.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_BINARY_PROTOCOL</b></dt> 
<dd>Enable the use of the binary protocol. Please note that you cannot toggle this flag on an open connection.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_IO_MSG_WATERMARK</b></dt> 
<dd>Set this value to tune the number of messages that may be sent before <b>libmemcached</b> should start to automatically drain the input queue. <p>Setting this value to high, may cause <b>libmemcached</b> to deadlock (trying to send data, but the send will block because the input buffer in the kernel is full).</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_IO_BYTES_WATERMARK</b></dt> 
<dd>Set this value to tune the number of bytes that may be sent before <b>libmemcached</b> should start to automatically drain the input queue (need at least 10 IO requests sent without reading the input buffer). <p>Setting this value to high, may cause libmemcached to deadlock (trying to send data, but the send will block because the input buffer in the kernel is full).</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_IO_KEY_PREFETCH</b></dt> 
<dd>The binary protocol works a bit different than the textual protocol in that a multiget is implemented as a pipe of single get-operations which are sent to the server in a chunk. <p>If you are using large multigets from your application, you may improve the latency of the gets by setting this value so you send out the first chunk of requests when you hit the specified limit. It allows the servers to start processing the requests to send the data back while the rest of the requests are created and sent to the server.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_NOREPLY</b></dt> 
<dd>Set this value to specify that you really don't care about the result from your storage commands (set, add, replace, append, prepend).</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_NUMBER_OF_REPLICAS</b></dt> 
<dd>Specify the number of replicas <b>libmemcached</b> should store of each item (on different servers). <p>This replication does not dedicate certain memcached servers to store the replicas in, but instead it will store the replicas together with all of the other objects (on the 'n' next servers specified in your server list).</p> <p>Requires the binary protocol and only supports (M)GET/SET/DELETE.</p> <p><b>NOTE</b>: <b>libmemcached</b> does not guarantee nor enforce any consistency.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_RANDOMIZE_REPLICA_READ</b></dt> 
<dd>Allows randomizing the replica reads starting point. Normally the read is done from primary server and in case of failure the read is done from primary + 1, then primary + 2 all the way to 'n' replicas. <p>This allows distributing read load to multiple servers with the expense of more write traffic.</p> <p><b>NOTE</b>: Only errors to communicate with a server are considered failures, so <b>MEMCACHED_NOTFOUND</b> &lt;#_CPPv4N18memcached_return_t18MEMCACHED_NOTFOUNDE&gt; does <i>not</i> account for failure.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_CORK</b></dt> 
<dd>Deprecated since version ?: This option has been deprecated with the behavior now built in and used appropriately on selected platforms.  </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_KEEPALIVE</b></dt> 
<dd>Enable TCP_KEEPALIVE behavior.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_KEEPALIVE_IDLE</b></dt> 
<dd>Specify time, in seconds, to mark a connection as idle. This is only available as an option on Linux.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_SOCKET_SEND_SIZE</b></dt> 
<dd>Find the current size of SO_SNDBUF. A value of 0 means either an error occurred or no hosts were available. It is safe to assume system default if this occurs. <p>If an error occurs you can check the last cached errno to find the specific error.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_SOCKET_RECV_SIZE</b></dt> 
<dd>Find the current size of SO_RCVBUF. A value of 0 means either an error occurred or no hosts were available. It is safe to assume system default if this occurs. <p>If an error occurs you can check the last cached errno to find the specific error.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_SERVER_FAILURE_LIMIT</b></dt> 
<dd>Deprecated since version 0.48: See <b>MEMCACHED_BEHAVIOR_REMOVE_FAILED_SERVERS</b>  <p>Set this value to enable the server be removed after continuous <b>MEMCACHED_BEHAVIOR_SERVER_FAILURE_LIMIT</b> times connection failure.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_AUTO_EJECT_HOSTS</b></dt> 
<dd>Deprecated since version 0.48: See <b>MEMCACHED_BEHAVIOR_REMOVE_FAILED_SERVERS</b>  <p>If enabled any hosts which have been flagged as disabled will be removed from the list of servers in the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure. This must be used in combination with <b>MEMCACHED_BEHAVIOR_SERVER_FAILURE_LIMIT</b>.</p> </dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_REMOVE_FAILED_SERVERS</b></dt> 
<dd>If enabled any hosts which have been flagged as disabled will be removed from the list of servers in the <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; structure.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_RETRY_TIMEOUT</b></dt> 
<dd>When enabled a host which is problematic will only be checked for usage based on the amount of time set by this behavior. The value is in seconds.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_BEHAVIOR_HASH_WITH_PREFIX_KEY</b></dt> 
<dd>When enabled the prefix key will be added to the key when determining server by hash. See <b>MEMCACHED_CALLBACK_NAMESPACE</b> &lt;#_CPPv4N20memcached_callback_t28MEMCACHED_CALLBACK_NAMESPACEE&gt; for additional information.</dd>
</dl><dl> 
<dt><b>typedef enum memcached_server_distribution_t memcached_server_distribution_t</b></dt> 

</dl><dl> 
<dt><b>enum memcached_server_distribution_t</b></dt> 

</dl><dl> 
<dt><b>enumerator MEMCACHED_DISTRIBUTION_MODULA</b></dt> 
<dd>Distribute keys by hash modulo number of servers.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_DISTRIBUTION_CONSISTENT</b></dt> 
<dd>Alias for <b>MEMCACHED_DISTRIBUTION_CONSISTENT_KETAMA</b>.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_DISTRIBUTION_CONSISTENT_KETAMA</b></dt> 
<dd>Unweighted consistent key distribution.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_DISTRIBUTION_RANDOM</b></dt> 
<dd>Distribute keys by <b><a href="/docs/linux/man/3-rand/">rand</a>(3) &lt;https://linux.die.net/man/3/rand&gt;</b> modulo number of servers.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_DISTRIBUTION_CONSISTENT_KETAMA_SPY</b></dt> 
<dd>Unweighted consistent key distribution compatible with the SPY client.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_DISTRIBUTION_CONSISTENT_WEIGHTED</b></dt> 
<dd>Weighted consistent key distribution.</dd>
</dl><dl> 
<dt><b>enumerator MEMCACHED_DISTRIBUTION_VIRTUAL_BUCKET</b></dt> 
<dd>Consistent key distribution by virtual buckets.</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> behavior can be modified by using <b>memcached_behavior_set()</b>. Default behavior is the library strives to be quick and accurate. Some behavior, while being faster, can also result in not entirely accurate behavior (for instance, <b>memcached_set()</b> &lt;#_CPPv413memcached_setP12memcached_stPKc6size_tPKc6size_t6time_t8uint32_t&gt; will always respond with <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt;).</p>
<p><b>memcached_behavior_get()</b> takes a behavior <b>flag</b> and returns whether or not that behavior is currently enabled in the client.</p>
<p><b>memcached_behavior_set()</b> changes the value of a particular option of the client. It takes both a <b>flag</b> and a <b>value</b>. For simple on or off options you just need to pass in a value of 1. Calls to <b>memcached_behavior_set()</b> will flush and reset all connections.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_behavior_get()</b> returns either the current value of the key, or 0 or 1 on simple flag behaviors (1 being enabled). <b>memcached_behavior_set()</b> returns failure or success.</p> <h2>NOTES</h2>
<p>The <b>data</b> argument of <b>memcached_behavior_set()</b> was changed in version 0.17 from taking a pointer to data value, to taking a uin64_t.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-setsockopt/">setsockopt</a>(3) &lt;https://linux.die.net/man/3/setsockopt&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b></p>
