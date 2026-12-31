---

title: "dnstcpbench(1)"
name: "dnstcpbench"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnstcpbench/"
description: "dnstcpbench – tool to perform TCP benchmarking of nameservers"
---

<p>dnstcpbench – tool to perform TCP benchmarking of nameservers</p> <h2>SYNOPSIS</h2>
<pre><code>dnstcpbench [OPTION]... REMOTE-ADDRESS [REMOTE-PORT]</code></pre><h2>DESCRIPTION</h2>
<p><b>dnstcpbench</b> reads DNS queries (by default from standard input) and sends them out in parallel to a remote nameserver. By default TCP/IP is used, but optionally, UDP is tried first, which allows for the benchmarking of TCP/IP fallback.</p>
<p>The program reports both mean and median numbers for queries per second and UDP and TCP latency. Each query only counts once, even if it is tried over UDP first. This effectively means that passing '-u' can lower query rates if many queries get shunted to TCP.</p>
<p>The input format is one query per line: qname single-space qtype. An example:</p> 
<pre>www.powerdns.com ANY
</pre>
<p>When benchmarking extended runs, it may be necessary to enable TIME_WAIT recycling, as TCP/IP port tuples may otherwise run out. On Linux this is performed by running:</p> 
<pre>echo 1 &gt; /proc/sys/net/ipv4/tcp_tw_recycle
</pre>
<p>The equivalent for IPv6 is not known.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>REMOTE-ADDRESS</b></dt> 
<dd>IPv4 or IPv6 to test against.</dd> 
<dt><b>REMOTE-PORT</b></dt> 
<dd>Port to test against, defaults to 53.</dd>
</dl><dl> 
<dt><b>-f</b><i> &lt;FILENAME&gt;,<b></b></i><b><b> --file</b></b><i><b> &lt;FILENAME&gt;</b></i></dt> 
<dd><i>FILENAME</i> from which to read queries. Defaults to standard input if unspecified.</dd> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Provide a helpful message.</dd> 
<dt><b>--timeout-msec</b><i> &lt;MSEC&gt;</i></dt> 
<dd><i>MSEC</i> milliseconds to wait for an answer.</dd> 
<dt><b>-u<i>,</i><b> --udp-first</b></b></dt> 
<dd>Attempt resolution via UDP first, only do TCP if truncated answer is received.</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Be wordy on what the program is doing.</dd> 
<dt><b>--workers</b><i> &lt;NUM&gt;</i></dt> 
<dd>Use <i>NUM</i> parallel worker threads.</dd>
</dl><h2>BUGS</h2>
<p>Currently the timeout code does not actually perform non-blocking connects or writes. So a slow connect or slow writes will still cause low performance and delays.</p>
<p>Median queries per second statistics are reported as 0 for sub-second runs.</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
