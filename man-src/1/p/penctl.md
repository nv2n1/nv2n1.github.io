---
title: "penctl(1)"
name: "penctl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-penctl/"
description: "penctl – control a running pen load balancer"
---

<p>penctl – control a running pen load balancer</p>
 <h2>SYNOPSIS</h2>
<pre><code>penctl host:port|/path/to/socket command</code></pre><h2>EXAMPLE</h2>
<p>penctl lbhost:8888 roundrobin</p>
<p>Turns off client tracking on the load balancer running on lbhost.</p>
<p>penctl /var/run/pen/tmp/ctrl status</p>
<p>Prints status information in html format.</p>
 <h2>DESCRIPTION</h2>
<p><i>Penctl</i> connects to the optional control socket on a pen load balancer. It reads commands from the command line, performs minimal syntax checking and sends them to pen. Replies, if any, are printed on stdout.</p>
<p>The program can also be used through the cgi script penctl.cgi, which allows pen to be controlled from any web browser.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>host:port</i></dt> 
<dd>Specifies a control port where the load balancer listens for commands.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><i>abort_on_error</i></dt> 
<dd>Call abort() when a fatal error is encountered. This will create a core file which allows further troubleshooting. Disabled by default.</dd> 
<dt><i>no abort_on_error</i></dt> 
<dd>Exit normally on fatal error with an error code which indicates failure.</dd> 
<dt><i>acl N permit|deny sourceip4 [mask]</i></dt> 
<dd>Adds an entry to access list N, where N is a number from 0 to 9. The source and mask addresses are in the usual dotted quad notation. If mask is omitted, it defaults to 255.255.255.255.  </dd> 
<dt><i>acl N permit|deny sourceip6[/length]</i></dt> 
<dd>If the source address contains the character ':', the address is interpreted as IPv6. Unlike IPv4 access entries, a length is used to indicate the mask. If length is omitted, it defaults to 128.  </dd> 
<dt><i>acl N permit|deny country NN</i></dt> 
<dd>If the source address is the special word &quot;country&quot;, a two-letter country code can be used to restrict access to the load balancer. For this to work, pen must be built with geoip support.</dd> 
<dt><i>no acl N</i></dt> 
<dd>Deletes all entries from access list N. The resulting access list permits all traffic.</dd> 
<dt><i>ascii</i></dt> 
<dd>Communication dumps in ascii format (cf option -a).</dd> 
<dt><i>no ascii</i></dt> 
<dd>Communication dumps in hex format.</dd> 
<dt><i>blacklist</i></dt> 
<dd>Return current blacklist time in seconds.</dd> 
<dt><i>blacklist T</i></dt> 
<dd>Set the blacklist time in seconds.</dd> 
<dt><i>block</i></dt> 
<dd>Do not make sockets nonblocking. This is obsolete as of 0.26.0 and does nothing.</dd> 
<dt><i>no block</i></dt> 
<dd>Make sockets nonblocking.</dd> 
<dt><i>client_acl N</i></dt> 
<dd>Check connecting clients against access list N (default 0).</dd> 
<dt><i>clients_max [N]</i></dt> 
<dd>With argument, increase the maximum number of known clients. Returns max number of clients.</dd> 
<dt><i>close N</i></dt> 
<dd>Close connection N</dd> 
<dt><i>connection N</i></dt> 
<dd>Display some basic information about connection N.</dd> 
<dt><i>conn_max [N]</i></dt> 
<dd>With argument, increase the max number of simultaneous connections. Returns max number.</dd> 
<dt><i>control</i></dt> 
<dd>Return address and port where pen listens for control connections.</dd> 
<dt><i>control_acl N</i></dt> 
<dd>Check accesses to the control port against access list N (default 0).</dd> 
<dt><i>debug</i></dt> 
<dd>Return current debug level.</dd> 
<dt><i>debug N</i></dt> 
<dd>Set debug level to N.</dd> 
<dt><i>delayed_forward</i></dt> 
<dd>Always wait for the next round of the main loop before forwarding data. Normally pen tries to do that immediately. This is obsolete as of 0.26.0 and does nothing.</dd> 
<dt><i>no delayed_forward</i></dt> 
<dd>Try to forward data immediately, to avoid the overhead of copying it to a temporary buffer and waiting for the next main loop round.</dd> 
<dt><i>dsr_if IF</i></dt> 
<dd>Use IF as the interface for Direct Server Return.</dd> 
<dt><i>dummy</i></dt> 
<dd>Act as a dummy web server with very limited functionality but high performance. Only useful for testing. Disabled by default.</dd> 
<dt><i>no dummy</i></dt> 
<dd>Do not act as a dummy web server.</dd> 
<dt><i>epoll</i></dt> 
<dd>Use epoll for event management (Linux). This is the default on Linux.</dd> 
<dt><i>exit</i></dt> 
<dd>Exit. Only available if pen was started with the -X option.</dd> 
<dt><i>hash</i></dt> 
<dd>Use a hash on the client IP address for initial server selection.</dd> 
<dt><i>no hash</i></dt> 
<dd>Do not use a hash.</dd> 
<dt><i>http</i></dt> 
<dd>Add X-Forwarded-For headers to http requests.</dd> 
<dt><i>no http</i></dt> 
<dd>Do not add X-Forwarded-For headers.</dd> 
<dt><i>idle_timeout N</i></dt> 
<dd>Close connections that have been inactive for N seconds. Default 0 = never close.</dd> 
<dt><i>idlers [N]</i></dt> 
<dd>Create N reliable idle connections to the backend servers. Without argument, display the current/requested number of reliable idlers.</dd> 
<dt><i>include FILE</i></dt> 
<dd>Read commands from file.</dd> 
<dt><i>kqueue</i></dt> 
<dd>Use kqueue for event management (FreeBSD, NetBSD, OpenBSD). This is the default on the systems that have it.</dd> 
<dt><i>listen</i></dt> 
<dd>Return local address and port pen listens to for incoming client connections.</dd> 
<dt><i>listen [address:]:port</i></dt> 
<dd>Close the listening socket and reopen using specified address (optional) and port.</dd> 
<dt><i>log</i></dt> 
<dd>Show where pen is logging, if anywhere.</dd> 
<dt><i>log FILE</i></dt> 
<dd>Log to FILE.</dd> 
<dt><i>mode</i></dt> 
<dd>Write a summary of the current mode of operation. The listed modes are block, delayed_forward, hash, roundrobin, stubborn.</dd> 
<dt><i>no log</i></dt> 
<dd>Turn off logging.</dd> 
<dt><i>pending_max N</i></dt> 
<dd>Max allowed number of pending nonblocking connections. Default 100, minimum 1.</dd> 
<dt><i>pid</i></dt> 
<dd>Return the process id of the running daemon.</dd> 
<dt><i>poll</i></dt> 
<dd>Use poll for event management.</dd> 
<dt><i>prio</i></dt> 
<dd>Use the priority based algorithm.</dd> 
<dt><i>no prio</i></dt> 
<dd>Do not use the priority based algorithm.</dd> 
<dt><i>recent [N]</i></dt> 
<dd>Shows which clients have connected in the last N seconds (default 300).</dd> 
<dt><i>roundrobin</i></dt> 
<dd>Use round-robin server selection without client tracking</dd> 
<dt><i>no roundrobin</i></dt> 
 
