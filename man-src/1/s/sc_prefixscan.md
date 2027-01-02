---
title: "sc_prefixscan(1)"
name: "sc_prefixscan"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_prefixscan/"
description: "sc_prefixscan – scamper driver to test if a set of IPv4 links are point-to-point."
---

<p><code>sc_prefixscan</code> – scamper driver to test if a set of IPv4 links are point-to-point.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_prefixscan</code></td> <td>[<code>-D</code>] [<code>-i</code> <var>infile</var>] [<code>-o</code> <var>outfile</var>] [<code>-p</code> <var>port</var>] [<code>-l</code> <var>logfile</var>] [<code>-U</code> <var>unix-socket</var>] [<code>-w</code> <var>wait</var>] [<code>-x</code> <var>prefixlen</var>]</td> </tr>
</table><table> <tr> <td><code>sc_prefixscan</code></td> <td>[<code>-r</code> <var>data-file</var>] [<code>-x</code> <var>prefixlen</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_prefixscan</code> utility provides the ability to connect to a running scamper(1) instance and use it to collect data to infer if an IPv4 link is likely a point-to-point link using the prefixscan method. An address B is the in-bound interface of a router in a traceroute path if we find an alias A' of the address A returned for the previous hop and A' is a /31 or /30 mate of B, i.e. the link between A and B is a point-to-point link. The prefixscan method infers A and A' are aliases if the IPIDs in responses to five alternating probes sent one second apart monotonically increase and differ by no more than 1,000, or probes to A and A' elicit responses with a common source address. The first technique is a pairwise comparison similar to Ally, and the second is the Mercator technique. The supported options to <code>sc_prefixscan</code> are as follows:</p>
<dl> 
<dt><code>-D</code></dt> 
<dd>causes <code>sc_prefixscan</code> to detach and become a daemon.</dd> 
<dt><code>-i</code> <var>infile</var></dt> 
<dd>specifies a file containing a list of IPv4 address pairs adjacent in traceroute paths to test if they are point-to-point links.</dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>specifies the name of the output file to be written during the data collection phase. The output file will use the warts(5) format.</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>specifies the port on the local host where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-l</code> <var>logfile</var></dt> 
<dd>specifies the name of a file to log progress output from <code>sc_prefixscan</code> generated at run time.</dd> 
<dt><code>-r</code> <var>data-file</var></dt> 
<dd>specifies the name of the data file to be parsed for point-to-point link inferences that were collected by <code>sc_prefixscan</code> in a previous data collection.</dd> 
<dt><code>-U</code> <var>unix-socket</var></dt> 
<dd>specifies the name of a unix domain socket where a local scamper(1) instance is accepting control socket connections.</dd> 
<dt><code>-w</code> <var>wait</var></dt> 
<dd>specifies the length of time in seconds to wait between probing the same IPv4 address with different methods. By default, <code>sc_prefixscan</code> waits five seconds between methods.</dd> 
<dt><code>-x</code> <var>prefixlen</var></dt> 
<dd>specifies the maximum size of prefix to consider. By default, <code>sc_prefixscan</code> considers up to an IPv4 /30 prefix.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Given a traceroute with the following path:</p>

<p><code>traceroute to 192.0.30.64</code></p>
<p><code>1 192.0.2.1</code></p>
<p><code>2 192.0.32.10</code></p>
<p><code>3 192.0.31.8</code></p>
<p><code>4 192.0.30.64</code></p>
<p>then to collect data to infer if the implied IPv4 links are point-to-point, put the links in a file named infile.txt formatted as follows:</p>

<p><code>192.0.2.1 192.0.32.10</code></p>
<p><code>192.0.32.10 192.0.31.8</code></p>
<p><code>192.0.31.8 192.0.30.64</code></p>
<p>and use a scamper(1) daemon listening on port 31337 using:</p>

<p><code>sc_prefixscan -i infile.txt -o outfile.warts -p 31337</code></p>
<p>To obtain the inferred point-to-point links from outfile.warts:</p>

<p><code>sc_prefixscan -r outfile.warts</code></p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_ally(1), sc_ipiddump(1), sc_wartsdump(1), sc_warts2text(1), sc_warts2json(1),</p>
<p><cite>M. Luckie and k. claffy, A Second Look at Detecting Third-party Addresses in Traceroute Traces with the IP Timestamp Option, Proc. Passive and Active Measurement Conference 2014.</cite></p>
<p><cite>R. Govindan and H. Tangmunarunkit, Heuristics for Internet Map Discovery, Proc. IEEE INFOCOM 2000.</cite></p>
<p><cite>N. Spring, R. Mahajan, and D. Wetherall, Measuring ISP topologies with Rocketfuel, Proc. ACM SIGCOMM 2002.</cite></p> <h2>AUTHORS</h2>
<p><code>sc_prefixscan</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
