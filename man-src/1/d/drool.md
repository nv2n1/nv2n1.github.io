---
title: "drool(1)"
name: "drool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drool/"
description: "drool – DNS Replay Tool"
---

<p>drool – DNS Replay Tool</p> <h2>SYNOPSIS</h2>
<pre><code>drool command [ options ] &lt; arguments &gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>drool</b> can replay DNS traffic from packet capture (PCAP) files and send it to a specified server, with options such as to manipulate the timing between packets, as well as loop packets infinitely or for a set number of iterations. This tool's goal is to be able to produce a high amount of UDP packets per second and TCP sessions per second on common hardware.</p>
<p>The purpose can be to simulate Distributed Denial of Service (DDoS) attacks on the DNS and measure normal DNS querying. For example, the tool could enable you to take a snapshot of a DDoS and be able to replay it later to test if new code or hardening techniques are useful, safe &amp; effective. Another example is to be able to replay a packet stream for a bug that is sequence- and/or timing-related in order to validate the efficacy of subsequent bug fixes.</p> <h2>COMMANDS</h2>
<p><b>drool</b> is divided into various commands for different scenarios. Each command has it's own man-page, may take different arguments and may have additional options.</p>
<dl> 
<dt><b>replay</b></dt> 
<dd>Replay DNS from a PCAP file, see <i>drool-replay</i>(1).</dd> 
<dt><b>respdiff</b></dt> 
<dd>Replay DNS and store the responses along with the responses found in the PCAP for analysis with the <i>respdiff</i> tool-chain, see <i>drool-respdiff</i>(1).</dd>
</dl> <h2>OPTIONS</h2>
<p>These options are generic for all <b>drool</b> commands.</p>
<dl> 
<dt><b>--csv</b></dt> 
<dd>Output statistics as CSV.</dd> 
<dt><b>--json</b></dt> 
<dd>Output statistics as JSON.</dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Enable verbose logging, can be given multiple times to increase verbosity level.</dd> 
<dt><b>-h --help</b></dt> 
<dd>Print help and exit.</dd> 
<dt><b>-V --version</b></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>EXIT VALUES</h2>
<p>0 - no error <br/> 1 - generic error</p> <h2>SEE ALSO</h2>
<p>drool-replay(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://github.com/DNS-OARC/drool/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
