---

title: "dnsperf(1)"
name: "dnsperf"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsperf/"
description: "dnsperf – test the performance of a DNS server"
---

<p>dnsperf – test the performance of a DNS server</p> <h2>SYNOPSIS</h2>
<pre><code>dnsperf [-a local_addr] [-b bufsize] [-B] [-c clients] [-d datafile] [-D] [-e] [-E code:secret] [-f family] [-h] [-j] [-l limit] [-m mode] [-n runs_through_file] [-p port] [-q num_queries] [-Q max_qps] [-s server_addr] [-S stats_interval] [-t timeout] [-T threads] [-u] [-v] [-W] [-x local_port] [-y [alg:]name:secret] [-O option=value]</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsperf</b> is a DNS server performance testing tool. It is primarily intended for measuring the performance of authoritative DNS servers, but it can also be used for measuring caching server performance in a closed laboratory environment. For testing caching servers resolving against the live Internet, the <b>resperf</b> program is preferred.</p>
<p>It is recommended that <b>dnsperf</b> and the name server under test be run on separate machines, so that the CPU usage of <b>dnsperf</b> itself does not slow down the name server. The two machines should be connected with a fast network, preferably a dedicated Gigabit Ethernet segment. Testing through a router or firewall is not advisable.</p> <h3>Configuring the name server</h3>
<p>If using <b>dnsperf</b> to test an authoritative server, the name server under test should be set up to serve one or more zones similar in size and number to what the server is expected to serve in production.</p>
<p>Also, be sure to turn off recursion in the server's configuration (in BIND 8/9, specify &quot;recursion no;&quot; in the options block). In BIND 8, you should also specify &quot;fetch-glue no;&quot;; otherwise the server may attempt to retrieve glue information from the Internet during the test, slowing it down by an unpredictable factor.</p> <h3>Constructing a query input file</h3>
<p>A <b>dnsperf</b> input file should contain a large and realistic set of queries, on the order of ten thousand to a million. The input file contains one line per query, consisting of a domain name and an RR type name separated by a space. The class of the query is implicitly IN.</p>
<p>When measuring the performance serving non-terminal zones such as the root zone or TLDs, note that such servers spend most of their time providing referral responses, not authoritative answers. Therefore, a realistic input file might consist mostly of queries for type A for names *below*, not at, the delegations present in the zone. For example, when testing the performance of a server configured to be authoritative for the top-level domain &quot;fi.&quot;, which contains delegations for domains like &quot;helsinki.fi&quot; and &quot;turku.fi&quot;, the input file could contain lines like</p> 
<pre>www.turku.fi A
www.helsinki.fi A</pre> <p>where the &quot;www&quot; prefix ensures that the server will respond with a referral. Ideally, a realistic proportion of queries for nonexistent domains should be mixed in with those for existing ones, and the lines of the input file should be in a random order.</p>
<p>To use space and dot, and any other character, in the domain name you can quote them using <i>\DDD</i> where each D is a digit is the octet corresponding to the decimal number described by DDD (as per RFC1035 5.1. Format). Dots can be quoted without converting, for example:</p> 
<pre>space\032space.com A
tab\009tab.com A
dot\.dot.com A</pre> <h3>Constructing a dynamic update input file</h3>
<p>To test dynamic update performance, <b>dnsperf</b> is run with the <b>-u</b> option, and the input file is constructed of blocks of lines describing dynamic update messages. The first line in a block contains the zone name:</p> 
<pre>example.com</pre> <p>Subsequent lines contain prerequisites, if there are any. Prerequisites can specify that a name may or may not exist, an rrset may or may not exist, or an rrset exists and its rdata matches all specified rdata for that name and type. The keywords &quot;require&quot; and &quot;prohibit&quot; are followed by the appropriate information. All relative names are considered to be relative to the zone name. The following lines show the 5 types of prerequisites.</p> 
<pre>require a
require a A
require a A 1.2.3.4
prohibit x
prohibit x A</pre> <p>Subsequent lines contain records to be added, records to be deleted, rrsets to be deleted, or names to be deleted. The keywords &quot;add&quot; or &quot;delete&quot; are followed by the appropriate information. All relative names are considered to be relative to the zone name. The following lines show the 4 types of updates.</p> 
<pre>add x 3600 A 10.1.2.3
delete y A 10.1.2.3
delete z A
delete w</pre> <p>Each update message is terminated by a line containing the command:</p> 
<pre>send</pre> <h3>Running the tests</h3>
<p>When running <b>dnsperf</b>, a data file (the <b>-d</b> option) and server (the <b>-s</b> option) will normally be specified. The output of dnsperf is mostly self-explanatory. Pay attention to the number of dropped packets reported - when running the test over a local Ethernet connection, it should be zero. If one or more packets has been dropped, there may be a problem with the network connection. In that case, the results should be considered suspect and the test repeated.</p> <h3>Using DNS-over-HTTPS</h3>
<p>When using DNS-over-HTTPS you must set the <b>-O doh-uri=...</b> to something that works with the server you're sending to. Also note that the value for maximum outstanding queries will be used to control the maximum concurrent streams within the HTTP/2 connection.</p> <h2>OPTIONS</h2>
<p><b>-a </b><i>local_addr</i> <br/>
</p>
<p>Specifies the local address from which to send requests. The default is the wildcard address.</p>
<p><b>-b </b><i>bufsize</i> <br/>
</p>
<p>Sets the size of the socket's send and receive buffers, in kilobytes. If not specified, the operating system's default is used.</p>
<p><b>-B</b> <br/>
</p>
<p>Instructs <b>dnsperf</b> to read datafile in TCP-stream binary format as specified by RFC 1035 section &quot;4.2.2. TCP usage&quot;. Each packet is preceded by 2-byte preambule which specifies length of the following DNS packet in network byte order, immediatelly followed by raw bytes of the packet. First two bytes of any packet should contain message ID and are overwritten by <b>dnsperf</b> on the fly. All other bytes are left intact. Packets shorter than two bytes are sent intact. Packets in datafile can contain arbitrary bytes and are not checked for validity. Malformed packets probably will not be responded to by servers and will cause timeouts. This option is mutually exclusive with <b>-D</b>, <b>-e</b>, <b>-E</b>, <b>-u</b> and <b>-y</b>.</p><p>These binary datafiles can be generated using arbitrary TCP listeners such as <b>netcat</b> (nc) and <b>sockat</b>. TCP must be used so that the length is prepended. Following example shows how to generate a datafile with two query and then using it, you need two terminals.</p>

