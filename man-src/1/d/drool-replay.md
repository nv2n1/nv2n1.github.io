---
title: "drool-replay(1)"
name: "drool-replay"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drool-replay/"
description: "drool – DNS Replay Tool"
---

<p>drool – DNS Replay Tool</p> <h2>SYNOPSIS</h2>
<pre><code>drool replay [ options ] file host port</code></pre><h2>DESCRIPTION</h2>
<p><b>drool</b> can replay DNS traffic from packet capture (PCAP) files and send it to a specified server, with options such as to manipulate the timing between packets, as well as loop packets infinitely or for a set number of iterations. This tool's goal is to be able to produce a high amount of UDP packets per second and TCP sessions per second on common hardware.</p>
<p>The purpose can be to simulate Distributed Denial of Service (DDoS) attacks on the DNS and measure normal DNS querying. For example, the tool could enable you to take a snapshot of a DDoS and be able to replay it later to test if new code or hardening techniques are useful, safe &amp; effective. Another example is to be able to replay a packet stream for a bug that is sequence- and/or timing-related in order to validate the efficacy of subsequent bug fixes.</p> <h2>OPTIONS</h2>
<p>These options are specific for the <b>replay</b> command, see <i>drool</i>(1) for generic options.</p>
<dl> 
<dt><b>-D</b></dt> 
<dd>Show DNS queries and responses as processing goes.</dd> 
<dt><b>-n --no-responses</b></dt> 
<dd>Do not wait for responses before sending next request.</dd> 
<dt><b>--no-tcp</b></dt> 
<dd>Do not use TCP.</dd> 
<dt><b>--no-udp</b></dt> 
<dd>Do not use UDP.</dd> 
<dt><b>-T --threads</b></dt> 
<dd>Use threads.</dd> 
<dt><b>--tcp-threads N</b></dt> 
<dd>Set the number of TCP threads to use, default 2.</dd> 
<dt><b>--udp-threads N</b></dt> 
<dd>Set the number of UDP threads to use, default 4.</dd> 
<dt><b>--timeout N.N</b></dt> 
<dd>Set timeout for waiting on responses [seconds.nanoseconds], default 10.0.</dd> 
<dt><b>-t --timing mode[=option]</b></dt> 
<dd>Set the timing mode, see TIMING MODES.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>drool replay --timing multiply=0.5 --no-tcp file.pcap 127.0.0.1 53</b></dt> 
<dd> <p>Send all DNS queries twice as fast as found in the PCAP file to localhost using UDP.</p> </dd> 
<dt><b>drool replay --timing keep --no-udp file.pcap 127.0.0.1 53</b></dt> 
<dd> <p>Send all DNS queries over TCP to localhost as they were recorded.</p> </dd> 
<dt><b>drool replay --no-tcp --no-responses --threads --udp-threads 3 file.pcap 127.0.0.1 53</b></dt> 
<dd> <p>Take all DNS queries found in the PCAP file and send them as fast as possible over UDP to localhost by ignoring both timings, replies and starting 3 threads that will simultaneously send queries.</p> </dd>
</dl> <h2>TIMING MODES</h2>
<dl> 
<dt><b>ignore</b></dt> 
<dd>Set the timing mode to ignore all timings and try to send traffic as fast as possible (default).</dd> 
<dt><b>keep</b></dt> 
<dd>Set the timing mode to try and keep up with interval between the traffic received.</dd> 
<dt><b>add=&lt;nanoseconds&gt;</b></dt> 
<dd>Set the timing mode to add the given nanoseconds to the interval between the traffic received.</dd> 
<dt><b>reduce=&lt;nanoseconds&gt;</b></dt> 
<dd>Set the timing mode to reduce the interval between the traffic received with the given nanoseconds.</dd> 
<dt><b>multiply=&lt;float&gt;</b></dt> 
<dd>Set the timing mode to multiply the interval between the traffic received, this can be thought as percent with 1.00 being 100% of the interval, 2.00 being 200%, 0.10 being 10% and so on.</dd> 
<dt><b>fixed=&lt;nanoseconds&gt;</b></dt> 
<dd>Set the timing between packets to the given nanoseconds.</dd>
</dl> <h2>SEE ALSO</h2>
<p>drool(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://github.com/DNS-OARC/drool/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
