---
title: "turnserver(1)"
name: "turnserver"
section: "1"
letter: "t"
url: "/docs/linux/man/1-turnserver/"
description: "turnserver"
---

<h2>GENERAL INFORMATION</h2>
<p>The TURN Server project contains the source code of a TURN server and TURN client messaging library. Also, some extra programs provided, for testing-only purposes.</p>
<p>See the docs/Build.md file for the building instructions.</p>
<p>After the build, you will have the following binary images:</p>
<dl> 
<dt><b>1.</b></dt> 
<dd>turnserver: TURN Server relay. The compiled binary image of the TURN Server program is located in bin/ sub-directory.</dd> 
<dt><b>2.</b></dt> 
<dd>turnadmin: TURN administration tool. See README.turnadmin and turnadmin man page.</dd> 
<dt><b>3.</b></dt> 
<dd>turnutils_uclient. See README.turnutils and turnutils man page.</dd> 
<dt><b>4.</b></dt> 
<dd>turnutils_peer. See README.turnutils and turnutils man page.</dd> 
<dt><b>5.</b></dt> 
<dd>turnutils_stunclient. See README.turnutils and turnutils man page.</dd> 
<dt><b>6.</b></dt> 
<dd>turnutils_rfc5769check. See README.turnutils and turnutils man page.</dd>
</dl>
<p>In the &quot;examples/scripts&quot; sub-directory, you will find the examples of command lines to be used to run the programs. The scripts are meant to be run from examples/ sub-directory, for example:</p>
<p>$ cd examples $ ./scripts/secure_relay.sh</p> <h2>SYSTEMD</h2>
<p>If the systemd development library is available, then it will notify systemd about the server status.</p> <h2>RUNNING THE TURN SERVER</h2>
<p>To run the coturn server as a daemon use: <br/>
</p>
<p>$ turnserver -o</p>

<p>Note that if you make any changes to the config file the server has to be restarted.</p><p>Options note: turnserver has long and short option names, for most options. Some options have only long form, some options have only short form. Their syntax somewhat different, if an argument is required:</p>
<p>The short form must be used as this (for example):</p> <p>$ turnserver -L 12.34.56.78</p>

<p>The long form equivalent must use the &quot;=&quot; character:</p>
<p>$ turnserver --listening-ip=12.34.56.78</p>

<p>If this is a flag option (no argument required) then their usage are the same, for example:</p>
<p>$ turnserver -a</p>

<p>is equivalent to:</p>
<p>$ turnserver --lt-cred-mech</p>
 <h2>=====================================</h2> <h3>NAME</h3>
<p><b></b> <b></b><b>turnserver - a TURN relay server implementation.</b> <b></b><b></b></p> <h3>SYNOPSIS</h3>
<pre>$ turnserver [-n | -c &lt;config-file&gt; ] [flags] [ --userdb=&lt;userdb-file&gt; | --psql-userdb=&lt;db-conn-string&gt; | --mysql-userdb=&lt;db-conn-string&gt;  | --mongo-userdb=&lt;db-conn-string&gt;  | --redis-userdb=&lt;db-conn-string&gt; ] [-z | --no-auth | -a | --lt-cred-mech ] [options]
$ turnserver -h
</pre><h3>DESCRIPTION</h3>
<p>Config file settings:</p>
<dl> 
<dt><b><b>-n</b></b></dt> 
<dd>Do not use configuration file, use only command line parameters.</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>Configuration file name (default - turnserver.conf). The format of config file can be seen in</dd>
</dl><p><br/>
the supplied examples/etc/turnserver.conf example file. Long names of the options are used as the configuration items names in the file. If not an absolute path is supplied, then the file is searched in the following directories:</p><ul> <li>current directory</li> <li>current directory etc/ sub-directory</li> <li>upper directory level etc/</li> <li>/etc/</li> <li>/usr/local/etc/</li> <li>installation directory /etc  </li>
</ul>
<p>User database settings:</p><dl> 
<dt><b><b>-b</b>, --db, --userdb</b></dt> 
<dd>SQLite user database file name (default - /var/db/turndb or /usr/local/var/db/turndb or /var/lib/turn/turndb).</dd>
</dl> 
<p><b>-e</b>, --psql-userdb, --sql-userdb User database connection string for PostgreSQL. This database can be used for long-term credentials mechanism,</p><p>and it can store the secret value for secret-based timed authentication in TURN REST API. The connection string format is like that:</p><p>&quot;host=&lt;host&gt; dbname=&lt;dbname&gt; user=&lt;db-user&gt; password=&lt;db-user-password&gt; connect_timeout=&lt;seconds&gt;&quot; (for 8.x or newer Postgres).</p>
<p>Or:</p>
<p>&quot;postgresql://username:password@hostname:port/databasename&quot; (for 9.x or newer Postgres).</p>
<p>See the docs/PostgreSQL.md file for more explanations and examples.</p>
<p>Also, see http://www.PostgreSQL.org for full PostgreSQL documentation.</p>
 <dl> 