<pre>(terminal 1) $ nc -l 127.0.0.1 5300 &gt; dns.blob
(terminal 2) $ echo &quot;example.com A&quot; | dnsperf -s 127.0.0.1 -p 5300 -m tcp
(terminal 1) $ nc -l 127.0.0.1 5300 &gt;&gt; dns.blob
(terminal 2) $ echo &quot;example.com AAAA&quot; | dnsperf -s 127.0.0.1 -p 5300 -m tcp
(terminal 1) $ dnsperf -B -d dns.blob -s $IP
</pre> <p><b>-c </b><i>clients</i> <br/>
</p>
<p>Act as multiple clients. Requests are sent from multiple sockets. The default is to act as 1 client.</p>
<p><b>-d </b><i>datafile</i> <br/>
</p>
<p>Specifies the input data file. If not specified, <b>dnsperf</b> will read from standard input.</p>
<p><b>-D</b> <br/>
</p>
<p>Sets the DO (DNSSEC OK) bit [RFC3225] in all packets sent. This also enables EDNS0, which is required for DNSSEC. This option is mutually exclusive with <b>-B</b>.</p>
<p><b>-e</b> <br/>
</p>
<p>Enables EDNS0 [RFC2671], by adding an OPT record to all packets sent. This option is mutually exclusive with <b>-B</b>.</p>
<p><b>-E </b><i>code:value</i> <br/>
</p>
<p>Add an EDNS [RFC2671] option to all packets sent, using the specified numeric option code and value expressed as a a hex-encoded string. This also enables EDNS0. This option is mutually exclusive with <b>-B</b>.</p>
<p><b>-f </b><i>family</i> <br/>
</p>
<p>Specifies the address family used for sending DNS packets. The possible values are &quot;inet&quot;, &quot;inet6&quot;, or &quot;any&quot;. If &quot;any&quot; (the default value) is specified, <b>dnsperf</b> will use whichever address family is appropriate for the server it is sending packets to.</p>
<p><b>-h</b> <br/>
</p>
<p>Print a usage statement and exit.</p>
<p><b>-j</b> <br/>
</p>
<p>NOTE: Only available if built-in!</p><p>Output streaming JSON objects for progress and statistics, see section JSON OUTPUT for full details.</p>

