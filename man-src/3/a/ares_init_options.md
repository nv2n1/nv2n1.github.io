---

title: "ares_init_options(3)"
name: "ares_init_options"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_init_options/"
description: "ares_init_options, ares_init – Initialize a resolver channel"
---

<p>ares_init_options, ares_init – Initialize a resolver channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
struct ares_server_failover_options {
  unsigned short retry_chance;
  size_t retry_delay;
};
struct ares_options {
  int flags;
  int timeout; /* in seconds or milliseconds, depending on options */
  int tries;
  int ndots;
  unsigned short udp_port;
  unsigned short tcp_port;
  int socket_send_buffer_size;
  int socket_receive_buffer_size;
  struct in_addr *servers;
  int nservers;
  char **domains;
  int ndomains;
  char *lookups;
  ares_sock_state_cb sock_state_cb;
  void *sock_state_cb_data;
  struct apattern *sortlist;
  int nsort;
  int ednspsz;
  char *resolvconf_path;
  char *hosts_path;
  int udp_max_queries;
  int maxtimeout; /* in milliseconds */
  unsigned int qcache_max_ttl; /* in seconds */
  ares_evsys_t evsys;
  struct ares_server_failover_options server_failover_opts;
};
int ares_init_options(ares_channel_t **channelptr,
                      const struct ares_options *options,
                      int optmask);