<dt><b><b>-M</b>, --mysql-userdb</b></dt> 
<dd>User database connection string for MySQL or MariaDB. This database can be used for long-term credentials mechanism,</dd>
</dl><p>and it can store the secret value for secret-based timed authentication in TURN REST API. The connection string format is like that:</p><p>&quot;host=&lt;host&gt; dbname=&lt;dbname&gt; user=&lt;db-user&gt; password=&lt;db-user-password&gt; connect_timeout=&lt;seconds&gt; read_timeout=&lt;seconds&gt;&quot;</p>
<p>See the docs/MySQL.md file for more explanations and examples.</p>
<p>Also, see http://www.mysql.org or http://mariadb.org for full MySQL documentation.</p>
<p>Optional connection string parameters for the secure communications (SSL): ca, capath, cert, key, cipher (see http://dev.mysql.com/doc/refman/5.1/en/ssl-options.html for the command options description).</p>
 <dl> 
<dt><b><b>--secret-key-file</b></b></dt> 
<dd>This is the file path which contain secret key of aes encryption while using MySQL password encryption. If you want to use in the MySQL connection string the password in encrypted format,</dd>
</dl><p>then set in this option the file path of the secret key. The key which is used to encrypt MySQL password. Warning: If this option is set, then MySQL password must be set in &quot;mysql-userdb&quot; option in encrypted format! If you want to use cleartext password then do not set this option!</p><dl> 
<dt><b><b>-J</b>, --mongo-userdb</b></dt> 
<dd>User database connection string for MongoDB. This database can be used for long-term credentials mechanism,</dd>
</dl><p>and it can store the secret value for secret-based timed authentication in TURN REST API. The connection string format is like that:</p><p>&quot;mongodb://username:password@host:port/database?options&quot;</p>
<p>See the docs/Mongo.md file for more explanations and examples.</p>
<p>Also, see http://docs.mongodb.org/manual/ for full MongoDB documentation.</p>
 <dl> 
<dt><b><b>-N</b>, --redis-userdb</b></dt> 
<dd>User database connection string for Redis. This database can be used for long-term credentials mechanism,</dd>
</dl><p>and it can store the secret value for secret-based timed authentication in TURN REST API. The connection string format is like that:</p><p>&quot;ip=&lt;ip-addr&gt; dbname=&lt;db-number&gt; password=&lt;db-password&gt; connect_timeout=&lt;seconds&gt;&quot;</p>
<p>If the TURN server was built with hiredis_ssl support, a TLS transport can be requested by adding &quot;tls=true&quot; plus, typically, a CA file: &quot;... tls=true ca=&lt;ca-cert-file&gt;&quot;. Server-certificate verification is on by default; see the docs/Redis.md file for the full list of TLS keys (ca, capath, cert, clientkey, sni, verify) and examples.</p>
<p>See the docs/Redis.md file for more explanations and examples.</p>
<p>Also, see http://redis.io for full Redis documentation.</p>

<p>Flags:</p><dl> 
<dt><b><b>-v</b>, --verbose</b></dt> 
<dd>Moderate verbose mode.</dd> 
<dt><b><b>-V</b>, --Verbose</b></dt> 
<dd>Extra verbose mode, very annoying and not recommended.</dd> 
<dt><b><b>-o</b>, --daemon</b></dt> 
<dd>Run server as daemon.</dd>
</dl>
<p><b>--no-software-attribute</b> DEPRECATED. See &quot;--software-attribute&quot;.</p>
<dl> 
<dt><b><b>--software-attribute</b></b></dt> 
<dd>Send SOFTWARE_ATTRIBUTE on messages that can have it. Disabled by default. Equals to deprecated option &quot;--no-software-attribute false&quot;.</dd>
</dl>  <dl> 
<dt><b><b>-f</b>, --fingerprint</b></dt> 
<dd>Use fingerprints in the TURN messages. If an incoming request contains a fingerprint, then TURN server will always add</dd>
</dl><p>fingerprints to the messages in this session, regardless of the per-server setting.</p>
<p><b>--include-reason-string</b> Include descriptive reason strings in STUN/TURN error responses. By default, only the standard reason phrase for the error code is</p><p>sent. Enabling this option adds detailed error descriptions which may aid debugging but can also leak internal server information.</p> <dl> 
<dt><b><b>-a</b>, --lt-cred-mech</b></dt> 
<dd>Use long-term credentials mechanism (this one you need for WebRTC usage).</dd> 
<dt><b><b>-z</b>, --no-auth</b></dt> 
<dd>Do not use any credentials mechanism, allow anonymous access. Opposite to -a and -A options. This is default option when no</dd>
</dl><p>authentication-related options are set. By default, no credential mechanism is used - any user is allowed.</p> <dl> 
<dt><b><b>--use-auth-secret</b></b></dt> 
<dd>TURN REST API flag. Flag that sets a special WebRTC authorization option</dd>
</dl><p>that is based upon authentication secret. The feature purpose is to support &quot;TURN Server REST API&quot; as described in the TURN REST API section below. This option uses timestamp as part of combined username: usercombo -&gt; &quot;timestamp:username&quot;, turn user -&gt; usercombo, turn password -&gt; base64(hmac(input_buffer = usercombo, key = shared-secret)). This allows TURN credentials to be accounted for a specific user id. If you don't have a suitable id, the timestamp alone can be used. This option is just turns on secret-based authentication. The actual value of the secret is defined either by option static-auth-secret, or can be found in the turn_secret table in the database.</p> <dl> 
<dt><b><b>--oauth</b></b></dt> 
<dd>Support oAuth authentication, as in the third-party STUN/TURN RFC 7635.</dd> 
<dt><b><b>--dh566</b></b></dt> 
<dd>Use 566 bits predefined DH TLS key. Default size of the key is 2066.</dd> 
<dt><b><b>--dh1066</b></b></dt> 
<dd>Use 1066 bits predefined DH TLS key. Default size of the key is 2066.</dd> 
<dt><b><b>--tlsv1</b></b></dt> 
<dd>Set TLSv1 as a minimum supported protocol version.</dd> 
<dt><b><b>--tlsv1_1</b></b></dt> 
<dd>Set TLSv1.1 as a minimum supported protocol version.</dd> 
<dt><b><b>--no-tlsv1_2</b></b></dt> 
<dd>Set TLSv1.3/DTLSv1.2 as a minimum supported protocol version.</dd> 
<dt><b><b>--no-udp</b></b></dt> 
<dd>Do not start UDP client listeners.</dd> 
<dt><b><b>--no-tcp</b></b></dt> 
<dd>Do not start TCP client listeners.</dd> 
<dt><b><b>--no-tls</b></b></dt> 
<dd>Do not start TLS client listeners.</dd> 
<dt><b><b>--no-dtls</b></b></dt> 
<dd>Do not start DTLS client listeners.</dd> 
<dt><b><b>--no-udp-relay</b></b></dt> 
<dd>Do not allow UDP relay endpoints defined in RFC 5766, use only TCP relay endpoints as defined in RFC 6062.</dd>
</dl>  <dl> 
<dt><b><b>--no-tcp-relay</b></b></dt> 
<dd>Do not allow TCP relay endpoints defined in RFC 6062, use only UDP relay endpoints as defined in RFC 5766.</dd>
</dl>  <dl> 
<dt><b><b>--no-stdout-log</b></b></dt> 
<dd>Flag to prevent stdout log messages. By default, all log messages are going to both stdout and to</dd>
</dl><p>the configured log file. With this option everything will be going to the log file only (unless the log file itself is stdout).</p> <dl> 
<dt><b><b>--syslog</b></b></dt> 
<dd>With this flag, all log will be redirected to the system log (syslog).</dd> 
<dt><b><b>--syslog-facility</b></b></dt> 
<dd>&lt;value&gt; Set syslog facility for syslog messages. Default is ''.</dd> 
<dt><b><b>--simple-log</b></b></dt> 
<dd>This flag means that no log file rollover will be used, and the log file name will be constructed as-is, without PID and date appendage.</dd>
</dl><p>This option can be used, for example, together with the logrotate tool.</p> <dl> 
<dt><b><b>--log-min-level</b></b></dt> 
<dd>&lt;level&gt; Only emit log messages at or above this level. Valid levels, from most to least verbose: <b>debug</b> (everything; the default), <b>info</b>, <b>warning</b>, <b>error</b> (errors only). An unrecognized level is ignored with a warning.</dd> 
<dt><b><b>--new-log-timestamp</b></b></dt> 
<dd>Enable full ISO-8601 timestamp in all logs.</dd> 
<dt><b><b>--new-log-timestamp-format</b></b></dt> 
<dd>&lt;format&gt; Set timestamp format (in strftime(1) format)</dd> 
<dt><b><b>--log-binding</b></b></dt> 
<dd>Log STUN binding request. It is now disabled by default to avoid DoS attacks.</dd> 
<dt><b><b>--secure-stun</b></b></dt> 
<dd>Require authentication of the STUN Binding request. By default, the clients are allowed anonymous access to the STUN Binding functionality.</dd>
</dl>  <dl> 
<dt><b><b>-S</b>, --stun-only</b></dt> 
<dd>Run as STUN server only, all TURN requests will be ignored. Option to suppress TURN functionality, only STUN requests will be processed.</dd>
</dl>  <dl> 
<dt><b><b>--no-stun</b></b></dt> 
<dd>Run as TURN server only, all STUN requests will be ignored. Option to suppress STUN functionality, only TURN requests will be processed.</dd>
</dl>  <dl> 
<dt><b><b>--allow-loopback-peers</b></b></dt> 
<dd>Allow peers on the loopback addresses (127.x.x.x and ::1). Allow it only for testing in a development environment!</dd>
</dl><p>In production it adds a possible security vulnerability, and so due to security reasons, it is not allowed using it together with empty cli-password.</p> <dl> 
<dt><b><b>--no-multicast-peers</b></b></dt> 
<dd>Disallow peers on well-known broadcast addresses (224.0.0.0 and above, and FFXX:*).</dd>
</dl>  <dl> 
<dt><b><b>--mobility</b></b></dt> 
<dd>Mobility with ICE (MICE) specs support.</dd> 
<dt><b><b>--cli</b></b></dt> 
<dd>Turn ON the CLI support. By default it is always OFF. See also options --cli-ip and --cli-port.</dd>
</dl>  <dl> 
<dt><b><b>--no-cli</b></b></dt> 
<dd>Turn OFF the CLI support. Since the CLI is OFF by default, this flag is only useful to override a &quot;cli&quot; setting from</dd>
</dl><p>the configuration file.</p> <dl> 
<dt><b><b>--server-relay</b></b></dt> 
<dd>Server relay. NON-STANDARD AND DANGEROUS OPTION. Only for those applications when we want to run</dd>
</dl><p>server applications on the relay endpoints. This option eliminates the IP permissions check on the packets incoming to the relay endpoints. See http://tools.ietf.org/search/rfc5766#section-17.2.3 .</p> <dl> 
<dt><b><b>--udp-self-balance</b></b></dt> 
<dd>(recommended for older Linuxes only) Automatically balance UDP traffic over auxiliary servers</dd>
</dl><p>(if configured). The load balancing is using the ALTERNATE-SERVER mechanism. The TURN client must support 300 ALTERNATE-SERVER response for this functionality.</p> <dl> 
<dt><b><b>--check-origin-consistency</b></b></dt> 
<dd>The flag that sets the origin consistency check: across the session, all requests must have the same</dd>
</dl><p>main ORIGIN attribute value (if the ORIGIN was initially used by the session).</p> <dl> 
<dt><b><b>--drop-invalid-packets</b></b></dt> 
<dd>Drop invalid packets early. Enabled by default.</dd> 
<dt><b><b>--drop-invalid-packets-log</b></b></dt> 
<dd>Log invalid packets. The default behaviour is to not log invalid packets.</dd> 
<dt><b><b>--udp-recvmmsg</b></b></dt> 
<dd>Linux-only batched UDP receive via recvmmsg() on the shared fan-in sockets (the client listener and, with --multiplex-peer, the per-thread relay socket). Enabled by default on Linux; pass --udp-recvmmsg=false</dd>
</dl><p>(or =0) to disable.</p> <dl> 
<dt><b><b>--udp-recvmmsg-log</b></b></dt> 
<dd>Log Linux recvmmsg batch occupancy stats every 10 seconds.</dd> 
<dt><b><b>--udp-gso</b></b></dt> 
<dd>Enable Linux UDP-GSO (UDP_SEGMENT cmsg) on the relay send path. When a sendmmsg batch shares destination and segment size, one</dd>
</dl><p>network-stack traversal carries N datagrams. Requires --multiplex-peer (which is what enables the sendmmsg batching GSO piggybacks on); passing --udp-gso alone is a silent no-op.</p> <dl> 
<dt><b><b>--multiplex-peer</b></b></dt> 
<dd>Linux only. Enable peer-side multiplexing relay mode (non-standard, optional). Replaces the per-allocation</dd>
</dl><p>relay-port bind with a pair of shared UDP sockets per relay thread (one IPv4, one IPv6) covering all TURN sessions on that thread; sessions are demultiplexed by exact peer IP:port lookup. Lifts the ~16 k allocation cap imposed by the relay port range and cuts kernel-side UDP rcvbuf drops dramatically. Implies sendmmsg batching; --udp-recvmmsg (on by default) supplies the recvmmsg window the batching piggybacks on. Note: EVEN-PORT allocate requests are rejected with 400 in this mode; clients that need EVEN-PORT must use the legacy path. See docs/multiplex-peer.md for design and trade-offs.</p> <dl> 
<dt><b><b>--multiplex-peer-port</b> &lt;port&gt;</b></dt> 
<dd>Linux only. Base UDP port for multiplex-peer relay sockets (default: 3480, valid range 1-65000). Thread i binds</dd>
</dl><p>&lt;base&gt;+2i (IPv4) and &lt;base&gt;+2i+1 (IPv6); a 4-thread server consumes ports &lt;base&gt;..&lt;base&gt;+7. Total ports consumed = relay_threads * 2.</p> <dl> 
<dt><b><b>--respond-http-unsupported</b></b></dt> 
<dd>Return an HTTP response with a 400 status code to HTTP connections made to ports not supporting HTTP. The default</dd>
</dl><p>behaviour is to immediately close the connection.</p> <dl> 
<dt><b><b>--prometheus</b></b></dt> 
<dd>Enable prometheus metrics. By default it is disabled. Would listen on port 9641 under the path /metrics</dd>
</dl><p>also the path / on this port can be used as a health check. Unavailable on apt installations.</p> <dl> 
<dt><b><b>--prometheus-username-labels</b></b></dt> 
<dd>Enable labeling prometheus traffic metrics with client usernames. Labeling with client usernames is</dd>
</dl><p>disabled by default, because this may cause memory leaks when using authentication with ephemeral usernames (e.g. TURN REST API).</p> <dl> 
<dt><b><b>--prometheus-port</b></b></dt> 
<dd>Prometheus listener port (Default: 9641).</dd> 
<dt><b><b>--prometheus-address</b></b></dt> 
<dd>&lt;address&gt; Prometheus listening address (Default: any).</dd> 
<dt><b><b>--prometheus-path</b></b></dt> 
<dd>&lt;path&gt; Prometheus serve path (Default: /metrics).</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print version and exit.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Help.</dd>
</dl>
<p>Options with values:</p>
<dl> 
<dt><b><b>--stale-nonce</b>[=&lt;value&gt;]</b></dt> 
<dd>Use extra security with nonce value having limited lifetime, in seconds (default 600 secs).</dd>
</dl><p>Set it to 0 for unlimited nonce lifetime.</p> <dl> 
<dt><b><b>--max-allocate-lifetime</b></b></dt> 
<dd>Set the maximum value for the allocation lifetime. Default to 3600 secs.</dd>
</dl>  <dl> 
<dt><b><b>--channel-lifetime</b></b></dt> 
<dd>Set the lifetime for channel binding, default to 600 secs. This value MUST not be changed for production purposes.</dd>
</dl>  <dl> 
<dt><b><b>--permission-lifetime</b></b></dt> 
<dd>Set the value for the lifetime of the permission. Default to 300 secs.</dd>
</dl><p>This MUST not be changed for production purposes.</p> <dl> 
<dt><b><b>-d</b>, --listening-device</b></dt> 
<dd>Listener interface device. (NOT RECOMMENDED. Optional functionality, Linux only).</dd>
</dl><p>The turnserver process must have root privileges to bind the listening endpoint to a device. If turnserver must run as a process without root privileges, then just do not use this setting.</p> <dl> 
<dt><b><b>-L</b>, --listening-ip</b></dt> 
<dd>Listener IP address of relay server. Multiple listeners can be specified, for example:</dd>
</dl><p>-L ip1 -L ip2 -L ip3 If no IP(s) specified, then all IPv4 and IPv6 system IPs will be used for listening. The same ip(s) can be used as both listening and relay ip(s).</p> <dl> 
<dt><b><b>-p</b>, --listening-port</b></dt> 
<dd>TURN listener port for UDP and TCP listeners (Default: 3478). Note: actually, TLS &amp; DTLS sessions can connect to the &quot;plain&quot; TCP &amp; UDP</dd>
</dl><p>port(s), too - if allowed by configuration.</p> <dl> 
<dt><b><b>--tls-listening-port</b></b></dt> 
<dd>TURN listener port for TLS and DTLS listeners (Default: 5349). Note: actually, &quot;plain&quot; TCP &amp; UDP sessions can connect to the TLS &amp; DTLS</dd>
</dl><p>port(s), too - if allowed by configuration. The TURN server &quot;automatically&quot; recognizes the type of traffic. Actually, two listening endpoints (the &quot;plain&quot; one and the &quot;tls&quot; one) are equivalent in terms of functionality; but we keep both endpoints to satisfy the RFC 5766 specs. For secure TCP connections, we currently support SSL version 3 and TLS versions 1.0, 1.1, 1.2. For secure UDP connections, we support DTLS version 1.</p> <dl> 
<dt><b><b>--alt-listening-port</b></b></dt> 
<dd>Alternative listening port for UDP and TCP listeners; default (or zero) value means &quot;listening port plus one&quot;.</dd>
</dl><p>This is needed for STUN CHANGE_REQUEST - in RFC 5780 sense or in old RFC 3489 sense - for NAT behavior discovery). The TURN Server supports CHANGE_REQUEST only if it is started with more than one listening IP address of the same family (IPv4 or IPv6). The CHANGE_REQUEST is only supported by UDP protocol, other protocols are listening on that endpoint only for &quot;symmetry&quot;.</p> <dl> 
<dt><b><b>--alt-tls-listening-port</b></b></dt> 
<dd>Alternative listening port for TLS and DTLS protocols. Default (or zero) value means &quot;TLS listening port plus one&quot;.</dd>
</dl>  <dl> 
<dt><b><b>--tcp-proxy-port</b></b></dt> 
<dd>Support connections from TCP loadbalancer on this port. The loadbalancer should use the binary proxy protocol.</dd>
</dl><p>(https://www.haproxy.org/download/1.8/doc/proxy-protocol.txt)</p> <dl> 
<dt><b><b>--aux-server</b></b></dt> 
<dd>Auxiliary STUN/TURN server listening endpoint. Aux servers have almost full TURN and STUN functionality.</dd>
</dl><p>The (minor) limitations are:</p><dl> 
<dt>1)</dt> 
<dd>Auxiliary servers do not have alternative ports and they do not support STUN RFC 5780 functionality (CHANGE REQUEST).</dd> 
<dt>2)</dt> 
<dd>Auxiliary servers also are never returning ALTERNATIVE-SERVER reply. <p>Valid formats are 1.2.3.4:5555 for IPv4 and [1:2::3:4]:5555 for IPv6. There may be multiple aux-server options, each will be used for listening to client requests.</p>  </dd>
</dl> <dl> 
<dt><b><b>-i</b>, --relay-device</b></dt> 
<dd>Relay interface device for relay sockets (NOT RECOMMENDED. Optional, Linux only).</dd>
</dl>  <dl> 
<dt><b><b>-E</b>, --relay-ip</b></dt> 
<dd>Relay address (the local IP address that will be used to relay the packets to the</dd>
</dl><p>peer). Multiple relay addresses may be used: -E ip1 -E ip2 -E ip3 The same IP(s) can be used as both listening IP(s) and relay IP(s). If no relay IP(s) specified, then the turnserver will apply the default policy: it will decide itself which relay addresses to be used, and it will always be using the client socket IP address as the relay IP address of the TURN session (if the requested relay address family is the same as the family of the client socket).</p> <dl> 
<dt><b><b>-X</b>, --external-ip</b></dt> 
<dd>TURN Server public/private address mapping, if the server is behind NAT. In that situation, if a -X is used in form &quot;-X &lt;ip&gt;&quot; then that ip will be reported</dd>
</dl><p>as relay IP address of all allocations of its own address family (a relay of the other family is reported under its own address). This scenario works only in a simple case when one single relay address is be used, and no CHANGE_REQUEST functionality is required. That single relay address must be mapped by NAT to the 'external' IP. The &quot;external-ip&quot; value, if not empty, is returned in XOR-RELAYED-ADDRESS field. For that 'external' IP, NAT must forward ports directly (relayed port 12345 must be always mapped to the same 'external' port 12345). In more complex case when more than one IP address is involved, that option must be used several times, each entry must have form &quot;-X &lt;public-ip/private-ip&gt;&quot;, to map all involved addresses. CHANGE_REQUEST (RFC5780 or RFC3489) NAT discovery STUN functionality will work correctly, if the addresses are mapped properly, even when the TURN server itself is behind A NAT. By default, this value is empty, and no address mapping is used.</p> <dl> 
<dt><b><b>-m</b>, --relay-threads</b></dt> 
<dd>Number of the relay threads to handle the established connections (in addition to authentication thread and the listener thread).</dd>
</dl><p>If explicitly set to 0 then application runs relay process in a single thread, in the same thread with the listener process (the authentication thread will still be a separate thread). If not set, then a default optimal algorithm will be employed (OS-dependent). In the older Linux systems (before Linux kernel 3.9), the number of UDP threads is always one threads per network listening endpoint - unless &quot;-m 0&quot; or &quot;-m 1&quot; is set.</p> <dl> 
<dt><b><b>--cpus</b></b></dt> 
<dd>&lt;number&gt; Override system CPU count detection. Use this number instead of the auto-detected CPU count. Useful in virtualized</dd>
</dl><p>or containerized environments where the visible CPU count does not match what the cgroup actually allows.</p> <dl> 
<dt><b><b>--min-port</b></b></dt> 
<dd>Lower bound of the UDP port range for relay endpoints allocation.</dd>
</dl><p>Default value is 49152, according to RFC 5766.</p> <dl> 
<dt><b><b>--max-port</b></b></dt> 
<dd>Upper bound of the UDP port range for relay endpoints allocation.</dd>
</dl><p>Default value is 65535, according to RFC 5766.</p> <dl> 
<dt><b><b>--sock-buf-size</b></b></dt> 
<dd>Set socket buffer size to a new value (in bytes).</dd> 
<dt><b><b>-u</b>, --user</b></dt> 
<dd>Long-term security mechanism credentials user account, in the column-separated form username:key.</dd>
</dl><p>Multiple user accounts may be used in the command line. The key is either the user password, or the key is generated by turnadmin command. In the second case, the key must be prepended with 0x symbols. The key is calculated over the user name, the user realm, and the user password. This setting may not be used with TURN REST API.</p> <dl> 
<dt><b><b>-r</b>, --realm</b></dt> 
<dd>The default realm to be used for the users when no explicit origin/realm relationship was found in the database, or if the TURN</dd>
</dl><p>server is not using any database (just the commands-line settings and the userdb file). Must be used with long-term credentials mechanism or with TURN REST API.</p> <dl> 
<dt><b><b>-C</b>, --rest-api-separator</b></dt> 
<dd>This is the timestamp/username separator symbol (character) in TURN REST API. The default value is :.</dd>
</dl>  <dl> 
<dt><b><b>-q</b>, --user-quota</b></dt> 
<dd>Per-user allocations quota: how many concurrent allocations a user can create. This option can also be set</dd>
</dl><p>through the database, for a particular realm.</p> <dl> 
<dt><b><b>-Q</b>, --total-quota</b></dt> 
<dd>Total allocations quota: global limit on concurrent allocations. This option can also be set through the database, for a particular realm.</dd>
</dl>  <dl> 
<dt><b><b>-s</b>, --max-bps</b></dt> 
<dd>Max bytes-per-second bandwidth a TURN session is allowed to handle (input and output network streams are treated separately). Anything above</dd>
</dl><p>that limit will be dropped or temporary suppressed (within the available buffer limits). This option can also be set through the database, for a particular realm.</p> <dl> 
<dt><b><b>-B</b>, --bps-capacity</b></dt> 
<dd>Maximum server capacity. Total bytes-per-second bandwidth the TURN server is allowed to allocate</dd>
</dl><p>for the sessions, combined (input and output network streams are treated separately).</p> <dl> 
<dt><b><b>--static-auth-secret</b></b></dt> 
<dd>Static authentication secret value (a string) for TURN REST API only. If not set, then the turn server will try to use the dynamic value</dd>
</dl><p>in turn_secret table in user database (if present). The database-stored value can be changed on-the-fly by a separate program, so this is why that other mode is dynamic. Multiple shared secrets can be used (both in the database and in the &quot;static&quot; fashion).</p> <dl> 
<dt><b><b>--no-auth-pings</b></b></dt> 
<dd>Disable periodic health checks to 'dynamic' auth secret tables.</dd> 
<dt><b><b>--no-dynamic-ip-list</b></b></dt> 
<dd>Do not use dynamic allowed/denied peer ip list.</dd> 
<dt><b><b>--no-dynamic-realms</b></b></dt> 
<dd>Do not use dynamic realm assignment and options.</dd> 
<dt><b><b>--server-name</b></b></dt> 
<dd>Server name used for the oAuth authentication purposes.</dd>
</dl><p>The default value is the realm name.</p> <dl> 
<dt><b><b>--cert</b></b></dt> 
<dd>Certificate file, PEM format. Same file search rules applied as for the configuration</dd>
</dl><p>file. If both --no-tls and --no-dtls options are specified, then this parameter is not needed. Default value is turn_server_cert.pem.</p> <dl> 
<dt><b><b>--pkey</b></b></dt> 
<dd>Private key file, PEM format. Same file search rules applied as for the configuration</dd>
</dl><p>file. If both --no-tls and --no-dtls options are specified, then this parameter is not needed. Default value is turn_server_pkey.pem.</p> <dl> 
<dt><b><b>--raw-public-keys</b></b></dt> 
<dd>Raw public keys support. On/off switch for RFC-7250 aka raw public keys.</dd>
</dl><p>Coturn must be built against openSSL version at least 3.2.1</p> <dl> 
<dt><b><b>--pkey-pwd</b></b></dt> 
<dd>If the private key file is encrypted, then this password to be used.</dd> 
<dt><b><b>--cipher-list</b></b></dt> 
<dd>Allowed OpenSSL cipher list for TLS/DTLS connections. Default value is &quot;DEFAULT&quot; for TLS/DTLS versions up to TLSv1.2/DTLSv1.2,</dd>
</dl><p>and the library default ciphersuites for TLSv1.3.</p> <dl> 
<dt><b><b>--CA-file</b></b></dt> 
<dd>CA file in OpenSSL format. Forces TURN server to verify the client SSL certificates.</dd>
</dl><p>By default, no CA is set and no client certificate check is performed.</p> <dl> 
<dt><b><b>--ec-curve-name</b></b></dt> 
<dd>Curve name for EC ciphers, if supported by OpenSSL library (TLS and DTLS). The default value is prime256v1,</dd>
</dl><p>if pre-OpenSSL 1.0.2 is used. With OpenSSL 1.0.2+, an optimal curve will be automatically calculated, if not defined by this option.</p> <dl> 
<dt><b><b>--dh-file</b></b></dt> 
<dd>Use custom DH TLS key, stored in PEM format in the file. Flags --dh566 and --dh1066 are ignored when the DH key is taken from a file.</dd>
</dl>  <dl> 
<dt><b><b>-l</b>, --log-file</b></dt> 
<dd>Option to set the full path name of the log file. By default, the turnserver tries to open a log file in</dd>
</dl><p>/var/log/turnserver, /var/log, /var/tmp, /tmp and . (current) directories (which file open operation succeeds first that file will be used). With this option you can set the definite log file name. The special names are &quot;stdout&quot; and &quot;-&quot; - they will force everything to the stdout. Also, &quot;syslog&quot; name will redirect everything into the system log (syslog), as if the option &quot;--syslog&quot; was set. In the runtime, the logfile can be reset with the SIGHUP signal to the turnserver process.</p> <dl> 
<dt><b><b>--alternate-server</b></b></dt> 
<dd>Option to set the &quot;redirection&quot; mode. The value of this option will be the address of the alternate server for UDP &amp; TCP service in form of</dd>
</dl><p>&lt;ip&gt;[:&lt;port&gt;]. The server will send this value in the attribute ALTERNATE-SERVER, with error 300, on ALLOCATE request, to the client. Client will receive only values with the same address family as the client network endpoint address family. See RFC 5389 and RFC 5766 for ALTERNATE-SERVER functionality description. The client must use the obtained value for subsequent TURN communications. If more than one --alternate-server options are provided, then the functionality can be more accurately described as &quot;load-balancing&quot; than a mere &quot;redirection&quot;. If the port number is omitted, then the default port number 3478 for the UDP/TCP protocols will be used. Colon (:) characters in IPv6 addresses may conflict with the syntax of the option. To alleviate this conflict, literal IPv6 addresses are enclosed in square brackets in such resource identifiers, for example: [2001:db8:85a3:8d3:1319:8a2e:370:7348]:3478 . Multiple alternate servers can be set. They will be used in the round-robin manner. All servers in the pool are considered of equal weight and the load will be distributed equally. For example, if we have 4 alternate servers, then each server will receive 25% of ALLOCATE requests. An alternate TURN server address can be used more than one time with the alternate-server option, so this can emulate &quot;weighting&quot; of the servers.</p> <dl> 
<dt><b><b>--tls-alternate-server</b></b></dt> 
<dd>Option to set alternative server for TLS &amp; DTLS services in form of &lt;ip&gt;:&lt;port&gt;. If the port number is omitted, then the default port</dd>
</dl><p>number 5349 for the TLS/DTLS protocols will be used. See the previous option for the functionality description.</p> <dl> 
<dt><b><b>-O</b>, --redis-statsdb</b></dt> 
<dd>Redis status and statistics database connection string, if used (default - empty, no Redis stats DB used). This database keeps allocations status information, and it can</dd>
</dl><p>be also used for publishing and delivering traffic and allocation event notifications. This database option can be used independently of --redis-userdb option, and actually Redis can be used for status/statistics and SQLite or MySQL or MongoDB or PostgreSQL can be used for the user database. The connection string has the same parameters as redis-userdb connection string.</p> <dl> 
<dt><b><b>--max-allocate-timeout</b></b></dt> 
<dd>Max time, in seconds, allowed for full allocation establishment. Default is 60 seconds.</dd> 
<dt><b><b>--drain-min-allocations</b></b></dt> 
<dd>In drain mode (entered on SIGUSR1), shut down once the number of active allocations drops to this value or below. Default is 0 (wait until all allocations are gone).</dd>
</dl> 
<p><b>--denied-peer-ip</b>=&lt;IPaddr[-IPaddr]&gt;</p><p><b>--allowed-peer-ip</b>=&lt;IPaddr[-IPaddr]&gt; Options to ban or allow specific ip addresses or ranges of ip addresses. If an ip address is specified as both allowed and denied, then</p><p>the ip address is considered to be allowed. This is useful when you wish to ban a range of ip addresses, except for a few specific ips within that range. This can be used when you do not want users of the turn server to be able to access machines reachable by the turn server, but would otherwise be unreachable from the internet (e.g. when the turn server is sitting behind a NAT). The 'white&quot; and &quot;black&quot; peer IP ranges can also be dynamically changed in the database. The allowed/denied addresses (white/black lists) rules are very simple:</p><dl> 
<dt>1)</dt> 
<dd>If there is no rule for an address, then it is allowed;</dd> 
<dt>2)</dt> 
<dd>If there is an &quot;allowed&quot; rule that fits the address then it is allowed - no matter what;</dd> 
<dt>3)</dt> 
<dd>If there is no &quot;allowed&quot; rule that fits the address, and if there is a &quot;denied&quot; rule that fits the address, then it is denied.  </dd>
</dl> <dl> 
<dt><b><b>--pidfile</b></b></dt> 
<dd>File name to store the pid of the process. Default is /var/run/turnserver.pid (if superuser account is used) or</dd>
</dl><p>/var/tmp/turnserver.pid .</p> <dl> 
<dt><b><b>--acme-redirect</b></b></dt> 
<dd>&lt;URL&gt; Redirect ACME/RFC8555 (like Let's Encrypt challenge) requests, i.e. HTTP GET requests matching '^/.well-known/acme-challenge/(.*)'</dd>
</dl><p>to &lt;URL&gt;$1 with $1 == (.*). No validation of &lt;URL&gt; will be done, so make sure you do not forget the trailing slash. If &lt;URL&gt; is an empty string (the default value), no special handling of such requests will be done.</p> <dl> 
<dt><b><b>--proc-user</b></b></dt> 
<dd>User name to run the process. After the initialization, the turnserver process will make an attempt to change the current user ID to that user.</dd>
</dl>  <dl> 
<dt><b><b>--proc-group</b></b></dt> 
<dd>Group name to run the process. After the initialization, the turnserver process will make an attempt to change the current group ID to that group.</dd>
</dl>  <dl> 
<dt><b><b>-K</b>, --keep-address-family</b></dt> 
<dd>Deprecated and will be removed in favor of --allocation-default-address-family!! TURN server allocates address family according TURN</dd>
</dl><p>Client &lt;=&gt; Server communication address family. !! It breaks RFC6156 section-4.2 (violates default IPv4) !!</p> <dl> 
<dt><b><b>-A</b> --allocation-default-address-family=&lt;ipv4|ipv6|keep&gt;</b></dt> 
<dd>Default is IPv4 TURN server allocates address family according TURN client requested address family.</dd>
</dl><p>If address family not requested explicitly by the client, then it falls back to this default. The standard RFC explicitly define that this default must be IPv4, so use other option values with care!</p> <dl> 
<dt><b><b>--cli-ip</b></b></dt> 
<dd>Local system IP address to be used for CLI management interface. The turnserver process can be accessed for management with telnet,</dd>
</dl><p>at this IP address and on the CLI port (see the next parameter). Default value is 127.0.0.1. You can use telnet or putty (in telnet mode) to access the CLI management interface.</p> <dl> 
<dt><b><b>--cli-port</b></b></dt> 
<dd>CLI management interface listening port. Default is 5766.</dd> 
<dt><b><b>--cli-password</b></b></dt> 
<dd>CLI access password. Default is empty (no password). For the security reasons, it is recommended to use the encrypted</dd>
</dl><p>form of the password (see the -P command in the turnadmin utility). The dollar signs in the encrypted form must be escaped.</p> <dl> 
<dt><b><b>--cli-max-output-sessions</b></b></dt> 
<dd>Maximum number of output sessions in ps CLI command. This value can be changed on-the-fly in CLI. The default value is 256.</dd>
</dl>  <dl> 
<dt><b><b>--web-admin</b></b></dt> 
<dd>Enable Turn Web-admin support. By default it is disabled.</dd> 
<dt><b><b>--web-admin-ip</b>=&lt;IP&gt;</b></dt> 
<dd>Local system IP address to be used for Web-admin server endpoint. Default value is 127.0.0.1.</dd> 
<dt><b><b>--web-admin-port</b>=&lt;port&gt;</b></dt> 
<dd>Web-admin server port. Default is 8080.</dd> 
<dt><b><b>--web-admin-listen-on-workers</b></b></dt> 
<dd>Enable for web-admin server to listens on STUN/TURN workers STUN/TURN ports. By default it is disabled for security reasons!</dd>
</dl><p>(This behavior used to be the default behavior, and was enabled by default.)</p> <dl> 
<dt><b><b>--rfc5780</b></b></dt> 
<dd>Enable RFC5780 (NAT behavior discovery). Originally, if there are more than one listener address from the same</dd>
</dl><p>address family, then by default the NAT behavior discovery feature enabled. This option enables this original behavior, because the NAT behavior discovery adds attributes to response, and this increase the possibility of an amplification attack. Strongly encouraged to use this option to decrease gain factor in STUN binding responses.</p> <dl> 
<dt><b><b>--no-rfc5780</b></b></dt> 
<dd>DEPRECATED and now the default behaviour. See --rfc5780.</dd>
</dl>  <dl> 
<dt><b><b>--stun-backward-compatibility</b></b></dt> 
<dd>Add the deprecated MAPPED-ADDRESS attribute to STUN Binding responses, in addition to the XOR-MAPPED-ADDRESS attribute that is always sent. Only needed for clients that cannot parse XOR-MAPPED-ADDRESS. Strongly encouraged to keep this option off to decrease gain factor in STUN binding responses.</dd>
</dl>  <dl> 
<dt><b><b>--rfc3489-compatibility</b></b></dt> 
<dd>DEPRECATED. Enable handling of obsolete RFC 3489 (&quot;classic&quot; STUN) Binding requests, which carry no magic cookie. RFC 5389 deprecated these mechanisms and RFC 8489 dropped them entirely. This option is scheduled for removal in the next major release, with no replacement.</dd>
<dd>Before this option existed, the RFC 3489 request path was controlled by <b>--stun-backward-compatibility</b>. Operators who set that option in order to serve classic-STUN clients should now set <b>--rfc3489-compatibility</b> instead, or both options to retain the exact previous behavior.</dd></dl>  <dl> 
<dt><b><b>--unauthorized-ratelimit</b></b></dt> 
<dd>Enable per-source rate limiting of UDP 401 Unauthorized responses. This mitigates reflection and amplification attacks that spoof a victim's source address to receive authentication challenges. Disabled by default.</dd> 
<dt><b><b>--unauthorized-ratelimit-rps</b>=&lt;count&gt;</b></dt> 
<dd>Maximum number of UDP 401 Unauthorized responses sent per source IP per second. Default is 10.</dd> 
<dt><b><b>--stateless-nonce</b></b></dt> 
<dd>Issue 401/438 challenge nonces as authenticated timestamp cookies (issue time plus an HMAC over the client address, keyed by a per-process secret) instead of storing a random nonce in per-client session state. Unauthenticated UDP requests are then answered without allocating a session, bounding server memory under spoofed-source floods of structurally valid STUN messages. Wire-compatible with standard TURN clients. Enabled by default; disable with --stateless-nonce=false, which restores the stored random nonce and the legacy 16-character challenge in place of the 24-character one.</dd> 
<dt><b><b>--stateless-nonce-secret</b>=&lt;secret&gt;</b></dt> 
<dd>Derive the stateless-nonce signing key from this secret instead of a random per-process key (implies --stateless-nonce). Servers sharing the secret validate each other's nonces, so challenges survive restarts and work across a load-balanced fleet. Use a long, high-entropy string and keep fleet clocks NTP-synced.</dd>
</dl>  <h2>LOAD BALANCE AND PERFORMANCE TUNING</h2>
<p>This topic is covered in the wiki page:</p>
<p>https://github.com/coturn/coturn/wiki/turn_performance_and_load_balance</p>  <h2>WEBRTC USAGE</h2>
<p>This is a set of notes for the WebRTC users:</p>
<dl> 
<dt>1)</dt> 
<dd>WebRTC uses long-term authentication mechanism, so you have to use -a option (or --lt-cred-mech). WebRTC relaying will not work with anonymous access. With -a option, do not forget to set the default realm (-r option). You will also have to set up the user accounts, for that you have a number of options:</dd>
</dl><p>a) command-line options (-u).</p>
<p>b) a database table (SQLite or PostgreSQL or MySQL or MongoDB). You will have to set keys with turnadmin utility (see docs and wiki for turnadmin). You cannot use open passwords in the database.</p>
<p>c) Redis key/value pair(s), if Redis is used. You key use either keys or open passwords with Redis; see turndb/testredisdbsetup.sh file.</p>
<p>d) You also can use the TURN REST API. You will need shared secret(s) set either through the command line option, or through the config file, or through the database table or Redis key/value pairs.</p>
 <dl> 