<pre>$ src/dnsperf -d ../src/test/datafile -s 172.17.0.1 -j -S1 -Q1 -n 2
{&quot;start&quot;:{&quot;version&quot;:&quot;2.14.0&quot;,&quot;command_line&quot;:[&quot;dnsperf&quot;,&quot;-d&quot;,&quot;../src/test/datafile&quot;,&quot;-s&quot;,&quot;172.17.0.1&quot;,&quot;-j&quot;,&quot;-S1&quot;,&quot;-Q1&quot;,&quot;-n&quot;,&quot;2&quot;],&quot;queries&quot;:true,&quot;server_addr&quot;:&quot;172.17.0.1&quot;,&quot;server_port&quot;:53,&quot;started&quot;:&quot;Thu Dec 18 08:41:05 2025&quot;,&quot;maxruns&quot;:2}}
{&quot;rate&quot;:{&quot;timestamp_usec&quot;:1766047266411099,&quot;qps&quot;:0.99872063886161822}}
{&quot;rate&quot;:{&quot;timestamp_usec&quot;:1766047267412462,&quot;qps&quot;:1.997277710480615}}
{&quot;rate&quot;:{&quot;timestamp_usec&quot;:1766047268413677,&quot;qps&quot;:0.99878647443356328}}
{&quot;stop&quot;:{&quot;reason&quot;:&quot;end of file&quot;}}
{&quot;statistics&quot;:{&quot;sent&quot;:4,&quot;completed&quot;:4,&quot;lost&quot;:0,&quot;request_avg_pktsize&quot;:28,&quot;response_avg_pktsize&quot;:50,&quot;run_time&quot;:4.0,&quot;qps&quot;:0.99992450569981972,&quot;latency&quot;:{&quot;avg&quot;:0.02145,&quot;min&quot;:0.00026400000000000002,&quot;max&quot;:0.042937000000000003,&quot;stddev&quot;:0.024424912669581168}}}
</pre>
<p>Can be used together with extended options <b>verbose-interval-stats</b> and <b>latency-histogram</b>.</p>
<p>This option is currently not compatible together with <b>-v</b> or <b>-W</b>.</p> <p><b>-l </b><i>limit</i> <br/>
</p>
<p>Specifies a time limit for the run, in seconds. This may cause the input to be read multiple times, or only some of the input to be read. The default behavior is to read the input once, and have no specific time limit.</p>
<p><b>-m </b><i>mode</i> <br/>
</p>
<p>Specifies the transport mode to use, &quot;udp&quot;, &quot;tcp&quot;, &quot;dot&quot; or &quot;doh&quot;. Default is &quot;udp&quot;.</p>
<p><b>-n </b><i>runs_through_file</i> <br/>
</p>
<p>Run through the input file at most this many times. If no time limit is set, the file will be read exactly this number of times; if a time limit is set, the file may be read fewer times.</p>
<p><b>-p </b><i>port</i> <br/>
</p>
<p>Sets the port on which the DNS packets are sent. If not specified, the standard DNS port (udp/tcp 53, DoT 853, DoH 443) is used.</p>
<p><b>-q </b><i>num_queries</i> <br/>
</p>
<p>Sets the maximum number of outstanding requests. When this value is reached, <b>dnsperf</b> will not send any more requests until either responses are received or requests time out. The default value is 100.</p>
<p><b>-Q </b><i>max_qps</i> <br/>
</p>
<p>Limits the number of requests per second. There is no default limit.</p>
<p><b>-s </b><i>server_addr</i> <br/>
</p>
<p>Specifies the name or address of the server to which requests will be sent. The default is the loopback address, 127.0.0.1.</p>
<p><b>-S </b><i>stats_interval</i> <br/>
</p>
<p>If this parameter is specified, a count of the number of answers received per second during the interval will be printed out every <i>stats_interval</i> seconds.</p>
<p><b>-t </b><i>timeout</i> <br/>
</p>
<p>Specifies the request timeout value, in seconds. <b>dnsperf</b> will no longer wait for a response to a particular request after this many seconds have elapsed. The default is 5 seconds.</p>
<p><b>-T </b><i>threads</i> <br/>
</p>
<p>Run multiple client threads. By default, <b>dnsperf</b> uses one thread for sending requests and one thread for receiving responses. If this option is specified, <b>dnsperf</b> will instead use N pairs of send/receive threads.</p>
<p><b>-u</b> <br/>
</p>
<p>Instructs <b>dnsperf</b> to send DNS dynamic update messages, rather than queries. The format of the input file is different in this case; see the &quot;Constructing a dynamic update input file&quot; section for more details. This option is mutually exclusive with <b>-B</b>.</p>
<p><b>-v</b> <br/>
</p>
<p>Enables verbose mode. The DNS RCODE of each response will be reported to standard output when the response is received, as will the latency. If a query times out, it will be reported with the special string &quot;T&quot; instead of a normal DNS RCODE. If a query is interrupted, it will be reported with the special string &quot;I&quot;. Additional information regarding network readiness and congestion will also be reported.</p>
<p><b>-W</b> <br/>
</p>
<p>Log warnings and errors to standard output instead of standard error making it easier for script, test and automation to capture all output.</p>
<p><b>-x </b><i>local_port</i> <br/>
</p>
<p>Specifies the local port from which to send requests. The default is the wildcard port (0).</p><p>If acting as multiple clients and the wildcard port is used, each client will use a different random port. If a port is specified, the clients will use a range of ports starting with the specified one.</p> <p><b>-y </b><i>[alg:]name:secret</i> <br/>
</p>
<p>Add a TSIG record [RFC2845] to all packets sent, using the specified TSIG key algorithm, name and secret, where the algorithm defaults to hmac-md5 and the secret is expressed as a base-64 encoded string. Available algorithms are: hmac-md5, hmac-sha1, hmac-sha224, hmac-sha256, hmac-sha384 and hmac-sha512. This option is mutually exclusive with <b>-B</b>.</p>
<p><b>-O </b><i>option=value</i> <br/>
</p>
<p>Set an extended long option for various things to control different aspects of testing or protocol modules, see EXTENDED OPTIONS for list of available options.</p> <h2>EXTENDED OPTIONS</h2>
<p><b>doh-uri=</b><i>URI</i> <br/>
</p>
<p>The URI to use for DNS-over-HTTPS, default value is &quot;https://localhost/dns-query&quot;.</p>
<p><b>doh-method=</b><i>HTTP_METHOD</i> <br/>
</p>
<p>The HTTP method to use when querying with DNS-over-HTTPS, default is GET. Available methods are: GET, POST.</p>
<p><b>tls-sni=</b><i>SERVER_NAME</i> <br/>
</p>
<p>The Server Name Indication (SNI) to use for TLS connections (such as DNS-over-TLS or DNS-over-HTTPS), defaults to leaving out the SNI extension in the client hello.</p>
<p><b>suppress=</b><i>MESSAGE[,MESSAGE,...]</i> <br/>
</p>
<p>Suppress various messages and warnings that may be shown excessively in some situations, such as socket readiness when connecting to a slow service. Can suppress multiple types by listing them as a comma separated list. Following type are available.</p><p><b>timeouts</b>: Suppress messages about queries being timed out <br/> <b>congestion</b>: Suppress messages about network congestion <br/> <b>sendfailed</b>: Suppress messages about failure to send packets or if only parts of the packet were sent <br/> <b>sockready</b>: Suppress messages about socket readiness <br/> <b>unexpected</b>: Suppress messages about answers with an unexpected message ID</p><p><b>num-queries-per-conn=</b><i>NUMBER</i>
</p><p>This will limit the number of queries sent over a connection before triggering a re-connection. Once re-connected it will reset the counter and continue sending queries until the limit is reached again, triggering another re-connection and so on. Using this option will also enable counting number of responses received for each connection and once the limit is reached for sending queries it will wait until the same amount of responses has been received before re-connecting. Waiting for responses may timeout and the timeout used for this is the same as specified by <b>-t</b>. Note that this option is only useful for connection oriented protocols.</p>
<p><b>verbose-interval-stats</b> <br/>
</p>
<p>Change the statistics format of <b>-S</b> to that shown at end of run.</p><p><i>Please note</i>: Min/max values for latency and connections are not available in interval statistics. Number of answers received within <i>stats_interval</i> can legitimately exceed number of queries sent, depending on answer latency, configured <i>timeout</i>, and <i>stats_interval</i>.</p>
<p>Only available in <b>dnsperf</b>.</p> <p><b>latency-histogram</b> <br/>
</p>
<p>Print detailed latency histograms for DNS answers and connections. Latency is quantized into bins with roughly 3 % resolution, and latency range for individual bins increases logarithmically. This is done to to limit amount of memory required for histograms and also allows to visualize latency using logarithmic percentile histograms with minimal postprocessing.</p><p>Only available in <b>dnsperf</b> and if compile time support was detected.</p> <p><b>qps-threshold-wait=&lt;microseconds&gt;</b> <br/>
</p>
<p>When using <b>-Q</b> to rate limit queries sent, this option control the minimum time (in microseconds) there should be between queries to use <i>nanosleep()</i> to wait until sending the next query. Setting to zero (0) will disable any call to <i>nanosleep()</i> between sending queries.</p><p>If the time between queries is lower then this, then no wait is performed in order to have more precision on when to send the next query. This is because during high QPS rate limiting it can take more time just calling the functions to wait for when to send the next query then the actually time between queries.</p>
<p>If not set, the average call-time to <i>nanosleep()</i> will be measured during startup.</p>
<p>Only available in <b>dnsperf</b>.</p> <p><b>tls-session-resumption</b> <br/>
</p>
<p>Enable TLS session resumption for DNS-over-TLS and DNS-over-HTTPS connections.</p><p>This option is only useful for connection-oriented TLS transports and is primarily intended for testing reconnect and session resumption behavior.</p>
<p>Only available in <b>dnsperf</b>.</p> <p><b>tls-sslkeylogfile</b> <br/>
</p>
<p>Enable logging of TLS session secrets to the file specified by the <b>SSLKEYLOGFILE</b> environment variable.</p><p>When enabled, TLS secrets are appended to the file pointed to by <b>SSLKEYLOGFILE</b> in NSS key log format. This can be used with tools such as Wireshark to decrypt captured TLS traffic for debugging purposes.</p>
<p>If <b>SSLKEYLOGFILE</b> is not set, no key log file will be written.</p>
<p>Only available in <b>dnsperf</b>.</p> <h2>JSON OUTPUT</h2>
<p>Following data is available in the JSON output, dot is a delimiter for objects.</p>
<p><b>start.version=</b><i>string</i> <br/>
</p>
<p>The version of <b>dnsperf</b> that generated the JSON.</p>
<p><b>start.command_line=</b><i>[string,...]</i> <br/>
</p>
<p>The executed command and it's options as an array of strings.</p>
<p><b>start.updates=</b><i>boolean</i> <br/>
</p>
<p>Set to true if what's was sent was dynamic updates.</p>
<p><b>start.queries=</b><i>boolean</i> <br/>
</p>
<p>Set to true if what's was sent was DNS queries.</p>
<p><b>start.server_addr=</b><i>string</i> <br/>
</p>
<p>The server address sent to.</p>
<p><b>start.server_port=</b><i>int</i> <br/>
</p>
<p>The server port sent to.</p>
<p><b>start.started=</b><i>string</i> <br/>
</p>
<p>Date and time when execution started.</p>
<p><b>start.timelimit=</b><i>double</i> <br/>
</p>
<p>Set to a number of seconds if execution was limited to that.</p>
<p><b>start.maxruns=</b><i>int</i> <br/>
</p>
<p>Set to a number of runs if execution was limited to that.</p>
<p><b>rate.timestamp_usec=</b><i>uint</i> <br/>
</p>
<p>Current UNIX timestamp in microseconds.</p>
<p><b>rate.qps=</b><i>double</i> <br/>
</p>
<p>Current queries per second sent.</p>
<p><b>stop.reason=</b><i>string</i> <br/>
</p>
<p>The reason the execution was stopped.</p>
<p><b>statistics.interval=</b><i>boolean</i> <br/>
</p>
<p>Set to true if this statistics object was outputted as requested by the extended option <b>verbose-interval-stats</b>.</p>
<p><b>statistics.sent=</b><i>uint</i> <br/>
</p>
<p>The number of queries sent.</p>
<p><b>statistics.completed=</b><i>uint</i> <br/>
</p>
<p>The number of responses received for queries sent.</p>
<p><b>statistics.lost=</b><i>uint</i> <br/>
</p>
<p>The number of queries that didn't receive a response, either timed out or by other means.</p>
<p><b>statistics.interrupted=</b><i>uint</i> <br/>
</p>
<p>The number of queries that was in some way interruped.</p>
<p><b>statistics.unexpected=</b><i>uint</i> <br/>
</p>
<p>The number of responses received that did not have a corresponding query.</p>
<p><b>statistics.request_avg_pktsize=</b><i>uint</i> <br/>
</p>
<p>Average packet size for queries.</p>
<p><b>statistics.response_avg_pktsize=</b><i>uint</i> <br/>
</p>
<p>Average packet size for responses.</p>
<p><b>statistics.runtime=</b><i>double</i> <br/>
</p>
<p>The run time in seconds.</p>
<p><b>statistics.qps=</b><i>double</i> <br/>
</p>
<p>The queries per second.</p>
<p><b>statistics.latency=</b><i>latency</i> <br/>
</p>
<p>A query/response latency object, see below.</p>
<p><b>statistics.connection.attempts=</b><i>uint</i> <br/>
</p>
<p>The number of connection attempts made.</p><p>Only available when using connection oriented protocols.</p> <p><b>statistics.connection.completed=</b><i>uint</i> <br/>
</p>
<p>The number of connections established.</p><p>Only available when using connection oriented protocols.</p> <p><b>statistics.connection.latency=</b><i>latency</i> <br/>
</p>
<p>A connection latency object, see below.</p><p>Only available when using connection oriented protocols.</p> <p><b>dns_over_https.status_codes=</b><i>{ http_status_code: count, ... }</i> <br/>
</p>
<p>Specific statistics when DNS-over-HTTPS protocol is used.</p><p>An object with a counter for each of the HTTP Status codes received.</p> <p><b>dns_over_https.tls_sessions_resumed=</b><i>uint</i> <br/>
</p>
<p>The number of TLS sessions resumed on a reconnect for DNS-over-HTTPS when using <b>tls-session-resumption</b>.</p>
<p><b>dns_over_tls.tls_sessions_resumed=</b><i>uint</i> <br/>
</p>
<p>The number of TLS sessions resumed on a reconnect for DNS-over-TLS when using <b>tls-session-resumption</b>.</p>
<p><b>latency.avg=</b><i>double</i> <br/>
</p>
<p>Average latency.</p>
<p><b>latency.min=</b><i>double</i> <br/>
</p>
<p>Minimum latency.</p>
<p><b>latency.max=</b><i>double</i> <br/>
</p>
<p>Maximum latency</p>
<p><b>latency.stddev=</b><i>double</i> <br/>
</p>
<p>Standard deviation of the latency.</p>
<p><b>latency.histogram=</b><i>histogram</i> <br/>
</p>
<p>A histogram of the latency, see below.</p>
<p><b>histogram=</b><i>[[min, max, count],...]</i> <br/>
</p>
<p>A histogram object, see extended option <b>latency-histogram</b> for more information.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-resperf/">resperf</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Nominum, Inc.</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsperf/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
