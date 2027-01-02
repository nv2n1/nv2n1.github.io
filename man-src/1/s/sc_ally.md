---
title: "sc_ally(1)"
name: "sc_ally"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_ally/"
description: "sc_ally – scamper driver to run Ally on a list of candidate aliases."
---

<p><code>sc_ally</code> – scamper driver to run Ally on a list of candidate aliases.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_ally</code></td> <td>[<code>-?D</code>] [<code>-a</code> <var>infile</var>] [<code>-o</code> <var>outfile</var>] [<code>-p</code> <var>port</var>] [<code>-U</code> <var>unix-socket</var>] [<code>-f</code> <var>fudge</var>] [<code>-i</code> <var>probe-wait</var>] [<code>-O</code> <var>options</var>] [<code>-q</code> <var>attempts</var>] [<code>-t</code> <var>logfile</var>] [<code>-w</code> <var>waittime</var>]</td> </tr>
</table><table> <tr> <td><code>sc_ally</code></td> <td>[<code>-d</code> <var>dump-id</var>] [<code>-O</code> <var>options</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_ally</code> utility provides the ability to connect to a running scamper(1) instance and have a set of IPv4 address sets tested for aliases using the Ally technique. For each address pair on a single line in the file, <code>sc_ally</code> establishes which probe methods (UDP, TCP-ack, ICMP-echo) solicit an incrementing IP-ID value, and then uses the Ally technique on pairs where a probe method is able to obtain an incrementing IP-ID for both addresses. <code>sc_ally</code> can also infer which IP addresses are aliases using the Mercator common source address technique as a byproduct of the UDP probing that <code>sc_ally</code> does. The output of <code>sc_ally</code> is written to a warts(5) file, which can then be processed to extract aliases. The options are as follows:</p>
<dl> 
<dt><code>-</code>?</dt> 
<dd>prints a list of command line options and a synopsis of each.</dd> 
<dt><code>-D</code></dt> 
<dd>causes <code>sc_ally</code> to detach and become a daemon.</dd> 
<dt><code>-a</code> <var>infile</var></dt> 
<dd>specifies the name of the input file which consists of a sequence of IPv4 addresses, one candidate set per line.</dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>specifies the name of the output file to be written. The output file will use the warts format.</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>specifies the port on the local host where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-U</code> <var>unix-socket</var></dt> 
<dd>specifies the name of a unix domain socket where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-d</code> <var>dump-id</var></dt> 
<dd>specifies the number identifying an analysis to conduct. The current choices for are 1-3, and are: <ul> <li><b>1:</b> dump aliases inferred using the Ally (IPID-based) technique.</li> <li><b>2:</b> dump aliases inferred using the Mercator (common source address based) technique.</li> <li><b>3:</b> dump aliases inferred using both Ally and Mercator techniques.</li> </ul> </dd> 
<dt><code>-f</code> <var>fudge</var></dt> 
<dd>specifies the fudge factor to use when (1) inferring if IPIDs are assigned from a counter, and (2) inferring if two addresses share the same counter. A value of zero will cause ally to infer aliases if the IPIDs are in a monotonic sequence.</dd> 
<dt><code>-i</code> <var>probe-wait</var></dt> 
<dd>specifies the inter-probe gap for both ping and Ally measurements, in milliseconds. The default is 1000ms (1 second); the minimum is 200ms, and the maximum is 2000ms.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>allows the behavior of <code>sc_ally</code> to be further tailored. The current choices for this option are: <ul> <li><b>nobs:</b> do not consider byte swapped IPID values when inferring if IPID values are assigned from a counter.</li> <li><b>tc:</b> dump transitive closure when reporting aliases.</li> </ul> </dd> 
<dt><code>-q</code> <var>attempts</var></dt> 
<dd>specifies the number of probes to use with Ally.</dd> 
<dt><code>-t</code> <var>logfile</var></dt> 
<dd>specifies the name of a file to log output from <code>sc_ally</code> generated at run time.</dd> 
<dt><code>-w</code> <var>waittime</var></dt> 
<dd>specifies the minimum length of time, in seconds, to wait between completing a measurement to a particular IP address and issuing the next.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Given a set of IPv4-address sets in a file named infile.txt:</p>

<pre>192.0.2.1 192.0.32.10 192.0.31.60
192.0.2.2 192.0.31.8
192.0.2.3 192.0.30.64</pre>
<p>and a scamper(1) daemon listening on port 31337, then these addresses can be tested for aliases using</p>
<p>sc_ally -a infile.txt -o outfile.warts -p 31337</p>
<p>To obtain a list of inferred alias pairs using the Ally technique from a warts(5) file:</p>
<p>sc_ally -d 1 outfile.warts</p>
<p>To obtain a list of inferred routers using a transitive closure of alias pairs inferred using the Ally and Mercator techniques:</p>
<p>sc_ally -d 3 -O tc outfile.warts</p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_radargun(1), sc_wartsdump(1), sc_warts2text(1),</p>
<p><cite>N. Spring, R. Mahajan, and D. Wetherall, Measuring ISP topologies with Rocketfuel, Proc. ACM SIGCOMM 2002.</cite></p>
<p><cite>R. Govindan and H. Tangmunarunkit, Heuristics for Internet Map Discovery, Proc. IEEE INFOCOM 2000.</cite></p>
<p><cite>A. Bender, R. Sherwood, and N. Spring, Fixing Ally's growing pains with velocity modeling, Proc. ACM/SIGCOMM Internet Measurement Conference 2008.</cite></p> <h2>AUTHORS</h2>
<p><code>sc_ally</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