int ares_init(ares_channel_t **channelptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_init/">ares_init</a>(3)</b> function is equivalent to calling <b>ares_init_options(channelptr, NULL, 0)</b>. It is recommended to use <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</b> instead and to set or make configurable the appropriate options for your application.</p>
<p>The <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</b> function initializes a communications channel for name service lookups. If it returns successfully, <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</b> will set the variable pointed to by <i>channelptr</i> to a handle used to identify the name service channel. The caller should invoke <i><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a>(3)</i> on the handle when the channel is no longer needed.</p>
<p>It is recommended for an application to have at most one ares channel and use this for all DNS queries for the life of the application. When system configuration changes, <i>ares_reinit(3)</i> can be called to reload the configuration if necessary. The recommended concurrent query limit is about 32k queries, but remembering that when specifying AF_UNSPEC for <b>ares_getaddrinfo(3)</b> or <b><a href="/docs/linux/man/3-ares_gethostbyname/">ares_gethostbyname</a>(3)</b>, they may spawn 2 queries internally. The reason for the limit is c-ares does not allow duplicate DNS query ids (which have a maximum of 64k) to be oustanding at a given time, and it must randomly search for an available id thus 32k will limit the number of searches. This limitation should not be a concern for most implementations and c-ares may implement queuing in future releases to lift this limitation.</p>
<p>The <i>optmask</i> parameter generally specifies which fields in the structure pointed to by <i>options</i> are set, as follows:</p>
<dl> 
<dt><b>ARES_OPT_FLAGS</b></dt> 
<dd><b>int <i>flags</i>;</b> <br/> Flags controlling the behavior of the resolver:</dd>
</dl> <dl> 
<dt><b>ARES_FLAG_USEVC</b></dt> 
<dd>Always use TCP queries (the &quot;virtual circuit&quot;) instead of UDP queries. Normally, TCP is only used if a UDP query yields a truncated result.</dd> 
<dt><b>ARES_FLAG_PRIMARY</b></dt> 
<dd>Only query the first server in the list of servers to query.</dd> 
<dt><b>ARES_FLAG_IGNTC</b></dt> 
<dd>If a truncated response to a UDP query is received, do not fall back to TCP; simply continue on with the truncated response.</dd> 
<dt><b>ARES_FLAG_NORECURSE</b></dt> 
<dd>Do not set the &quot;recursion desired&quot; bit on outgoing queries, so that the name server being contacted will not try to fetch the answer from other servers if it doesn't know the answer locally. Be aware that ares will not do the recursion for you. Recursion must be handled by the application calling ares if <i>ARES_FLAG_NORECURSE</i> is set.</dd> 
<dt><b>ARES_FLAG_STAYOPEN</b></dt> 
<dd>Do not close communications sockets when the number of active queries drops to zero.</dd> 
<dt><b>ARES_FLAG_NOSEARCH</b></dt> 
<dd>Do not use the default search domains; only query hostnames as-is or as aliases.</dd> 
<dt><b>ARES_FLAG_NOALIASES</b></dt> 
<dd>Do not honor the HOSTALIASES environment variable, which normally specifies a file of hostname translations.</dd> 
<dt><b>ARES_FLAG_NOCHECKRESP</b></dt> 
<dd>Do not discard responses with the SERVFAIL, NOTIMP, or REFUSED response code or responses whose questions don't match the questions in the request. Primarily useful for writing clients which might be used to test or debug name servers.</dd> 
<dt><b>ARES_FLAG_EDNS</b></dt> 
<dd>Include an EDNS pseudo-resource record (RFC 2671) in generated requests. As of v1.22, this is on by default if flags are otherwise not set.</dd> 
<dt><b>ARES_FLAG_NO_DFLT_SVR</b></dt> 
<dd>Do not attempt to add a default local named server if there are no other servers available. Instead, fail initialization with <i>ARES_ENOSERVER</i>.</dd> 
<dt><b>ARES_FLAG_DNS0x20</b></dt> 
<dd>Enable support for DNS 0x20 as per https://datatracker.ietf.org/doc/html/draft-vixie-dnsext-dns0x20-00 which adds additional entropy to the request by randomizing the case of the query name. Integrators need to ensure they treat DNS name responses as case-insensitive. In rare circumstances this may cause the inability to lookup certain domains if the upstream server or the authoritative server for the domain is non-compliant.</dd>
</dl> <dl> 
<dt><b>ARES_OPT_TIMEOUT</b></dt> 
<dd><b>int <i>timeout</i>;</b> <br/> The number of seconds each name server is given to respond to a query on the first try. See <i>ARES_OPT_TIMEOUTMS</i> which this value is converted into.</dd> 
<dt><b>ARES_OPT_TIMEOUTMS</b></dt> 
<dd><b>int <i>timeout</i>;</b> <br/> The number of milliseconds each name server is given to respond to a query on the first try of any given server. The default is two seconds, however any value below 250ms will automatically be set to 250ms (roughly the RTT half-way around the world). Note that this option is specified with the same struct field as the former <i>ARES_OPT_TIMEOUT</i>, it is but the option bits that tell c-ares how to interpret the number. This option was added in c-ares 1.5.2. <p>As of c-ares 1.32.0, this option is only honored on the first successful query to any given server, after that the timeout is automatically calculated based on prior query history.</p> </dd> 
<dt><b>ARES_OPT_TRIES</b></dt> 
<dd><b>int <i>tries</i>;</b> <br/> The number of tries the resolver will try contacting each name server before giving up. The default is three tries.</dd> 
<dt><b>ARES_OPT_NDOTS</b></dt> 
<dd><b>int <i>ndots</i>;</b> <br/> The number of dots which must be present in a domain name for it to be queried for &quot;as is&quot; prior to querying for it with the default domain extensions appended. The default value is 1 unless set otherwise by resolv.conf or the RES_OPTIONS environment variable. Valid range is 0-15.</dd> 
<dt><b>ARES_OPT_MAXTIMEOUTMS</b></dt> 
<dd><b>int <i>maxtimeout</i>;</b> <br/> The upper bound for timeout between sequential retry attempts. When retrying queries, the timeout is increased from the requested timeout parameter, this caps the value.</dd> 
<dt><b>ARES_OPT_UDP_PORT</b></dt> 
<dd><b>unsigned short <i>udp_port</i>;</b> <br/> The port to use for queries over UDP, in host byte order. The default value is 53, the standard name service port.</dd> 
<dt><b>ARES_OPT_TCP_PORT</b></dt> 
<dd><b>unsigned short <i>tcp_port</i>;</b> <br/> The port to use for queries over TCP, in host byte order. The default value is 53, the standard name service port.</dd> 
<dt><b>ARES_OPT_SERVERS</b></dt> 
<dd><b>struct in_addr *<i>servers</i>;</b> <br/> <b>int <i>nservers</i>;</b> <br/> The list of IPv4 servers to contact, instead of the servers specified in resolv.conf or the local named. In order to allow specification of either IPv4 or IPv6 name servers, the 0 instead.</dd> 
<dt><b>ARES_OPT_DOMAINS</b></dt> 
<dd><b>char **<i>domains</i>;</b> <br/> <b>int <i>ndomains</i>;</b> <br/> The domains to search, instead of the domains specified in resolv.conf or the domain derived from the kernel hostname variable.</dd> 
<dt><b>ARES_OPT_LOOKUPS</b></dt> 
<dd><b>char *<i>lookups</i>;</b> <br/> The lookups to perform for host queries. <i>lookups</i> should be set to a string of the characters &quot;b&quot; or &quot;f&quot;, where &quot;b&quot; indicates a DNS lookup and &quot;f&quot; indicates a lookup in the hosts file.</dd> 
<dt><b>ARES_OPT_SOCK_STATE_CB</b></dt> 
<dd><b>void (*<i>sock_state_cb</i>)(void *data, ares_socket_t socket_fd, int readable, int writable);</b> <br/> <b>void *<i>sock_state_cb_data</i>;</b> <br/> A callback function to be invoked when a socket changes state. <i>socket_fd</i> will be passed the socket whose state has changed; <i>readable</i> will be set to true if the socket should listen for read events, and <i>writable</i> will be set to true if the socket should listen for write events. The value of <i>sock_state_cb_data</i> will be passed as the <i>data</i> argument. The channel lock is held during this callback, if in a multithreaded application, care must be taken to ensure lock order is correct to be able to handle this and avoid deadlocks. <p>Cannot be used with <b>ARES_OPT_EVENT_THREAD</b>.</p> </dd> 
<dt><b>ARES_OPT_SORTLIST</b></dt> 
<dd><b>struct apattern *<i>sortlist</i>;</b> <br/> <b>int <i>nsort</i>;</b> <br/> A list of IP address ranges that specifies the order of preference that results from <i>ares_gethostbyname</i> should be returned in. Note that this can only be used with a sortlist retrieved via <b><a href="/docs/linux/man/3-ares_save_options/">ares_save_options</a>(3)</b> (because <b>struct apattern</b> is opaque); to set a fresh sort list, use <b>ares_set_sortlist(3)</b>.</dd> 
<dt><b>ARES_OPT_SOCK_SNDBUF</b></dt> 
<dd><b>int <i>socket_send_buffer_size</i>;</b> <br/> The send buffer size to set for the socket.</dd> 
<dt><b>ARES_OPT_SOCK_RCVBUF</b></dt> 
<dd><b>int <i>socket_receive_buffer_size</i>;</b> <br/> The receive buffer size to set for the socket.</dd> 
<dt><b>ARES_OPT_EDNSPSZ</b></dt> 
<dd><b>int <i>ednspsz</i>;</b> <br/> The message size to be advertised in EDNS; only takes effect if the <b>ARES_FLAG_EDNS</b> flag is set. Defaults to 1232, the recommended size.</dd> 
<dt><b>ARES_OPT_RESOLVCONF</b></dt> 
<dd><b>char *<i>resolvconf_path</i>;</b> <br/> The path to use for reading the resolv.conf file. The <i>resolvconf_path</i> should be set to a path string, and will be honoured on *nix like systems. The default is <b>/etc/resolv.conf</b></dd> 
<dt><b>ARES_OPT_HOSTS_FILE</b></dt> 
<dd><b>char *<i>hosts_path</i>;</b> <br/> The path to use for reading the hosts file. The <i>hosts_path</i> should be set to a path string, and will be honoured on *nix like systems. The default is <b>/etc/hosts</b></dd> 
<dt><b>ARES_OPT_UDP_MAX_QUERIES</b></dt> 
<dd><b>int <i>udp_max_queries</i>;</b> <br/> The maximum number of udp queries that can be sent on a single ephemeral port to a given DNS server before a new ephemeral port is assigned. Any value of 0 or less will be considered unlimited, and is the default.</dd> 
<dt><b>ARES_OPT_QUERY_CACHE</b></dt> 
<dd><b>unsigned int <i>qcache_max_ttl</i>;</b> <br/> As of c-ares 1.31.0, the query cache is enabled by default with a TTL of 1hr. To disable the query cache, specify this option with a TTL of 0. The query cache is based on the returned TTL in the DNS message. Only fully successful and NXDOMAIN query results will be cached. Fill in the <i>qcache_max_ttl</i> with the maximum number of seconds a query result may be cached which will override a larger TTL in the response message. This must be a non-zero value otherwise the cache will be disabled. Choose a reasonable value for your application such as 300 (5 minutes) or 3600 (1 hour). The query cache is automatically flushed if a server configuration change is made.</dd> 
<dt><b>ARES_OPT_EVENT_THREAD</b></dt> 
<dd><b>ares_evsys_t <i>evsys</i>;</b> <br/> Enable the built-in event thread (Recommended). Introduced in c-ares 1.26.0. Set the <i>evsys</i> parameter to <b>ARES_EVSYS_DEFAULT</b> (0). Other values are reserved for testing and should not be used by integrators. <p>This option cannot be used with the <b>ARES_OPT_SOCK_STATE_CB</b> option, nor the <i>ares_set_socket_functions(3)</i> or <i>ares_set_socket_configure_callback(3)</i> functions.</p> <p>When enabled, the integrator is no longer responsible for notifying c-ares of any events on the file descriptors, so <i><a href="/docs/linux/man/3-ares_process/">ares_process</a>(3)</i> nor <i>ares_process_fd(3)</i> should ever be called when this option is enabled.</p> <p>As of c-ares 1.29.0, when enabled, it will also automatically re-load the system configuration when changes are detected.</p> <p>Use <i>ares_threadsafety(3)</i> to determine if this option is available to be used.</p> <p>Returns <b>ARES_ENOTIMP</b> if this option is passed but not available, and <b>ARES_ESERVFAIL</b> if there is a critical failure during initialization of the event thread.</p> </dd> 
<dt><b>ARES_OPT_SERVER_FAILOVER</b></dt> 
<dd><b>struct ares_server_failover_options <i>server_failover_opts</i>;</b> <br/> Configure server failover retry behavior. When a DNS server fails to respond to a query, c-ares will deprioritize the server. On subsequent queries, servers with fewer consecutive failures will be selected in preference. However, in order to detect when such a server has recovered, c-ares will occasionally retry failed servers by probing with a copy of the query, without affecting the latency of the actual requested query. The <i>ares_server_failover_options</i> structure contains options to control this behavior. The <i>retry_chance</i> field gives the probability (1/N) of retrying a failed server on any given query. Setting to a value of 0 disables retries. The <i>retry_delay</i> field gives the minimum delay in milliseconds that c-ares will wait before retrying a specific failed server. If this option is not specificed then c-ares will use a probability of 10% and a minimum delay of 5 seconds.</dd>
</dl>
<p>The <i>optmask</i> parameter also includes options without a corresponding field in the <b>ares_options</b> structure, as follows:</p>
<dl> 
<dt><b>ARES_OPT_ROTATE</b></dt> 
<dd>Perform round-robin selection of the nameservers configured for the channel for each resolution.</dd> 
<dt><b>ARES_OPT_NOROTATE</b></dt> 
<dd>Do not perform round-robin nameserver selection; always use the list of nameservers in the same order. The default is not to rotate servers, however the system configuration can specify the desire to rotate and this configuration value can negate such a system configuration.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</b> and <b><a href="/docs/linux/man/3-ares_init/">ares_init</a>(3)</b> can return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>Initialization succeeded.</dd> 
<dt><b>ARES_EFILE</b></dt> 
<dd>A configuration file could not be read.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>The process's available memory was exhausted.</dd> 
<dt><b>ARES_ENOTINITIALIZED</b></dt> 
<dd>c-ares library initialization not yet performed.</dd> 
<dt><b>ARES_ENOSERVER</b></dt> 
<dd>No DNS servers were available to use.</dd>
</dl> <h2>NOTES</h2>
<p>When initializing from <b>/etc/resolv.conf,</b> (or, alternatively when specified by the <i>resolvconf_path</i> path location) <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</b> and <b><a href="/docs/linux/man/3-ares_init/">ares_init</a>(3)</b> reads the <i>domain</i> and <i>search</i> directives to allow lookups of short names relative to the domains specified. The <i>domain</i> and <i>search</i> directives override one another. If more than one instance of either <i>domain</i> or <i>search</i> directives is specified, the last occurrence wins. For more information, please see the <b><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a></b>(5) manual page.</p> <h2>SEE ALSO</h2>
<p><b>ares_reinit</b>(3), <b><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a></b>(3), <b><a href="/docs/linux/man/3-ares_dup/">ares_dup</a></b>(3), <b><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a></b>(3), <b><a href="/docs/linux/man/3-ares_save_options/">ares_save_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_set_servers/">ares_set_servers</a></b>(3), <b>ares_set_sortlist</b>(3), <b>ares_threadsafety</b>(3)</p>
