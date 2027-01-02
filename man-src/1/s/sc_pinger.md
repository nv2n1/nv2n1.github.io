---
title: "sc_pinger(1)"
name: "sc_pinger"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_pinger/"
description: "sc_pinger – scamper driver to run ping with different probe methods on a list of addresses."
---

<p><code>sc_pinger</code> – scamper driver to run ping with different probe methods on a list of addresses.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_pinger</code></td> <td>[<code>-?D</code>] [<code>-a</code> <var>infile</var>] [<code>-o</code> <var>outfile</var>] [<code>-p</code> <var>port</var>] [<code>-U</code> <var>unix-socket</var>] [<code>-c</code> <var>probe-count</var>] [<code>-m</code> <var>method</var>] [<code>-t</code> <var>logfile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_pinger</code> utility provides the ability to connect to a running scamper(1) instance and run ping on a set of IPv4 and IPv6 addresses. For each address in the file, <code>sc_pinger</code> will try ICMP, UDP, and TCP-ack probe methods to solicit responses from the address. <code>sc_pinger</code> will not try all methods if one method obtains responses. The output of <code>sc_pinger</code> is written to a warts(5) file, which can then be processed to extract details of responses. The options are as follows:</p>
<dl> 
<dt><code>-</code>?</dt> 
<dd>prints a list of command line options and a synopsis of each.</dd> 
<dt><code>-D</code></dt> 
<dd>causes <code>sc_pinger</code> to detach and become a daemon.</dd> 
<dt><code>-a</code> <var>infile</var></dt> 
<dd>specifies the name of the input file which consists of a sequence of IPv4 and IPv6 addresses, one per line.</dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>specifies the name of the output file to be written. The output file will use the warts(5) format.</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>specifies the port on the local host where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-U</code> <var>unix-socket</var></dt> 
<dd>specifies the name of a unix domain socket where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-c</code> <var>probe-count</var></dt> 
<dd>specifies the number of probes to send for each method. <code>sc_pinger</code> accepts two formats: a single integer that specifies the number of probes (and responses) desired; or, two integers, separated by /, that specify the number of responses desired and maximum number of probes to send. By default, <code>sc_pinger</code> seeks three responses from up to five probes.</dd> 
<dt><code>-m</code> <var>method</var></dt> 
<dd>specifies a single probe method to try. The available probe methods are the same as scamper's ping implementation, listed in scamper(1) manual page. By default, <code>sc_pinger</code> uses ICMP-echo, UDP-dport, and TCP-ack-sport to destination port 80.</dd> 
<dt><code>-t</code> <var>logfile</var></dt> 
<dd>specifies the name of a file to log output from <code>sc_pinger</code> generated at run time.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Given a set of IPv4 and IPv6 address sets in a file named infile.txt:</p>

<pre>192.0.2.1
192.0.32.10
192.0.31.60
2001:db8::1</pre>
<p>and a scamper(1) daemon listening on port 31337, then these addresses can be probed using</p>

<p><code>sc_pinger -a infile.txt -o outfile.warts -p 31337</code></p>
<p>To send 4 probes, and stop after receiving two responses:</p>

<p><code>sc_pinger -a infile.txt -o outfile.warts -p 31337 -c 2/4</code></p>
<p>To use ICMP-echo and TCP-syn probes to destination port 443</p>

<p><code>sc_pinger -a infile.txt -o outfile.warts -p 31337 -m icmp-echo -m 'tcp-syn -d 443'</code></p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_wartsdump(1), sc_warts2json(1), sc_warts2text(1)</p> <h2>AUTHORS</h2>
<p><code>sc_pinger</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
