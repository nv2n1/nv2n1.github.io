---
title: "sc_radargun(1)"
name: "sc_radargun"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_radargun/"
description: "sc_radargun – scamper driver to run radargun on a list of candidate aliases."
---

<p><code>sc_radargun</code> – scamper driver to run radargun on a list of candidate aliases.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_radargun</code></td> <td>[<code>-?D</code>] [<code>-a</code> <var>infile</var>] [<code>-f</code> <var>fudge</var>] [<code>-o</code> <var>outfile</var>] [<code>-O</code> <var>options</var>] [<code>-p</code> <var>port</var>] [<code>-P</code> <var>pps</var>] [<code>-q</code> <var>attempts</var>] [<code>-r</code> <var>wait-round</var>] [<code>-R</code> <var>round-count</var>] [<code>-t</code> <var>logfile</var>] [<code>-U</code> <var>unix</var>]</td> </tr>
</table><table> <tr> <td><code>sc_radargun</code></td> <td>[<code>-d</code> <var>dump</var>] data-file</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_radargun</code> utility provides the ability to connect to a running scamper(1) instance and infer which of the supplied IPv4 addresses are aliases using the Radargun technique. For all addresses in the file, <code>sc_radargun</code> establishes which probe methods (UDP, TCP-ack, ICMP-echo) solicit an incrementing IP-ID value, and then uses the Radargun technique on addresses where a probe method is able to obtain an incrementing IP-ID for the addresses. The output is written to a warts file. The options are as follows:</p>
<dl> 
<dt><code>-</code>?</dt> 
<dd>prints a list of command line options and a synopsis of each.</dd> 
<dt><code>-D</code></dt> 
<dd>causes <code>sc_radargun</code> to detach and become a daemon.</dd> 
<dt><code>-a</code> <var>infile</var></dt> 
<dd>specifies the name of the input file which consists of a list of IPv4 addresses. The file can either contain sets to test, one set per line, or simply one set, one address per line.</dd> 
<dt><code>-d</code> <var>dump</var></dt> 
<dd>specifies the dump ID to use to analyze the collected data. The current choices for this option are: <ul> <li><b>1:</b> dump inferred aliases.</li> <li><b>2:</b> dump interface classifications.</li> </ul> </dd> 
<dt><code>-f</code> <var>fudge</var></dt> 
<dd>specifies the fudge to use when inferring if a device is deriving IP-ID values from a counter. By default, responses the maximum difference between two samples must be no larger than 5000. The fudge value also impacts alias inference. If a value of zero is used, the IP-ID samples must simply be in order.</dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>specifies the name of the output file to be written. The output file will use the warts format.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>allows the behavior of <code>sc_radargun</code> to be further tailored. The current choices for this option are: <ul> <li><b>nobs:</b> do not consider if IP-ID values might be byte-swapped in the header</li> <li><b>nobudget:</b> do not consider if the radargun measurement can complete in the round time give the packets-per-second rate specified.</li> <li><b>noradargun:</b> do not conduct radargun step. Stop after classifying interface IP-ID behavior.</li> <li><b>noreserved:</b> do not probe reserved IP addresses.</li> <li><b>rows:</b> the addresses in the input file are supplied in rows, and the radargun measurements will probe and evaluate each set independently.</li> <li><b>tc:</b> when dumping candidate aliases, report the transitive closure, rather than pairs in isolation.</li> </ul> </dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>specifies the port on the local host where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-P</code> <var>pps</var></dt> 
<dd>specifies the packets-per-second rate that scamper is running at. The PPS value is used to infer if the radargun measurement can fit in scamper's probe budget.</dd> 
<dt><code>-q</code> <var>attempts</var></dt> 
<dd>specifies the number of probe packets to use to when inferring if an IP address assigns IP-ID values from a counter.</dd> 
<dt><code>-r</code> <var>wait-round</var></dt> 
<dd>specifies the length of time, in seconds, each round should aim to complete in. By default, 30 seconds.</dd> 
<dt><code>-R</code> <var>round-count</var></dt> 
<dd>specifies the number of rounds to pursue in radargun. By default, 30 rounds.</dd> 
<dt><code>-t</code> <var>logfile</var></dt> 
<dd>specifies the name of a file to log progress output from <code>sc_radargun</code> generated at run time.</dd> 
<dt><code>-U</code> <var>unix</var></dt> 
<dd>specifies the name of a unix domain socket where a local scamper(1) instance is accepting control socket connections.</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>sc_radargun</code> requires a scamper(1) instance listening on a port for commands in order to collect data, at 20 packets per second:</p>

<pre>scamper -P 31337 -p 20</pre>
<p>will start a scamper(1) instance listening on port 31337 on the loopback interface. To use <code>sc_radargun</code> to infer which addresses might be aliases, listed in a file named set-1.txt</p>

<pre>192.0.2.2
192.0.32.10
192.0.30.64
192.0.31.8</pre>
<p>the following command will test these IP addresses for aliases using ICMP, UDP, and TCP probes (as appropriate) using the radargun technique with 10 rounds, each round taking 4 seconds:</p>

<pre>sc_radargun -a set-1.txt -o set-1.warts -p 20 -r 4 -R 10</pre>
<p>To use <code>sc_radargun</code> to infer which addresses might be aliases, listed in a file named set-2.txt organized as sets of candidate aliases to test:</p>

<pre>192.0.2.2 192.0.32.10 192.0.30.64 192.0.31.8
192.0.2.3 192.0.32.11 192.0.30.65 192.0.31.9</pre>
<p>the following command will test these organized sets of IP addresses for aliases:</p>

<pre>sc_radargun -a set-2.txt -o set-2.warts -p 20 -O rows</pre>
<p>To use data previously collected with <code>sc_radargun</code> and stored in set-2.warts, to infer likely aliases, reported in pairs:</p>

<pre>sc_radargun -d 1 set-2.warts</pre>
<p>To use data previously collected with <code>sc_radargun</code> and stored in set-2.warts, to report interface IP-ID classifications:</p>

<pre>sc_radargun -d 2 set-2.warts</pre> <h2>SEE ALSO</h2>
<p><cite>A. Bender, R. Sherwood, and N. Spring, Fixing Ally's growing pains with velocity modeling, Proc ACM Internet Measurement Conference 2008.</cite> scamper(1), sc_ally(1), sc_wartsdump(1), sc_warts2json(1)</p> <h2>AUTHORS</h2>
<p><code>sc_radargun</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;, but the original implementation was by Bender et al.</p>
