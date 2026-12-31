---

title: "h2load(1)"
name: "h2load"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h2load/"
description: "h2load – HTTP/2 benchmarking tool"
---

<p>h2load – HTTP/2 benchmarking tool</p> <h2>SYNOPSIS</h2>
<pre><code>h2load [OPTIONS]... [URI]...</code></pre><h2>DESCRIPTION</h2>
<p>benchmarking tool for HTTP/2 server</p> <dl> 
<dt><b>&lt;URI&gt;</b></dt> 
<dd>Specify URI to access. Multiple URIs can be specified. URIs are used in this order for each client. All URIs are used, then first URI is used and then 2nd URI, and so on. The scheme, host and port in the subsequent URIs, if present, are ignored. Those in the first URI are used solely. Definition of a base URI overrides all scheme, host or port values.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-n, --requests=&lt;N&gt;</b></dt> 
<dd>Number of requests across all clients. If it is used with <b>--timing-script-file</b> option, this option specifies the number of requests each client performs rather than the number of requests across all clients. This option is ignored if timing-based benchmarking is enabled (see <b>--duration</b> option). <p>Default: <b>1</b></p> </dd>
</dl><dl> 
<dt><b>-c, --clients=&lt;N&gt;</b></dt> 
<dd>Number of concurrent clients. With <b>-r</b> option, this specifies the maximum number of connections to be made. <p>Default: <b>1</b></p> </dd>
</dl><dl> 
<dt><b>-t, --threads=&lt;N&gt;</b></dt> 
<dd>Number of native threads. <p>Default: <b>1</b></p> </dd>
</dl><dl> 
<dt><b>-i, --input-file=&lt;PATH&gt;</b></dt> 
<dd>Path of a file with multiple URIs are separated by EOLs. This option will disable URIs getting from command-line. If '-' is given as &lt;PATH&gt;, URIs will be read from stdin. URIs are used in this order for each client. All URIs are used, then first URI is used and then 2nd URI, and so on. The scheme, host and port in the subsequent URIs, if present, are ignored. Those in the first URI are used solely. Definition of a base URI overrides all scheme, host or port values.</dd>
</dl><dl> 
<dt><b>-m, --max-concurrent-streams=&lt;N&gt;</b></dt> 
<dd>Max concurrent streams to issue per session. When http/1.1 is used, this specifies the number of HTTP pipelining requests in-flight. <p>Default: <b>1</b></p> </dd>
</dl><dl> 
<dt><b>-f, --max-frame-size=&lt;SIZE&gt;</b></dt> 
<dd>Maximum frame size that the local endpoint is willing to receive. <p>Default: <b>16K</b></p> </dd>
</dl><dl> 
<dt><b>-w, --window-bits=&lt;N&gt;</b></dt> 
<dd>Sets the stream level initial window size to (2**&lt;N&gt;)-1. For QUIC, &lt;N&gt; is capped to 26 (roughly 64MiB). It defaults to 24 (16MiB) for QUIC, and 30 for other protocols.</dd>
</dl><dl> 
<dt><b>-W, --connection-window-bits=&lt;N&gt;</b></dt> 
<dd>Sets the connection level initial window size to (2**&lt;N&gt;)-1. <p>Default: <b>30</b></p> </dd>
</dl><dl> 
<dt><b>-H, --header=&lt;HEADER&gt;</b></dt> 
<dd>Add/Override a header to the requests.</dd>
</dl><dl> 
<dt><b>--ciphers=&lt;SUITE&gt;</b></dt> 
<dd>Set allowed cipher list for TLSv1.2 or earlier. The format of the string is described in OpenSSL ciphers(1). <p>Default: <b>ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305:DHE-RSA-AES128-GCM-SHA256:DHE-RSA-AES256-GCM-SHA384</b></p> </dd>
</dl><dl> 
<dt><b>--tls13-ciphers=&lt;SUITE&gt;</b></dt> 
<dd>Set allowed cipher list for TLSv1.3. The format of the string is described in OpenSSL ciphers(1). <p>Default: <b>TLS_AES_128_GCM_SHA256:TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_CCM_SHA256</b></p> </dd>
</dl><dl> 
<dt><b>-p, --no-tls-proto=&lt;PROTOID&gt;</b></dt> 
<dd>Specify ALPN identifier of the protocol to be used when accessing http URI without SSL/TLS. Available protocols: h2c and http/1.1 <p>Default: <b>h2c</b></p> </dd>
</dl><dl> 
<dt><b>-d, --data=&lt;PATH&gt;</b></dt> 
<dd>Post FILE to server. The request method is changed to POST. For http/1.1 connection, if <b>-d</b> is used, the maximum number of in-flight pipelined requests is set to 1.</dd>
</dl><dl> 
<dt><b>-r, --rate=&lt;N&gt;</b></dt> 
<dd>Specifies the fixed rate at which connections are created. The rate must be a positive integer, representing the number of connections to be made per rate period. The maximum number of connections to be made is given in <b>-c</b> option. This rate will be distributed among threads as evenly as possible. For example, with <b>-t</b>2 and <b>-r</b>4, each thread gets 2 connections per period. When the rate is 0, the program will run as it normally does, creating connections at whatever variable rate it wants. The default value for this option is 0. <b>-r</b> and <b>-D</b> are mutually exclusive.</dd>
</dl><dl> 
<dt><b>--rate-period=&lt;DURATION&gt;</b></dt> 
<dd>Specifies the time period between creating connections. The period must be a positive number, representing the length of the period in time. This option is ignored if the rate option is not used. The default value for this option is 1s.</dd>
</dl><dl> 
<dt><b>-D, --duration=&lt;DURATION&gt;</b></dt> 
<dd>Specifies the main duration for the measurements in case of timing-based benchmarking. <b>-D</b> and <b>-r</b> are mutually exclusive.</dd>
</dl><dl> 
<dt><b>--warm-up-time=&lt;DURATION&gt;</b></dt> 
<dd>Specifies the time period before starting the actual measurements, in case of timing-based benchmarking. Needs to provided along with <b>-D</b> option.</dd>
</dl><dl> 
<dt><b>-T, --connection-active-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specifies the maximum time that h2load is willing to keep a connection open, regardless of the activity on said connection. &lt;DURATION&gt; must be a positive integer, specifying the amount of time to wait. When no timeout value is set (either active or inactive), h2load will keep a connection open indefinitely, waiting for a response.</dd>
</dl><dl> 
<dt><b>-N, --connection-inactivity-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specifies the amount of time that h2load is willing to wait to see activity on a given connection. &lt;DURATION&gt; must be a positive integer, specifying the amount of time to wait. When no timeout value is set (either active or inactive), h2load will keep a connection open indefinitely, waiting for a response.</dd>
</dl><dl> 
<dt><b>--timing-script-file=&lt;PATH&gt;</b></dt> 
<dd>Path of a file containing one or more lines separated by EOLs. Each script line is composed of two tab-separated fields. The first field represents the time offset from the start of execution, expressed as a positive value of milliseconds with microsecond resolution. The second field represents the URI. This option will disable URIs getting from command-line. If '-' is given as &lt;PATH&gt;, script lines will be read from stdin. Script lines are used in order for each client. If <b>-n</b> is given, it must be less than or equal to the number of script lines, larger values are clamped to the number of script lines. If <b>-n</b> is not given, the number of requests will default to the number of script lines. The scheme, host and port defined in the first URI are used solely. Values contained in other URIs, if present, are ignored. Definition of a base URI overrides all scheme, host or port values. <b>--timing-script-file</b> and <b>--rps</b> are mutually exclusive.</dd>
</dl><dl> 
<dt><b>-B, --base-uri=(&lt;URI&gt;|unix:&lt;PATH&gt;)</b></dt> 
<dd>Specify URI from which the scheme, host and port will be used for all requests. The base URI overrides all values defined either at the command line or inside input files. If argument starts with &quot;unix:&quot;, then the rest of the argument will be treated as UNIX domain socket path. The connection is made through that path instead of TCP. In this case, scheme is inferred from the first URI appeared in the command line or inside input files as usual.</dd>
</dl><dl> 
<dt><b>--alpn-list=&lt;LIST&gt;</b></dt> 
<dd>Comma delimited list of ALPN protocol identifier sorted in the order of preference. That means most desirable protocol comes first. The parameter must be delimited by a single comma only and any white spaces are treated as a part of protocol string. <p>Default: <b>h2,http/1.1</b></p> </dd>
</dl><dl> 
<dt><b>--h1</b></dt> 
<dd>Short hand for <b>--alpn-list</b>=http/1.1 <b>--no-tls-proto</b>=http/1.1, which effectively force http/1.1 for both http and https URI.</dd>
</dl><dl> 
<dt><b>--h3</b></dt> 
<dd>Short hand for <b>--alpn-list</b>=h3, which effectively forces HTTP/3.</dd>
</dl><dl> 
<dt><b>--header-table-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify decoder header table size. <p>Default: <b>4K</b></p> </dd>
</dl><dl> 
<dt><b>--encoder-header-table-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify encoder header table size. The decoder (server) specifies the maximum dynamic table size it accepts. Then the negotiated dynamic table size is the minimum of this option value and the value which server specified. <p>Default: <b>4K</b></p> </dd>
</dl><dl> 
<dt><b>--log-file=&lt;PATH&gt;</b></dt> 
<dd>Write per-request information to a file as tab-separated columns: start time as microseconds since epoch; HTTP status code; microseconds until end of response. More columns may be added later. Rows are ordered by end-of- response time when using one worker thread, but may appear slightly out of order with multiple threads due to buffering. Status code is -1 for failed streams.</dd>
</dl><dl> 
<dt><b>--qlog-file-base=&lt;PATH&gt;</b></dt> 
<dd>Enable qlog output and specify base file name for qlogs. Qlog is emitted for each connection. For a given base name &quot;base&quot;, each output file name becomes &quot;base.M.N.sqlog&quot; where M is worker ID and N is client ID (e.g. &quot;base.0.3.sqlog&quot;). Only effective in QUIC runs.</dd>
</dl><dl> 
<dt><b>--connect-to=&lt;HOST&gt;[:&lt;PORT&gt;]</b></dt> 
<dd>Host and port to connect instead of using the authority in &lt;URI&gt;.</dd>
</dl><dl> 
<dt><b>--rps=&lt;N&gt;</b></dt> 
<dd>Specify request per second for each client. <b>--rps</b> and <b>--timing-script-file</b> are mutually exclusive.</dd>
</dl><dl> 
<dt><b>--groups=&lt;GROUPS&gt;</b></dt> 
<dd>Specify the supported groups. <p>Default: <b>X25519:P-256:P-384:P-521</b></p> </dd>
</dl><dl> 
<dt><b>--no-udp-gso</b></dt> 
<dd>Disable UDP GSO.</dd>
</dl><dl> 
<dt><b>--max-udp-payload-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify the maximum outgoing UDP datagram payload size.</dd>
</dl><dl> 
<dt><b>--ktls</b></dt> 
<dd>Enable ktls.</dd>
</dl><dl> 
<dt><b>--sni=&lt;DNSNAME&gt;</b></dt> 
<dd>Send &lt;DNSNAME&gt; in TLS SNI, overriding the host name specified in URI.</dd>
</dl><dl> 
<dt><b>--histogram</b></dt> 
<dd>Plot histogram for performance statistics.</dd>
</dl><dl> 
<dt><b>--tls-session-file=&lt;PATH&gt;</b></dt> 
<dd>Read TLS session from &lt;PATH&gt;, and set it to all TLS connections to perform the session resumption. It is also used to store the new TLS session. At most one session is written to the given file.</dd>
</dl><dl> 
<dt><b>--output-file=&lt;PATH&gt;</b></dt> 
<dd>Write the measurement results to &lt;PATH&gt; in JSON format. This basically includes all numbers reported to the normal output. In addition, for performance measurements, all raw samples are included.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Output debug information.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display this help and exit.</dd>
</dl><p>The &lt;SIZE&gt; argument is an integer and an optional unit (e.g., 10K is 10 * 1024). Units are K, M and G (powers of 1024).</p>
<p>The &lt;DURATION&gt; argument is an integer and an optional unit (e.g., 1s is 1 second and 500ms is 500 milliseconds). Units are h, m, s or ms (hours, minutes, seconds and milliseconds, respectively). If a unit is omitted, a second is used as unit.</p> <h2>OUTPUT</h2> <h3>REQUEST METRICS</h3> <dl> 
<dt><b>requests</b></dt> 