<dt><i>select</i></dt> 
<dd>Use select for event management.</dd> 
<dt><i>server N [ acl A | address A | port P | max M | hard H | blacklist T | weight W | prio P ]</i></dt> 
<dd>Change acl, address, port, weight, priority and/or max connections for server N, or blacklist it for T seconds.</dd> 
<dt><i>servers</i></dt> 
<dd>List address, port, weight, priority and max number of simultaneous connections for each remote server.</dd> 
<dt><i>socket N</i></dt> 
<dd>Show to which connection socket N belongs.</dd> 
<dt><i>source IP</i></dt> 
<dd>Set the local address to IP for upstream connections, i.e. where Pen connects to backend servers.</dd> 
<dt><i>ssl_ciphers CIPHERS</i></dt> 
<dd>Choose list of available SSL ciphers, specified in the format described in https://www.openssl.org/docs/apps/ciphers.html.</dd> 
<dt><i>ssl_client_renegotiation_interval S</i></dt> 
<dd>Allowing the client to request renegotiation is a potential denial of service vector. This command specifies the minimum number of seconds the client has to wait between requests for renegotiation requests. Default 3600 = effectively disabled.</dd> 
<dt><i>ssl_ocsp_response FILENAME</i></dt> 
<dd>Specifies the location of a file containing a pre-fetched OCSP response. The file must be refreshed regularly by a cron job or similar and the ssl_ocsp_response command repeated to make Pen re-read the file..</dd> 
<dt><i>ssl_option OPTION</i></dt> 
<dd>Manipulate SSL options. The available options are no_sslv2, no_sslv3, no_tlsv1, no_tlsv1.1, no_tlsv1.2, cipher_server_preference. Use the command multiple times to specify multiple options.</dd> 
<dt><i>ssl_sni_path PATH</i></dt> 
<dd>This command enables the Server Name Indication TLS extension by specifying a directory where domain.key, domain.crt and domain.ca files can be found.</dd> 
<dt><i>status</i></dt> 
<dd>Print status information in html format.</dd> 
<dt><i>stubborn</i></dt> 
<dd>If the initial server selection is unavailable, close the client connection without trying another</dd> 
<dt><i>no stubborn</i></dt> 
 