<dt>2)</dt> 
<dd>Usually WebRTC uses fingerprinting (-f).</dd> 
<dt>3)</dt> 
<dd>-v option may be nice to see the connected clients.</dd> 
<dt>4)</dt> 
<dd>-X is needed if you are running your TURN server behind a NAT.</dd> 
<dt>5)</dt> 
<dd>--min-port and --max-port may be needed if you want to limit the relay endpoints ports number range.</dd>
</dl>  <h2>TURN REST API</h2>
<p>In WebRTC, the browser obtains the TURN connection information from the web server. This information is a secure information - because it contains the necessary TURN credentials. As these credentials are transmitted over the public networks, we have a potential security breach.</p>
<p>If we have to transmit a valuable information over the public network, then this information has to have a limited lifetime. Then the guy who obtains this information without permission will be able to perform only limited damage.</p>
<p>This is how the idea of TURN REST API - time-limited TURN credentials - appeared. This security mechanism is based upon the long-term credentials mechanism. The main idea of the REST API is that the web server provides the credentials to the client, but those credentials can be used only limited time by an application that has to create a TURN server connection.</p>
<p>The &quot;classic&quot; long-term credentials mechanism (LTCM) is described here:</p>
<p>http://tools.ietf.org/html/rfc5389#section-10.2</p>
<p>http://tools.ietf.org/html/rfc5389#section-15.4</p>
<p>For authentication, each user must know two things: the username and the password. Optionally, the user must supply the ORIGIN value, so that the server can figure out the realm to be used for the user. The nonce and the realm values are supplied by the TURN server. But LTCM is not saying anything about the nature and about the persistence of the username and of the password; and this is used by the REST API.</p>
<p>In the TURN REST API, there is no persistent passwords for users. A user has just the username. The password is always temporary, and it is generated by the web server on-demand, when the user accesses the WebRTC page. And, actually, a temporary one-time session only, username is provided to the user, too.</p>
<p>The temporary user is generated as:</p>
<p>temporary-username=&quot;timestamp&quot; + &quot;:&quot; + &quot;username&quot;</p>
<p>where username is the persistent user name, and the timestamp format is just seconds since 1970 - the same value as time(NULL) function returns.</p>
<p>The temporary password is obtained as HMAC-SHA1 function over the temporary username, with shared secret as the HMAC key, and then the result is encoded:</p>
<p>temporary-password = base64_encode(hmac-sha1(shared-secret, temporary-username))</p>
<p>Both the TURN server and the web server know the same shared secret. How the shared secret is distributed among the involved entities is left to the WebRTC deployment details - this is beyond the scope of the TURN REST API.</p>
<p>So, a timestamp is used for the temporary password calculation, and this timestamp can be retrieved from the temporary username. This information is valuable, but only temporary, while the timestamp is not expired. Without knowledge of the shared secret, a new temporary password cannot be generated.</p>
<p>This is all formally described in Justin's Uberti TURN REST API document that can be obtained following the link &quot;TURN REST API&quot; in the TURN Server project's page https://github.com/coturn/coturn/.</p>
<p>Once the temporary username and password are obtained by the client (browser) application, then the rest is just 'classic&quot; long-term credentials mechanism. For developers, we are going to describe it step-by-step below: <br/>
</p>
<ul> <li>a new TURN client sends a request command to the TURN server. Optionally, it adds the ORIGIN field to it.</li> <li>TURN server sees that this is a new client and the message is not authenticated.</li> <li>the TURN server generates a random nonce string, and return the error 401 to the client, with nonce and realm included. If the ORIGIN field was present in the client request, it may affect the realm value that the server chooses for the client.</li> <li>the client sees the 401 error and it extracts two values from the error response: the nonce and the realm.</li> <li>the client uses username, realm and password to produce a key: <p>key = MD5(username &quot;:&quot; realm &quot;:&quot; SASLprep(password)) (SASLprep is described here: http://tools.ietf.org/html/rfc4013)</p>  </li> <li>the client forms a new request, adds username, realm and nonce to the request. Then, the client calculates and adds the integrity field to the request. This is the trickiest part of the process, and it is described in the end of section 15.4: http://tools.ietf.org/html/rfc5389#section-15.4</li> <li>the client, optionally, adds the fingerprint field. This may be also a tricky procedure, described in section 15.5 of the same document. WebRTC usually uses fingerprinted TURN messages.</li> <li>the TURN server receives the request, reads the username.</li> <li>then the TURN server checks that the nonce and the realm in the request are the valid ones.</li> <li>then the TURN server calculates the key.</li> <li>then the TURN server calculates the integrity field.</li> <li>then the TURN server compares the calculated integrity field with the received one - they must be the same. If the integrity fields differ, then the request is rejected.  </li>
</ul>
<p>In subsequent communications, the client may go with exactly the same sequence, but for optimization usually the client, having already information about realm and nonce, pre-calculates the integrity string for each request, so that the 401 error response becomes unnecessary. The TURN server may use &quot;--stale-nonce&quot; option for extra security: in some time, the nonce expires and the client will obtain 438 error response with the new nonce, and the client will have to start using the new nonce.</p><p>In subsequent communications, the server and the client will always assume the same password - the original password becomes the session parameter and is never expiring. So the password is not changing while the session is valid and unexpired. So, if the session is properly maintained, it may go forever, even if the user password has been already changed (in the database). The session simply is using the old password. Once the session got disconnected, the client will have to use the new password to re-connect (if the password has been changed).</p>
<p>An example when a new shared secret is generated every hour by the TURN server box and then supplied to the web server, remotely, is provided in the script examples/scripts/restapi/shared_secret_maintainer.pl .</p>
<p>A very important thing is that the nonce must be totally random and it must be different for different clients and different sessions.</p>  <h2>DATABASES</h2>
<p>For the user database, the turnserver has the following options:</p>
<dl> 
<dt>1)</dt> 
<dd>Users can be set in the command line, with multiple -u or --user options. Obviously, only a few users can be set that way, and their credentials are fixed for the turnserver process lifetime.</dd> 
<dt>2)</dt> 
<dd>Users can be stored in SQLite DB. The default SQLite database file is /var/db/turndb or /usr/local/var/db/turndb or /var/lib/turn/turndb.</dd> 
<dt>3)</dt> 
<dd>Users can be stored in PostgreSQL database, if the turnserver was compiled with PostgreSQL support. Each time turnserver checks user credentials, it reads the database (asynchronously, of course, so that the current flow of packets is not delayed in any way), so any change in the database content is immediately visible by the turnserver. This is the way if you need the best scalability. The schema for the database can be found in schema.sql file. For long-term credentials, you have to set the &quot;keys&quot; for the users; the &quot;keys&quot; are generated by the turnadmin utility. For the key generation, you need username, password and the realm. All users in the database must use the same realm value; if down the road you will decide to change the realm name, then you will have to re-generate all user keys (that can be done in a batch script). See the file turndb/testsqldbsetup.sql as an example.</dd> 
<dt>4)</dt> 
<dd>The same is true for MySQL database. The same schema file is applicable. The same considerations are applicable.</dd> 
<dt>5)</dt> 
<dd>The same is true for the Redis database, but the Redis database has a different schema - it can be found (in the form of explanation) in schema.userdb.redis. Also, in Redis you can store both &quot;keys&quot; and open passwords (for long term credentials) - the &quot;open password&quot; option is less secure but more convenient for low-security environments. See the file turndb/testredisdbsetup.sh as an example.</dd> 
<dt>6)</dt> 
<dd>If a database is used, then users can be divided into multiple independent realms. Each realm can be administered separately, and each realm can have its own set of users and its own performance options (max-bps, user-quota, total-quota).</dd> 
<dt>7)</dt> 
<dd>If you use MongoDB, the database will be setup for you automatically.</dd> 
<dt>8)</dt> 
<dd>Of course, the turnserver can be used in non-secure mode, when users are allowed to establish sessions anonymously. But in most cases (like WebRTC) that will not work.</dd>
</dl>
<p>For the status and statistics database, there are two choices:</p>
<dl> 
<dt>1)</dt> 
<dd>The simplest choice is not to use it. Do not set --redis-statsdb option, and this functionality will be simply ignored.</dd> 
<dt>2)</dt> 
<dd>If you choose to use it, then set the --redis-statsdb option. This may be the same database as in --redis-userdb option, or it may be a different database. You may want to use different database for security or convenience reasons. Also, you can use different database management systems for the user database and for the ststus and statistics database. For example, you can use MySQL as the user database, and you can use redis for the statistics. Or you can use Redis for both.</dd>
</dl>
<p>So, we have 6 choices for the user management, and 2 choices for the statistics management. These two are totally independent. So, you have overall 6*2=12 ways to handle persistent information, choose any for your convenience.</p>
<p>You do not have to handle the database information &quot;manually&quot; - the turnadmin program can handle everything for you. For PostgreSQL and MySQL you will just have to create an empty database with schema.sql SQL script. With Redis, you do not have to do even that - just run turnadmin and it will set the users for you (see the turnadmin manuals). If you are using SQLite, then the <i>turnserver</i> or turnadmin will initialize the empty database, for you, when started. The TURN server installation process creates an empty initialized SQLite database in the default location (/var/db/turndb or /usr/local/var/db/turndb or /var/lib/turn/turndb, depending on the system).</p>  <h2>ALPN</h2>
<p>The server supports ALPNs &quot;stun.turn&quot; and &quot;stun.nat-discovery&quot;, when compiled with OpenSSL 1.0.2 or newer. If the server receives a TLS/DTLS ClientHello message that contains one or both of those ALPNs, then the server chooses the first stun.* label and sends it back (in the ServerHello) in the ALPN extension field. If no stun.* label is found, then the server does not include the ALPN information into the ServerHello.</p>  <h2>LIBRARIES</h2>
<p>In the lib/ sub-directory the build process will create TURN client messaging library. In the include/ sub-directory, the necessary include files will be placed. The C++ wrapper for the messaging functionality is located in TurnMsgLib.h header. An example of C++ code can be found in stunclient.c file.</p>  <h2>DOCS</h2>
<p>After installation, run the command:</p>
<p>$ man turnserver</p>
<p>or in the project root directory:</p>
<p>$ man -M man turnserver</p>
<p>to see the man page.</p>
<p>In the docs/html subdirectory of the original archive tree, you will find the client library reference. After the installation, it will be placed in PREFIX/share/doc/turnserver/html.</p>  <h2>LOGS</h2>
<p>When the TURN Server starts, it makes efforts to create a log file turn_&lt;pid&gt;.log in the following directories: <br/>
</p>
<ul> <li>/var/log</li> <li>/log/</li> <li>/var/tmp</li> <li>/tmp</li> <li>current directory  </li>
</ul>
<p>If all efforts failed (due to the system permission settings) then all log messages are sent only to the standard output of the process.</p><p>This behavior can be controlled by --log-file, --syslog and --no-stdout-log options.</p>  <h2>HTTPS MANAGEMENT INTERFACE</h2>
<p>The turnserver process provides an HTTPS Web access as statistics and basic management interface. The turnserver listens to incoming HTTPS admin connections on the same ports as the main TURN/STUN listener. The Web admin pages are basic and self-explanatory.</p>
<p>To make the HTTPS interface active, the database table admin_user must be populated with the admin user account(s). An admin user can be a superuser (if not assigned to a particular realm) or a restricted user (if assigned to a realm). The restricted admin users can perform only limited actions, within their corresponding realms.</p>  <h2>TELNET CLI</h2>
<p>The turnserver process provides a telnet CLI access as statistics and basic management interface. By default, the turnserver starts a telnet CLI listener on IP 127.0.0.1 and port 5766. That can be changed by the command-cline options of the turnserver process (see --cli-ip and --cli-port options). The full list of telnet CLI commands is provided in &quot;help&quot; command output in the telnet CLI.</p>  <h2>CLUSTERS</h2>
<p>TURN Server can be a part of the cluster installation. But, to support the &quot;even port&quot; functionality (RTP/RTCP streams pairs) the client requests from a particular IP must be delivered to the same TURN Server instance, so it requires some networking setup massaging for the cluster. The reason is that the RTP and RTCP relaying endpoints must be allocated on the same relay IP. It would be possible to design a scheme with the application-level requests forwarding (and we may do that later) but it would affect the performance.</p>  <h2>FILES</h2>
<p>/etc/turnserver.conf</p>
<p>/var/db/turndb</p>
<p>/usr/local/var/db/turndb</p>
<p>/var/lib/turn/turndb</p>
<p>/usr/local/etc/turnserver.conf</p>  <h2>DIRECTORIES</h2>
<p>/usr/local/share/turnserver</p>
<p>/usr/local/share/doc/turnserver</p>
<p>/usr/local/share/examples/turnserver</p>  <h2>STANDARDS</h2>
<p>obsolete STUN RFC 3489</p>
<p>new STUN RFC 5389</p> <h2>TURN RFC 5766</h2>
<p>TURN-TCP extension RFC 6062</p>
<p>TURN IPv6 extension RFC 6156</p>
<p>STUN/TURN test vectors RFC 5769</p>
<p>STUN NAT behavior discovery RFC 5780</p>  <h2>SEE ALSO</h2>
<p>turnadmin, turnutils</p>
 <h2>======================================</h2> <h3>WEB RESOURCES</h3>
<p>project page:</p>
<p>https://github.com/coturn/coturn/</p>
<p>Wiki page:</p>
<p>https://github.com/coturn/coturn/wiki</p>
<p>forum:</p>
<p>https://groups.google.com/forum/?fromgroups=#!forum/turn-server-project-rfc5766-turn-server</p> <h2>======================================</h2> <h3>AUTHORS</h3>
<p>See the AUTHORS.md file in the coturn source distribution.</p>