</dl> <dl> 
<dt><b>total</b></dt> 
<dd>The total number of requests h2load was instructed to make.</dd> 
<dt><b>started</b></dt> 
<dd>The number of requests initiated by the tool.</dd> 
<dt><b>done</b></dt> 
<dd>The number of requests that reached completion.</dd> 
<dt><b>succeeded</b></dt> 
<dd>Requests resulting in an HTTP 2xx or 3xx status code.</dd> 
<dt><b>failed</b></dt> 
<dd>The total number of failed requests. This includes both <b>errored</b> requests and requests that completed with a non-2xx/3xx status code.</dd> 
<dt><b>errored</b></dt> 
<dd>A subset of <b>failed</b> where the requests failed due to network-level issues (e.g., TCP resets, <b>RST_STREAM</b>) rather than HTTP status codes.</dd> 
<dt><b>timeout</b></dt> 
<dd>A subset of <b>errored</b> where the connection timed out before completion.</dd>
</dl>
<dl> 
<dt><b>status codes</b></dt> 
<dd>The specific count of received HTTP status codes categorized by class (2xx, 3xx, 4xx, 5xx).</dd>
</dl><h3>TRAFFIC METRICS</h3> <dl> 
<dt><b>traffic</b></dt> 

</dl> <dl> 
<dt><b>total</b></dt> 
<dd>Total application data bytes received &quot;on the wire&quot; (decrypted if using TLS).</dd> 
<dt><b>headers</b></dt> 
<dd>Total bytes used for response headers (pre-decompression).</dd>
</dl> <dl> 
<dt><b>space savings</b></dt> 
<dd>Header compression efficiency, calculated as: <p>(1 - headers / decompressed_headers) * 100</p> <p>where <b>headers</b> is the compressed size and <b>decompressed_headers</b> is the size after decompression.</p> </dd>
</dl>
<dl> 
<dt><b>data</b></dt> 
<dd>Total bytes received in response bodies.</dd>
</dl>
<h3>PERFORMANCE STATISTICS</h3> <dl> 
<dt><b>Metric Definitions</b></dt> 