<dt><i>tarpit_acl [N]</i></dt> 
<dd>Used in DSR mode. If N is an existing access list, Pen will reply to ARP requests for IP addresses that match the access list, and reply with SYN+ACK to TCP SYN requests to these addresses. The result is that someone trying to scan a network will be slowed down by a large number of false positives.</dd> 
<dt><i>tcp_fastclose up|down|both|off</i></dt> 
<dd>Close both sockets to upstream and downstream if one of them closes theirs. Default = off.</dd> 
<dt><i>tcp_nodelay</i></dt> 
<dd>Set TCP_NODELAY on sockets, effectively turning off the Nagle algorithm.</dd> 
<dt><i>no tcp_nodelay</i></dt> 
<dd>Do not set TCP_NODELAY on sockets. This is the default.</dd> 
<dt><i>timeout</i></dt> 
<dd>Return current connect timeout in seconds.</dd> 
<dt><i>timeout N</i></dt> 
<dd>Set connect timeout to N seconds.</dd> 
<dt><i>tracking N</i></dt> 
<dd>Set tracking time, i.e. how long clients will be remembered. The default 0 will never expire clients based on time.</dd> 
<dt><i>transparent</i></dt> 
<dd>On compatible platforms, use the client's address as source address in the connection to the backend server.</dd> 
<dt><i>no transparent</i></dt> 
<dd>Use Pen's address as source address in the connection to the backend server.</dd> 
<dt><i>web_stats</i></dt> 
<dd>Return file name of html status reports, if any.</dd> 
<dt><i>web_stats FILE</i></dt> 
<dd>Set the name of html status reports.</dd> 
<dt><i>no web_stats</i></dt> 
<dd>Do not generate html status reports.</dd> 
<dt><i>weight</i></dt> 
<dd>Use weight for server selection.</dd> 
<dt><i>no weight</i></dt> 
<dd>Do not use weight for server selection.</dd> 
<dt><i>write [FILE]</i></dt> 
<dd>Write the current configuration into a file which can be used to start pen. If FILE is omitted, the configuration is written into pen's original configuration file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>pen(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2015 Ulric Eriksson, &lt;ulric@siag.nu&gt;.</p>
