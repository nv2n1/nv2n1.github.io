---
title: "sc_erosprober(1)"
name: "sc_erosprober"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_erosprober/"
description: "sc_erosprober – scamper driver to periodically probe addresses and rotate output files."
---

<p><code>sc_erosprober</code> – scamper driver to periodically probe addresses and rotate output files.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_erosprober</code></td> <td>[<code>-a</code> <var>addrfile</var>] [<code>-c</code> <var>command</var>] [<code>-I</code> <var>interval</var>] [<code>-l</code> <var>logfile</var>] [<code>-o</code> <var>outfile</var>] [<code>-O</code> <var>option</var>] [<code>-p</code> <var>port</var>] [<code>-R</code> <var>rotation</var>] [<code>-U</code> <var>unix-scamper</var>] [<code>-x</code> <var>unix-control</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_erosprober</code> utility provides the ability to connect to a running scamper(1) instance and use it to periodically probe a set of addresses at a defined interval, and periodically rotate the output file at a defined interval. The supported options to <code>sc_erosprober</code> are as follows:</p>
<dl> 
<dt><code>-a</code> <var>addrfile</var></dt> 
<dd>specifies the name of the input file which consists of a sequence of IP addresses to probe, one address per line.</dd> 
<dt><code>-c</code> <var>command</var></dt> 
<dd>specifies the command to use with each address. <code>sc_erosprober</code> supports the trace and ping commands, and their options, in scamper. scamper(1) documents the options available in trace and ping.</dd> 
<dt><code>-I</code> <var>interval</var></dt> 
<dd>specifies the probe interval, in seconds, between probing each address. <code>sc_erosprober</code> will spread the probing of the addresses across the interval. If there are 10 addresses to probe at an interval of 20 seconds, then <code>sc_erosprober</code> will issue a command every two seconds.</dd> 
<dt><code>-l</code> <var>logfile</var></dt> 
<dd>specifies the name of a file to log progress output from <code>sc_erosprober</code> generated at run time.</dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>specifies the prefix of the name of the output file to be written. The output file will use the warts(5) format. <code>sc_erosprober</code> will create a sequence of files named using the prefix and a timestamp.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>allows the behavior of <code>sc_erosprober</code> to be further tailored. The current choices for this option are: <ul> <li><b>noshuffle:</b> do not shuffle the order of addresses before probing starts.</li> <li><b>nooutfile:</b> do not write to warts files, just do the probing.</li> </ul> </dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>specifies the port on the local host where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-R</code> <var>rotation</var></dt> 
<dd>specifies the rotation interval, in seconds, between rotating output files.</dd> 
<dt><code>-U</code> <var>unix-scamper</var></dt> 
<dd>specifies the name of a unix domain socket where scamper(1) is accepting control socket connections. This socket is used by <code>sc_erosprober</code> to send probing commands to scamper(1)</dd> 
<dt><code>-x</code> <var>unix-control</var></dt> 
<dd>specifies the name of a unix domain socket where <code>sc_erosprober</code> is accepting control socket connections. This socket can be used by a local process to adjust the probing list at run time.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Given a set of IPv4 and IPv6 addresses contained in a file named addrs and a scamper process listening at sock configured to probe at 100 packets per second started as follows:</p>

<p><code>scamper -U scamper-sock -p 100</code></p>
<p>the following command will ping the addresses every two minutes using one packet, and create an output file every thirty seconds prefixed with foo:</p>

<p><code>sc_erosprober -U scamper-sock -a addrs -o foo -I 120 -R 30 -c 'ping -c 1'</code></p>
<p>The following command will traceroute towards the addresses every 15 minutes, creating an output file every minute, with an <code>sc_erosprober</code> control socket:</p>

<p><code>sc_erosprober -U scamper-sock -x erosprober-sock -a addrs -o foo -I 900 -R 60 -c 'trace'</code></p>
<p>To add an address to the probeset at runtime, using netcat, use:</p>
<p><code>nc -U erosprober-sock</code></p>
<p><code>+192.0.2.1</code></p>
<p>To remove an address from the probeset at runtime, using netcat, use:</p>
<p><code>nc -U erosprober-sock</code></p>
<p><code>-192.0.31.60</code></p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_wartsdump(1), sc_warts2text(1), sc_warts2json(1), warts(5)</p> <h2>AUTHORS</h2>
<p><code>sc_erosprober</code> was written by Matthew Luckie.</p>
