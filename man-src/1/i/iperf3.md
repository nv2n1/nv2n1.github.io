---

title: "iperf3(1)"
name: "iperf3"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iperf3/"
description: "iperf3 – perform network throughput tests"
---

<p> iperf3 &#8211; perform network throughput tests</p>
<h2>SYNOPSIS</h2>
<p> <code>iperf3 -s [</code> <i>options</i> <code>]</code><br/>
 <code>iperf3 -c </code> <i>server</i> <code>[</code> <i>options</i> <code>]</code> </p>
<h2>DESCRIPTION</h2>
<p> iperf3 is a tool for performing network throughput measurements. It can test either TCP or UDP throughput. To perform an iperf3 test the user must establish both a server and a client. </p>
<h2>GENERAL OPTIONS</h2>
<dl>
<dt><code>-p</code>, <code>--port</code> <i>n</i></dt>
<dd> set server port to listen on/connect to to <i>n</i> (default 5201)</dd>
<dt><code>-f</code>, <code>--format</code></dt>
<dd> [kmKM] format to report: Kbits, Mbits, KBytes, MBytes</dd>
<dt><code>-i</code>, <code>--interval</code> <i>n</i></dt>
<dd> pause <i>n</i> seconds between periodic bandwidth reports; default is 1, use 0 to disable</dd>
<dt><code>-F</code>, <code>--file</code> <i>name</i></dt>
<dd> client-side: read from the file and write to the network, instead of using random data; server-side: read from the network and write to the file, instead of throwing the data away</dd>
<dt><code>-A</code>, <code>--affinity</code> <i>n/n,m</i></dt>
<dd> Set the CPU affinity, if possible (Linux and FreeBSD only). On both the client and server you can set the local affinity by using the <i>n</i> form of this argument (where <i>n</i> is a CPU number). In addition, on the client side you can override the server&#8217;s affinity for just that one test, using the <i>n,m</i> form of argument. Note that when using this feature, a process will only be bound to a single CPU (as opposed to a set containing potentialy multiple CPUs).</dd>
<dt><code>-B</code>, <code>--bind</code> <i>host</i></dt>
<dd> bind to a specific interface</dd>
<dt><code>-V</code>, <code>--verbose</code></dt>
<dd> give more detailed output</dd>
<dt><code>-J</code>, <code>--json</code></dt>
<dd> output in JSON format</dd>
<dt><code>--logfile</code> <i>file</i></dt>
<dd> send output to a log file.</dd>
<dt><code>--forceflush</code></dt>
<dd> force flushing output at every interval. Used to avoid buffering when sending output to pipe.</dd>
<dt><code>-d</code>, <code>--debug</code></dt>
<dd> emit debugging output. Primarily (perhaps exclusively) of use to developers.</dd>
<dt><code>-v</code>, <code>--version</code></dt>
<dd> show version information and quit</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> show a help synopsis </dd>
</dl>
<h2>SERVER SPECIFIC OPTIONS</h2>
<dl>
<dt><code>-s</code>, <code>--server</code></dt>
<dd> run in server mode</dd>
<dt><code>-D</code>, <code>--daemon</code></dt>
<dd> run the server in background as a daemon</dd>
<dt><code>-I</code>, <code>--pidfile</code> <i>file</i></dt>
<dd> write a file with the process ID, most useful when running as a daemon.</dd>
<dt><code>-1</code>, <code>--one-off</code></dt>
<dd> handle one client connection, then exit. </dd>
</dl>
<h2>CLIENT SPECIFIC OPTIONS</h2>
<dl>
<dt><code>-c</code>, <code>--client</code> <i>host</i></dt>
<dd> run in client mode, connecting to the specified server</dd>
<dt><code>--sctp</code></dt>
<dd> use SCTP rather than TCP (FreeBSD and Linux)</dd>
<dt><code>-u</code>, <code>--udp</code></dt>
<dd> use UDP rather than TCP</dd>
<dt><code>-b</code>, <code>--bandwidth</code> <i>n</i>[KM]</dt>
<dd> set target bandwidth to <i>n</i> bits/sec (default 1 Mbit/sec for UDP, unlimited for TCP). If there are multiple streams (-P flag), the bandwidth limit is applied separately to each stream. You can also add a &#8216;/&#8217; and a number to the bandwidth specifier. This is called &quot;burst mode&quot;. It will send the given number of packets without pausing, even if that temporarily exceeds the specified bandwidth limit. Setting the target bandwidth to 0 will disable bandwidth limits (particularly useful for UDP tests). This bandwidth limit is implemented internally inside iperf3, and is available on all platforms. Compare with the &#8211;fq-rate flag.</dd>
<dt><code>--fq-rate</code> <i>n</i>[KM]</dt>
<dd> Set a rate to be used with fair-queueing based socket-level pacing, in bits per second. This pacing (if specified) will be in addition to any pacing due to iperf3&#8217;s internal bandwidth pacing (-b flag), and both can be specified for the same test. Only available on platforms supporting the SO_MAX_PACING_RATE socket option (currently only Linux). The default is no fair-queueing based pacing.</dd>
<dt><code>--no-fq-socket-pacing</code></dt>
<dd> This option is deprecated and will be removed. It is equivalent to specifying &#8211;fq-rate=0.</dd>
<dt><code>-t</code>, <code>--time</code> <i>n</i></dt>
<dd> time in seconds to transmit for (default 10 secs)</dd>
<dt><code>-n</code>, <code>--bytes</code> <i>n</i>[KM]</dt>
<dd> number of bytes to transmit (instead of -t)</dd>
<dt><code>-k</code>, <code>--blockcount</code> <i>n</i>[KM]</dt>
<dd> number of blocks (packets) to transmit (instead of -t or -n)</dd>
<dt><code>-l</code>, <code>--length</code> <i>n</i>[KM]</dt>
<dd> length of buffer to read or write. For TCP tests, the default value is 128KB. In the case of UDP, iperf3 tries to dynamically determine a reasonable sending size based on the path MTU; if that cannot be determined it uses 1460 bytes as a sending size. For SCTP tests, the default size is 64KB.</dd>
<dt><code>--cport</code> <i>port</i></dt>
<dd> bind data streams to a specific client port (for TCP and UDP only, default is to use an ephemeral port)</dd>
<dt><code>-P</code>, <code>--parallel</code> <i>n</i></dt>
<dd> number of parallel client streams to run</dd>
<dt><code>-R</code>, <code>--reverse</code></dt>
<dd> run in reverse mode (server sends, client receives)</dd>
<dt><code>-w</code>, <code>--window</code> <i>n</i>[KM]</dt>
<dd> window size / socket buffer size (this gets sent to the server and used on that side too)</dd>
<dt><code>-M</code>, <code>--set-mss</code> <i>n</i></dt>
<dd> set TCP/SCTP maximum segment size (MTU &#8211; 40 bytes)</dd>
<dt><code>-N</code>, <code>--no-delay</code></dt>
<dd> set TCP/SCTP no delay, disabling Nagle&#8217;s Algorithm</dd>
<dt><code>-4</code>, <code>--version4</code></dt>
<dd> only use IPv4</dd>
<dt><code>-6</code>, <code>--version6</code></dt>
<dd> only use IPv6</dd>
<dt><code>-S</code>, <code>--tos</code> <i>n</i></dt>
<dd> set the IP &#8216;type of service&#8217;</dd>
<dt><code>-L</code>, <code>--flowlabel</code> <i>n</i></dt>
<dd> set the IPv6 flow label (currently only supported on Linux)</dd>
<dt><code>-X</code>, <code>--xbind</code> <i>name</i></dt>
<dd> Bind SCTP associations to a specific subset of links using <a href="/docs/linux/man/3-sctp_bindx/">sctp_bindx</a>(3). The <code>--B</code> flag will be ignored if this flag is specified. Normally SCTP will include the protocol addresses of all active links on the local host when setting up an association. Specifying at least one <code>--X</code> name will disable this behaviour. This flag must be specified for each link to be included in the association, and is supported for both iperf servers and clients (the latter are supported by passing the first <code>--X</code> argument to <a href="/docs/linux/man/2-bind/">bind</a>(2)). Hostnames are accepted as arguments and are resolved using <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3). If the <code>--4</code> or <code>--6</code> flags are specified, names which do not resolve to addresses within the specified protocol family will be ignored.</dd>
<dt><code>--nstreams</code> <i>n</i></dt>
<dd> Set number of SCTP streams.</dd>
<dt><code>-Z</code>, <code>--zerocopy</code></dt>
<dd> Use a &quot;zero copy&quot; method of sending data, such as <a href="/docs/linux/man/2-sendfile/">sendfile</a>(2), instead of the usual <a href="/docs/linux/man/2-write/">write</a>(2).</dd>
<dt><code>-O</code>, <code>--omit</code> <i>n</i></dt>
<dd> Omit the first n seconds of the test, to skip past the TCP slow-start period.</dd>
<dt><code>-T</code>, <code>--title</code> <i>str</i></dt>
<dd> Prefix every output line with this string.</dd>
<dt><code>-C</code>, <code>--congestion</code> <i>algo</i></dt>
<dd> Set the congestion control algorithm (Linux and FreeBSD only). An older <code>--linux-congestion</code> synonym for this flag is accepted but is deprecated.</dd>
<dt><code>--get-server-output</code></dt>
<dd> Get the output from the server. The output format is determined by the server (in particular, if the server was invoked with the <code>--json</code> flag, the output will be in JSON format, otherwise it will be in human-readable format). If the client is run with <code>--json</code>, the server output is included in a JSON object; otherwise it is appended at the bottom of the human-readable output. </dd>
</dl>
<h2>AUTHORS</h2>
<p> A list of the contributors to iperf3 can be found within the documentation located at <a rel="nofollow" href="http://software.es.net/iperf/dev.html#authors.">http://software.es.net/iperf/dev.html#authors.</a> </p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/3-libiperf/">libiperf</a>(3), <a rel="nofollow" href="http://software.es.net/iperf">http://software.es.net/iperf</a> </p>