</dl> <dl> 
<dt><b>request</b></dt> 
<dd>The duration from sending the first byte of a request to receiving the last byte of the response.</dd> 
<dt><b>connect</b></dt> 
<dd>The time taken to establish a connection, including TLS handshakes.</dd> 
<dt><b>TTFB</b></dt> 
<dd>The duration until the first byte of application data is received from the server (decrypted if using TLS).</dd> 
<dt><b>req/s</b></dt> 
<dd>The requests per second measured individually across all clients.</dd> 
<dt><b>min RTT</b></dt> 
<dd>The minimum RTT (QUIC).</dd> 
<dt><b>smoothed RTT</b></dt> 
<dd>The smoothed RTT (QUIC).</dd> 
<dt><b>packets sent</b></dt> 
<dd>The number of packets sent (QUIC).</dd> 
<dt><b>packets recv</b></dt> 
<dd>The number of packets received (QUIC).</dd> 
<dt><b>packets lost</b></dt> 
<dd>The number of packets declared lost (QUIC).</dd> 
<dt><b>GRO packets</b></dt> 
<dd>The number of packets received in a single recvmsg call (QUIC).</dd>
</dl>
<dl> 
<dt><b>Distribution Fields</b></dt> 

</dl> <dl> 
<dt><b>min / max</b></dt> 
<dd>The absolute minimum and maximum values recorded.</dd> 
<dt><b>median</b></dt> 
<dd>The 50th percentile value.</dd> 
<dt><b>p95 / p99</b></dt> 
<dd>The 95th and 99th percentiles, indicating tail performance.</dd> 
<dt><b>mean</b></dt> 
<dd>The arithmetic average of all samples.</dd> 
<dt><b>sd</b></dt> 
<dd>The standard deviation (measure of data dispersion).</dd> 
<dt><b>+/- sd</b></dt> 
<dd>The percentage of successful samples falling within one standard deviation of the mean (mean +/- sd).</dd>
</dl>
<h2>FLOW CONTROL</h2>
<p>h2load sets large flow control window by default, and effectively disables flow control to avoid under utilization of server performance. To set smaller flow control window, use <b>-w</b> and <b>-W</b> options. For example, use <b>-w16 -W16</b> to set default window size described in HTTP/2 protocol specification.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nghttp/">nghttp</a>(1)</b>, <b><a href="/docs/linux/man/1-nghttpd/">nghttpd</a>(1)</b>, <b><a href="/docs/linux/man/1-nghttpx/">nghttpx</a>(1)</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, 2016, Tatsuhiro Tsujikawa</p>
