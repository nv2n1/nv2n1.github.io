---
title: "Memcached::libmemcached::memcached_behavior(3)"
name: "memcached-libmemcached-memcached_behavior"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached-memcached_behavior/"
description: "memcached_behavior_get, memcached_behavior_set – Manipulate behavior"
---

<p>memcached_behavior_get, memcached_behavior_set – Manipulate behavior</p> <h2>LIBRARY</h2>
<p>C Client Library for memcached (libmemcached, -lmemcached)</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;memcached.h&gt;
  uint64_t
    memcached_behavior_get (memcached_st *ptr,
                            memcached_behavior flag);
  memcached_return_t
    memcached_behavior_set (memcached_st *ptr,
                            memcached_behavior flag,
                            uint64_t data);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) behavior can be modified by use <b>memcached_behavior_set()</b>. Default behavior is the library strives to be quick and accurate. Some behavior, while being faster, can also result in not entirely accurate behavior (for instance, <b>memcached_set()</b> will always respond with &quot;MEMCACHED_SUCCESS&quot;).</p>
<p><b>memcached_behavior_get()</b> takes a behavior flag and returns whether or not that behavior is currently enabled in the client.</p>
<p><b>memcached_behavior_set()</b> changes the value of a particular option of the client. It takes both a flag (listed below) and a value. For simple on or off options you just need to pass in a value of 1. Calls to <b>memcached_behavior_set()</b> will flush and reset all connections.</p>
<dl> 
<dt>MEMCACHED_BEHAVIOR_USE_UDP</dt> 
<dd>Causes <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) to use the UDP transport when communicating with a memcached server. Not all I/O operations are supported when this behavior is enababled. The following operations will return &quot;MEMCACHED_NOT_SUPPORTED&quot; when executed with the MEMCACHED_BEHAVIOR_USE_UDP enabled: <b>memcached_version()</b>, <b>memcached_stat()</b>, <b>memcached_get()</b>, <b>memcached_get_by_key()</b>, <b>memcached_mget()</b>, <b>memcached_mget_by_key()</b>, <b>memcached_fetch()</b>, <b>memcached_fetch_result()</b>, <b>memcached_value_fetch()</b>. <p>All other operations are supported but are executed in a 'fire-and-forget' mode, in which once the client has executed the operation, no attempt will be made to ensure the operation has been received and acted on by the server.</p> <p><b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) does not allow TCP and UDP servers to be shared within the same <b>libmemached</b>(3) client 'instance'. An attempt to add a TCP server when this behavior is enabled will result in a &quot;MEMCACHED_INVALID_HOST_PROTOCOL&quot;, as will attempting to add a UDP server when this behavior has not been enabled.</p> </dd> 
<dt>MEMCACHED_BEHAVIOR_NO_BLOCK</dt> 
<dd>Causes <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) to use asychronous IO. This is the fastest transport available for storage functions.</dd> 
<dt>MEMCACHED_BEHAVIOR_SND_TIMEOUT</dt> 
<dd>This sets the microsecond behavior of the socket against the SO_SNDTIMEO flag. In cases where you cannot use non-blocking IO this will allow you to still have timeouts on the sending of data.</dd> 
<dt>MEMCACHED_BEHAVIOR_RCV_TIMEOUT</dt> 
<dd>This sets the microsecond behavior of the socket against the SO_RCVTIMEO flag. In cases where you cannot use non-blocking IO this will allow you to still have timeouts on the reading of data.</dd> 
<dt>MEMCACHED_BEHAVIOR_TCP_NODELAY</dt> 
<dd>Turns on the no-delay feature for connecting sockets (may be faster in some environments).</dd> 
<dt>MEMCACHED_BEHAVIOR_HASH</dt> 
<dd>Makes the default hashing algorithm for keys use MD5. The value can be set to either MEMCACHED_HASH_DEFAULT, MEMCACHED_HASH_MD5, MEMCACHED_HASH_CRC, MEMCACHED_HASH_FNV1_64, MEMCACHED_HASH_FNV1A_64, MEMCACHED_HASH_FNV1_32, MEMCACHED_HASH_FNV1A_32, MEMCACHED_HASH_JENKINS, MEMCACHED_HASH_HSIEH, and MEMCACHED_HASH_MURMUR. Each hash has it's advantages and it's weaknesses. If you don't know or don't care, just go with the default. Support for MEMCACHED_HASH_HSIEH is a compile time option that is disabled by default. To enable support for this hashing algorithm, configure and build libmemcached with the --enable-hash_hsieh.</dd> 
<dt>MEMCACHED_BEHAVIOR_DISTRIBUTION</dt> 
<dd>Using this you can enable different means of distributing values to servers. The default method is MEMCACHED_DISTRIBUTION_MODULA. You can enable consistent hashing by setting MEMCACHED_DISTRIBUTION_CONSISTENT. Consistent hashing delivers better distribution and allows servers to be added to the cluster with minimal cache losses. Currently MEMCACHED_DISTRIBUTION_CONSISTENT is an alias for the value MEMCACHED_DISTRIBUTION_CONSISTENT_KETAMA.</dd> 
<dt>MEMCACHED_BEHAVIOR_CACHE_LOOKUPS</dt> 
<dd>Memcached can cache named lookups so that DNS lookups are made only once.</dd> 
<dt>MEMCACHED_BEHAVIOR_SUPPORT_CAS</dt> 
<dd>Support CAS operations (this is not enabled by default at this point in the server since it imposes a slight performance penalty).</dd> 
<dt>MEMCACHED_BEHAVIOR_KETAMA</dt> 
<dd>Sets the default distribution to MEMCACHED_DISTRIBUTION_CONSISTENT_KETAMA and the hash to MEMCACHED_HASH_MD5.</dd> 
<dt>MEMCACHED_BEHAVIOR_KETAMA_WEIGHTED</dt> 
<dd>Sets the default distribution to MEMCACHED_DISTRIBUTION_CONSISTENT_KETAMA with the weighted support. and the hash to MEMCACHED_HASH_MD5.</dd> 
<dt>MEMCACHED_BEHAVIOR_KETAMA_HASH</dt> 
<dd>Sets the hashing algorithm for host mapping on continuum. The value can be set to either MEMCACHED_HASH_DEFAULT, MEMCACHED_HASH_MD5, MEMCACHED_HASH_CRC, MEMCACHED_HASH_FNV1_64, MEMCACHED_HASH_FNV1A_64, MEMCACHED_HASH_FNV1_32, and MEMCACHED_HASH_FNV1A_32.</dd> 
<dt>MEMCACHED_BEHAVIOR_KETAMA_COMPAT</dt> 
<dd>Sets the compatibility mode. The value can be set to either MEMCACHED_KETAMA_COMPAT_LIBMEMCACHED (this is the default) or MEMCACHED_KETAMA_COMPAT_SPY to be compatible with the SPY Memcached client for Java.</dd> 
<dt>MEMCACHED_BEHAVIOR_POLL_TIMEOUT</dt> 
<dd>Modify the timeout value that is used by <b>poll()</b>. The default value is -1. An signed int pointer must be passed to <b>memcached_behavior_set()</b> to change this value. For <b>memcached_behavior_get()</b> a signed int value will be cast and returned as the unsigned long long.</dd> 
<dt>MEMCACHED_BEHAVIOR_USER_DATA</dt> 
<dd>This allows you to store a pointer to a specifc piece of data. This can be retrieved from inside of <b>memcached_fetch_execute()</b>. Cloning a memcached_st <p>will copy the pointer to the clone. This was deprecated in 0.14 in favor of <b><a href="/docs/linux/man/3-memcached_callback_set/">memcached_callback_set</a></b>(3). This will be removed in 0.15.</p> </dd> 
<dt>MEMCACHED_BEHAVIOR_BUFFER_REQUESTS</dt> 
<dd>Enabling buffered IO causes commands to &quot;buffer&quot; instead of being sent. Any action that gets data causes this buffer to be be sent to the remote connection. Quiting the connection or closing down the connection will also cause the buffered data to be pushed to the remote connection.</dd> 
<dt>MEMCACHED_BEHAVIOR_VERIFY_KEY</dt> 
<dd>Enabling this will cause <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) to test all keys to verify that they are valid keys.</dd> 
<dt>MEMCACHED_BEHAVIOR_SORT_HOSTS</dt> 
<dd>Enabling this will cause hosts that are added to be placed in the host list in sorted order. This will defeat consisten hashing.</dd> 
<dt>MEMCACHED_BEHAVIOR_CONNECT_TIMEOUT</dt> 
<dd>In non-blocking mode this changes the value of the timeout during socket connection.</dd> 
<dt>MEMCACHED_BEHAVIOR_BINARY_PROTOCOL</dt> 
<dd>Enable the use of the binary protocol. Please note that you cannot toggle this flag on an open connection.</dd> 
<dt>MEMCACHED_BEHAVIOR_SERVER_FAILURE_LIMIT</dt> 
<dd>Set this value to enable the server be removed after continuous MEMCACHED_BEHAVIOR_SERVER_FAILURE_LIMIT times connection failure.</dd> 
<dt>MEMCACHED_BEHAVIOR_IO_MSG_WATERMARK</dt> 
<dd>Set this value to tune the number of messages that may be sent before libmemcached should start to automatically drain the input queue. Setting this value to high, may cause libmemcached to deadlock (trying to send data, but the send will block because the input buffer in the kernel is full).</dd> 
<dt>MEMCACHED_BEHAVIOR_IO_BYTES_WATERMARK</dt> 
<dd>Set this value to tune the number of bytes that may be sent before libmemcached should start to automatically drain the input queue (need at least 10 IO requests sent without reading the input buffer). Setting this value to high, may cause libmemcached to deadlock (trying to send data, but the send will block because the input buffer in the kernel is full).</dd> 
<dt>MEMCACHED_BEHAVIOR_IO_KEY_PREFETCH</dt> 
<dd>The binary protocol works a bit different than the textual protocol in that a multiget is implemented as a pipe of single get-operations which are sent to the server in a chunk. If you are using large multigets from your application, you may improve the latency of the gets by setting this value so you send out the first chunk of requests when you hit the specified limit. It allows the servers to start processing the requests to send the data back while the rest of the requests are created and sent to the server.</dd> 
<dt>MEMCACHED_BEHAVIOR_NOREPLY</dt> 
<dd>Set this value to specify that you really don't care about the result from your storage commands (set, add, replace, append, prepend).</dd> 
<dt>MEMCACHED_BEHAVIOR_NUMBER_OF_REPLICAS</dt> 
<dd>If you just want &quot;a poor mans HA&quot;, you may specify the numbers of replicas libmemcached should store of each item (on different servers). This replication does not dedicate certain memcached servers to store the replicas in, but instead it will store the replicas together with all of the other objects (on the 'n' next servers specified in your server list).</dd> 
<dt>MEMCACHED_BEHAVIOR_RANDOMIZE_REPLICA_READ</dt> 
<dd>Allows randomizing the replica reads starting point. Normally the read is done from primary server and in case of miss the read is done from primary + 1, then primary + 2 all the way to 'n' replicas. If this option is set on the starting point of the replica reads is randomized between the servers. This allows distributing read load to multiple servers with the expense of more write traffic.</dd> 
<dt>MEMCACHED_BEHAVIOR_CORK</dt> 
<dd>Enable TCP_CORK behavior. This is only available as an option Linux. MEMCACHED_NO_SERVERS is returned if no servers are available to test with. MEMCACHED_NOT_SUPPORTED is returned if we were not able to determine if support was available. All other responses then MEMCACHED_SUCCESS report an error of some sort. This behavior also enables MEMCACHED_BEHAVIOR_TCP_NODELAY when set.</dd> 
<dt>MEMCACHED_BEHAVIOR_KEEPALIVE</dt> 
<dd>Enable TCP_KEEPALIVE behavior.</dd> 
<dt>MEMCACHED_BEHAVIOR_KEEPALIVE_IDLE</dt> 
<dd>Specify time, in seconds, to mark a connection as idle. This is only available as an option Linux.</dd> 
<dt>MEMCACHED_BEHAVIOR_SOCKET_SEND_SIZE</dt> 
<dd>Find the current size of SO_SNDBUF. A value of 0 means either an error occurred or no hosts were available. It is safe to assume system default if this occurs.</dd> 
<dt>MEMCACHED_BEHAVIOR_SOCKET_RECV_SIZE</dt> 
<dd>Find the current size of SO_RCVBUF. A value of 0 means either an error occurred or no hosts were available. It is safe to assume system default if this occurs.</dd> 
<dt>MEMCACHED_BEHAVIOR_SERVER_FAILURE_LIMIT</dt> 
<dd>This number of times a host can have an error before it is disabled.</dd> 
<dt>MEMCACHED_BEHAVIOR_AUTO_EJECT_HOSTS</dt> 
<dd>If enabled any hosts which have been flagged as disabled will be removed from the list of servers in the memcached_st structure. This must be used in combination with MEMCACHED_BEHAVIOR_SERVER_FAILURE_LIMIT.</dd> 
<dt>MEMCACHED_BEHAVIOR_RETRY_TIMEOUT</dt> 
<dd>When enabled a host which is problematic will only be checked for usage based on the amount of time set by this behavior.</dd>
</dl> <h2>RETURN</h2>
<p><b>memcached_behavior_get()</b> returns either the current value of the get, or 0 or 1 on simple flag behaviors (1 being enabled). <b>memcached_behavior_set()</b> returns failure or success.</p> <h2>NOTES</h2>
<p><b>memcached_behavior_set()</b> in version .17 was changed from taking a pointer to data value, to taking a uin64_t.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://launchpad.net/libmemcached&gt;</p> <h2>AUTHOR</h2>
<p>Brian Aker, &lt;brian@tangent.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a></b>(3) <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a></b>(3)</p>
