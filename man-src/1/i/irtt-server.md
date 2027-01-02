---
title: "irtt-server(1)"
name: "irtt-server"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irtt-server/"
description: "irtt-server – Isochronous Round-Trip Time Server"
---

<p>irtt-server – Isochronous Round-Trip Time Server</p> <h2>SYNOPSIS</h2>
<pre><code>irtt server [args]</code></pre><h2>DESCRIPTION</h2>
<p><i>irtt server</i> is the server for irtt(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-b <i>addresses</i></dt> 
<dd>Bind addresses (default “:2112”), comma separated list of:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Format</td> <td>Address Type</td> </tr> <tr> <td>:port</td> <td>unspecified address with port, use with care</td> </tr> <tr> <td>host</td> <td>host with default port 2112, see Host formats below</td> </tr> <tr> <td>host:port</td> <td>host with specified port, see Host formats below</td> </tr> <tr> <td>%iface</td> <td>all addresses on interface iface with default port 2112</td> </tr> <tr> <td>%iface:port</td> <td>all addresses on interface iface with port</td> </tr>
</table>
<p><b>Note:</b> iface strings may contain * to match multiple interfaces</p> <dl> 
<dt>-d <i>duration</i></dt> 
<dd>Max test duration, or 0 for no maximum (default 0s, see Duration units below)</dd> 
<dt>-i <i>interval</i></dt> 
<dd>Min send interval, or 0 for no minimum (default 10ms, see Duration units below)</dd> 
<dt>-l <i>length</i></dt> 
<dd>Max packet length (default 0), or 0 for no maximum. Numbers less than size of required headers will cause test packets to be dropped.</dd> 
<dt>--hmac=<i>key</i></dt> 
<dd>Add HMAC with <i>key</i> (0x for hex) to all packets, provides:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Dropping of all packets without a correct HMAC</dd> 
<dt>•</dt> 
<dd>Protection for server against unauthorized discovery and use</dd>
</dl> <dl> 
<dt>--syslog=<i>uri</i></dt> 
<dd>Log events to syslog (default don’t use syslog). URI format: protocol://host:port/tag. Examples:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>URI</td> <td>Result</td> </tr> <tr> <td>local:</td> <td>Log to local syslog, default tag irtt</td> </tr> <tr> <td>local:/irttsrv</td> <td>Log to local syslog, tag irttsrv</td> </tr> <tr> <td>udp://logsrv:514/irttsrv</td> <td>UDP to logsrv:514, tag irttsrv</td> </tr> <tr> <td>tcp://logsrv:8514/</td> <td>TCP to logsrv:8514, default tag irtt</td> </tr>
</table>
<p><b>Note:</b> not available on Windows, Plan 9 or Google Native Client</p> <dl> 
<dt>--timeout=<i>duration</i></dt> 
<dd>Timeout for closing connections if no requests received on a connection (default 1m0s, see Duration units below). 0 means no timeout (not recommended, especially on public servers). Max client interval will be restricted to timeout/4.</dd> 
<dt>--pburst=<i>#</i></dt> 
<dd>Packet burst allowed before enforcing minimum interval (default 5)</dd> 
<dt>--fill=<i>fill</i></dt> 
<dd>Payload fill if not requested (default pattern:69727474). Possible values include:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Fill</td> </tr> <tr> <td><i>none</i></td> <td>Echo client payload (insecure on public servers)</td> </tr> <tr> <td><i>rand</i></td> <td>Use random bytes from Go’s math.rand</td> </tr> <tr> <td><i>pattern:</i>XX</td> <td>Use repeating pattern of hex (default 69727474)</td> </tr>
</table> <dl> 
<dt>--allow-fills=<i>fills</i></dt> 
<dd>Comma separated patterns of fill requests to allow (default rand). See options for <i>–fill</i>. Notes:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Patterns may contain * for matching</dd> 
<dt>•</dt> 
<dd>Allowing non-random fills insecure on public servers</dd> 
<dt>•</dt> 
<dd>Use <i>--allow-fills=&quot;&quot;</i> to disallow all fill requests</dd>
</dl> <dl> 
<dt>--tstamp=<i>modes</i></dt> 
<dd>Timestamp modes to allow (default dual). Possible values:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Allowed Timestamps</td> </tr> <tr> <td><i>none</i></td> <td>Don’t allow any timestamps</td> </tr> <tr> <td><i>single</i></td> <td>Allow a single timestamp (send, receive or midpoint)</td> </tr> <tr> <td><i>dual</i></td> <td>Allow dual timestamps</td> </tr>
</table> <dl> 
<dt>--no-dscp</dt> 
<dd>Don’t allow setting dscp (default false)</dd> 
<dt>--set-src-ip</dt> 
<dd>Set source IP address on all outgoing packets from listeners on unspecified IP addresses (use for more reliable reply routing, but increases per-packet heap allocations)</dd> 
<dt>--thread</dt> 
<dd>Lock request handling goroutines to OS threads</dd> 
<dt>-h</dt> 
<dd>Show help</dd> 
<dt>-v</dt> 
<dd>Show version</dd>
</dl> <h3>Host formats</h3>
<p>Hosts may be either hostnames (for IPv4 or IPv6) or IP addresses. IPv6 addresses must be surrounded by brackets and may include a zone after the % character. Examples:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Type</td> <td>Example</td> </tr> <tr> <td>IPv4 IP</td> <td>192.168.1.10</td> </tr> <tr> <td>IPv6 IP</td> <td>[2001:db8:8f::2/32]</td> </tr> <tr> <td>IPv4/6 hostname</td> <td>localhost</td> </tr>
</table>
<p><b>Note:</b> IPv6 addresses must be quoted in most shells.</p> <h3>Duration units</h3>
<p>Durations are a sequence of decimal numbers, each with optional fraction, and unit suffix, such as: “300ms”, “1m30s” or “2.5m”. Sanity not enforced.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Suffix</td> <td>Unit</td> </tr> <tr> <td>h</td> <td>hours</td> </tr> <tr> <td>m</td> <td>minutes</td> </tr> <tr> <td>s</td> <td>seconds</td> </tr> <tr> <td>ms</td> <td>milliseconds</td> </tr> <tr> <td>ns</td> <td>nanoseconds</td> </tr>
</table> <h2>SECURITY</h2>
<p>Running an IRTT server that’s open to the outside world requires some additional attention. For starters, the command line flags should be used to, at a minimum:</p>
<dl> 
<dt>•</dt> 
<dd>Restrict the duration (<i>-d</i>), interval (<i>-i</i>) and length (<i>-l</i>) of tests, particularly for public servers</dd> 
<dt>•</dt> 
<dd>Set an HMAC key (<i>--hmac</i>) for private servers to prevent unauthorized discovery and use</dd>
</dl>
<p>In addition, there are various <a href="/docs/linux/man/1-systemd/">systemd</a>(1) options available for securing services. The irtt.service file included with the distribution sets some commonly used options, but should not be considered exhaustive.</p>
<p>To secure a server for public use, additional steps may be taken that are outside of the scope of this documentation, including but not limited to:</p>
<dl> 
<dt>•</dt> 
<dd>Installing irtt in an unprivileged container</dd> 
<dt>•</dt> 
<dd>Setting up an iptables firewall (only UDP port 2112 must be open)</dd> 
<dt>•</dt> 
<dd>Setting up a chroot jail</dd>
</dl>
<p>It should be noted that there are no known security vulnerabilities in the Go language at this time, and the steps above, in particular the chroot jail, may or may not serve to enhance security in any way. Go-based servers are generally regarded as safe because of Go’s high-level language constructs for memory management, and at this time IRTT makes no use of Go’s unsafe (https://golang.org/pkg/unsafe/) package.</p> <h2>EXIT STATUS</h2>
<p><i>irtt server</i> exits with one of the following status codes:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Code</td> <td>Meaning</td> </tr> <tr> <td>0</td> <td>Success</td> </tr> <tr> <td>1</td> <td>Runtime error</td> </tr> <tr> <td>2</td> <td>Command line error</td> </tr> <tr> <td>3</td> <td>Two interrupt signals received</td> </tr>
</table> <h2>EXAMPLES</h2>
<dl> 
<dt>$ irtt server</dt> 
<dd>Starts the server and listens on all addresses (unspecified address)</dd> 
<dt>$ irtt server -d 30s -i 20ms -l 256 --fill=rand --allow-fills=&quot;&quot;</dt> 
<dd>Starts the server and listens on all addresses, setting the maximum test duration to 30 seconds, minimum interval to 20 ms, and maximum packet length to 256 bytes. Disallows fill requests and forces all return packets to be filled with random data.</dd> 
<dt>$ irtt server -b 192.168.100.11:64381 --hmac=secret</dt> 
<dd>Starts the server and binds to IPv4 address 192.168.100.11, port 64381. Requires a valid HMAC on all packets with the key <i>secret</i>, otherwise packets are dropped.</dd>
</dl> <h2>SEE ALSO</h2>
<p>irtt(1), irtt-client(1)</p>
<p>IRTT GitHub repository (https://github.com/heistp/irtt/)</p>
