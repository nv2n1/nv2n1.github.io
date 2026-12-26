---
title: "fping(8)"
name: "fping"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fping/"
description: "fping – send ICMP ECHO_REQUEST packets to network hosts"
---

<p>fping – send ICMP ECHO_REQUEST packets to network hosts</p> <h2>SYNOPSIS</h2>
<pre><code>fping [ options ] [ systems... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fping</b> is a program like <b>ping</b> which uses the Internet Control Message Protocol (ICMP) echo request to determine if a target host is responding. <b>fping</b> differs from <b>ping</b> in that you can specify any number of targets on the command line, or specify a file containing the lists of targets to ping. Instead of sending to one target until it times out or replies, <b>fping</b> will send out a ping packet and move on to the next target in a round-robin fashion. In the default mode, if a target replies, it is noted and removed from the list of targets to check; if a target does not respond within a certain time limit and/or retry limit it is designated as unreachable. <b>fping</b> also supports sending a specified number of pings to a target, or looping indefinitely (as in <b>ping</b> ). Unlike <b>ping</b>, <b>fping</b> is meant to be used in scripts, so its output is designed to be easy to parse. Current statistics can be obtained without termination of process with signal SIGQUIT (^\ from the keyboard on most systems).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b>, <b>--ipv4</b></dt> 
<dd>Restrict name resolution and IPs to IPv4 addresses.</dd> 
<dt><b>-6</b>, <b>--ipv6</b></dt> 
<dd>Restrict name resolution and IPs to IPv6 addresses.</dd> 
<dt><b>-a</b>, <b>--alive</b></dt> 
<dd>Show systems that are alive.</dd> 
<dt><b>-A</b>, <b>--addr</b></dt> 
<dd>Display targets by address rather than DNS name. Combined with -d, the output will be both the ip and (if available) the hostname.</dd> 
<dt><b>-b</b>, <b>--size</b>=<i>BYTES</i></dt> 
<dd>Number of bytes of ping data to send. The minimum size (normally 12) allows room for the data that <b>fping</b> needs to do its work (sequence number, timestamp). The reported received data size includes the IP header (normally 20 bytes) and ICMP header (8 bytes), so the minimum total size is 40 bytes. Default is 56, as in <b>ping</b>. Maximum is the theoretical maximum IP datagram size (64K), though most systems limit this to a smaller, system-dependent number.</dd> 
<dt><b>-B</b>, <b>--backoff</b>=<i>N</i></dt> 
<dd>Backoff factor. In the default mode, <b>fping</b> sends several requests to a target before giving up, waiting longer for a reply on each successive request. This parameter is the value by which the wait time (<b>-t</b>) is multiplied on each successive request; it must be entered as a floating-point number (x.y). The default is 1.5.</dd> 
<dt><b>-c</b>, <b>--count</b>=<i>N</i></dt> 
<dd>Number of request packets to send to each target. In this mode, a line is displayed for each received response (this can suppressed with <b>-q</b> or <b>-Q</b>). Also, statistics about responses for each target are displayed when all requests have been sent (or when interrupted).</dd> 
<dt><b>-C</b>, <b>--vcount</b>=<i>N</i></dt> 
<dd>Similar to <b>-c</b>, but the per-target statistics are displayed in a format designed for automated response-time statistics gathering. For example:  <pre> $ fping -C 5 -q somehost
 somehost : 91.7 37.0 29.2 - 36.8
    </pre> <p>shows the response time in milliseconds for each of the five requests, with the &quot;-&quot; indicating that no response was received to the fourth request.</p> </dd> 
<dt><b>-d</b>, <b>--rdns</b></dt> 
<dd>Use DNS to lookup address of ping target. This allows you to give fping a list of IP addresses as input and print hostnames in the output. This is similar to option <b>-n</b>/<b>--name</b>, but will force a reverse-DNS lookup even if you give hostnames as target (NAME-&gt;IP-&gt;NAME).</dd> 
<dt><b>-D</b>, <b>--timestamp</b></dt> 
<dd>Add Unix timestamps in front of output lines generated with in looping or counting modes (<b>-l</b>, <b>-c</b>, or <b>-C</b>).</dd> 
<dt><b>-e</b>, <b>--elapsed</b></dt> 
<dd>Show elapsed (round-trip) time of packets.</dd> 
<dt><b>-f</b>, <b>--file</b></dt> 
<dd>Read list of targets from a file. This option can only be used by the root user. Regular users should pipe in the file via stdin:  <pre> $ fping &lt; targets_file
    </pre> </dd> 
<dt><b>-g</b>, <b>--generate</b> <i>addr/mask</i></dt> 
<dd>Generate a target list from a supplied IP netmask, or a starting and ending IP. Specify the netmask or start/end in the targets portion of the command line. If a network with netmask is given, the network and broadcast addresses will be excluded. ex. To ping the network 192.168.1.0/24, the specified command line could look like either:  <pre> $ fping -g 192.168.1.0/24
    </pre> <p>or</p>  <pre> $ fping -g 192.168.1.1 192.168.1.254
    </pre> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-H</b>, <b>--ttl</b>=<i>N</i></dt> 
<dd>Set the IP TTL field (time to live hops).</dd> 
<dt><b>-i</b>, <b>--interval</b>=<i>MSEC</i></dt> 
<dd>The minimum amount of time (in milliseconds) between sending a ping packet to any target (default is 10, minimum is 1).</dd> 
<dt><b>-I</b>, <b>--iface</b>=<i>IFACE</i></dt> 
<dd>Set the interface (requires SO_BINDTODEVICE support).</dd> 
<dt><b>-l</b>, <b>--loop</b></dt> 
<dd>Loop sending packets to each target indefinitely. Can be interrupted with Ctrl-C; statistics about responses for each target are then displayed.</dd> 
<dt><b>-m</b>, <b>--all</b></dt> 
<dd>Send pings to each of a target host's multiple IP addresses (use of option '-A' is recommended).</dd> 
<dt><b>-M</b>, <b>--dontfrag</b></dt> 
<dd>Set the &quot;Don't Fragment&quot; bit in the IP header (used to determine/test the MTU).</dd> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>If targets are specified as IP addresses, do a reverse-DNS lookup on them to print hostnames in the output.</dd> 
<dt><b>-N</b>, <b>--netdata</b></dt> 
<dd>Format output for netdata (-l -Q are required). See: &lt;http://my-netdata.io/&gt;</dd> 
<dt><b>-o</b>, <b>--outage</b></dt> 
<dd>Calculate &quot;outage time&quot; based on the number of lost pings and the interval used (useful for network convergence tests).</dd> 
<dt><b>-O</b>, <b>--tos</b>=<i>N</i></dt> 
<dd>Set the typ of service flag (TOS). <i>N</i> can be either decimal or hexadecimal (0xh) format.</dd> 
<dt><b>-p</b>, <b>--period</b>=<i>MSEC</i></dt> 
<dd>In looping or counting modes (<b>-l</b>, <b>-c</b>, or <b>-C</b>), this parameter sets the time in milliseconds that <b>fping</b> waits between successive packets to an individual target. Default is 1000 and minimum is 10.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet. Don't show per-probe results, but only the final summary. Also don't show ICMP error messages.</dd> 
<dt><b>-Q</b>, <b>--squiet</b>=<i>SECS</i></dt> 
<dd>Like <b>-q</b>, but additionally show interval summary results every <i>SECS</i> seconds.</dd> 
<dt><b>-r</b>, <b>--retry</b>=<i>N</i></dt> 
<dd>Retry limit (default 3). This is the number of times an attempt at pinging a target will be made, not including the first try.</dd> 
<dt><b>-R</b>, <b>--random</b></dt> 
<dd>Instead of using all-zeros as the packet data, generate random bytes. Use to defeat, e.g., link data compression.</dd> 
<dt><b>-s</b>, <b>--stats</b></dt> 
<dd>Print cumulative statistics upon exit.</dd> 
<dt><b>-S</b>, <b>--src</b>=<i>addr</i></dt> 
<dd>Set source address.</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>MSEC</i></dt> 
<dd>Initial target timeout in milliseconds. In the default, non-loop mode, the default timeout is 500ms, and it represents the amount of time that <b>fping</b> waits for a response to its first request. Successive timeouts are multiplied by the backoff factor specified with <b>-B</b>. <p>In loop/count mode, the default timeout is automatically adjusted to match the &quot;period&quot; value (but not more than 2000ms). You can still adjust the timeout value with this option, if you wish to, but note that setting a value larger than &quot;period&quot; produces inconsistent results, because the timeout value can be respected only for the last ping.</p> <p>Also note that any received replies that are larger than the timeout value, will be discarded.</p> </dd> 
<dt><b>-T</b> <i>n</i></dt> 
<dd>Ignored (for compatibility with fping 2.4).</dd> 
<dt><b>-u</b>, <b>--unreach</b></dt> 
<dd>Show targets that are unreachable.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print <b>fping</b> version information.</dd> 
<dt><b>-x</b>, <b>--reachable</b>=<i>N</i></dt> 
<dd>Given a list of hosts, this mode checks if number of reachable hosts is &gt;= N and exits true in that case.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Generate 20 pings to two hosts in ca. 1 second (i.e. one ping every 50 ms to each host), and report every ping RTT at the end:</p>

<pre> $ fping --quiet --interval=1 --vcount=20 --period=50 127.0.0.1 127.0.0.2
</pre> <h2>AUTHORS</h2>
<ul> <li>Roland J. Schemers III, Stanford University, concept and versions 1.x</li> <li>RL &quot;Bob&quot; Morgan, Stanford University, versions 2.x</li> <li>David Papp, versions 2.3x and up</li> <li>David Schweikert, versions 3.0 and up</li>
</ul>
<p><b>fping website: &lt;http://www.fping.org&gt;</b></p> <h2>DIAGNOSTICS</h2>
<p>Exit status is 0 if all the hosts are reachable, 1 if some hosts were unreachable, 2 if any IP addresses were not found, 3 for invalid command line arguments, and 4 for a system call failure.</p> <h2>RESTRICTIONS</h2>
<p>If fping was configured with &quot;--enable-safe-limits&quot;, the following values are not allowed for non-root users:</p>
<ul> <li><b>-i</b> <i>n</i>, where <i>n</i> &lt; 1 msec</li> <li><b>-p</b> <i>n</i>, where <i>n</i> &lt; 10 msec</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ping/">ping</a>(8)</p>
