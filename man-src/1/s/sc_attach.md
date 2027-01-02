---
title: "sc_attach(1)"
name: "sc_attach"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_attach/"
description: "sc_attach – simple scamper driver."
---

<p><code>sc_attach</code> – simple scamper driver.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_attach</code></td> <td>[<code>-?dDv</code>] [<code>-c</code> <var>command</var>] [<code>-i</code> <var>infile</var>] [<code>-o</code> <var>outfile</var>] [<code>-O</code> <var>options</var>] [<code>-p</code> <var>[ip:]port</var>] [<code>-P</code> <var>priority</var>] [<code>-R</code> <var>unix-domain</var>] [<code>-U</code> <var>unix-domain</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_attach</code> utility provides the ability to connect to a running scamper(1) instance, have a set of commands defined in a file be executed, and the output be written into a single file, in warts format. The options are as follows:</p>
<dl> 
<dt><code>-</code>?</dt> 
<dd>prints a list of command line options and a synopsis of each.</dd> 
<dt><code>-d</code></dt> 
<dd>prints each command sent to scamper(1) on stderr.</dd> 
<dt><code>-D</code></dt> 
<dd>causes <code>sc_attach</code> to operate as a daemon.</dd> 
<dt><code>-v</code></dt> 
<dd>prints the current revision of <code>sc_attach</code> and exits.</dd> 
<dt><code>-c</code> <var>command</var></dt> 
<dd>specifies the scamper(1) command to prepend to each address in the input file.</dd> 
<dt><code>-i</code> <var>infile</var></dt> 
<dd>specifies the name of the input file which consists of a sequence of scamper(1) commands or addresses (with the -c option), one per line. If '-' is specified, commands are read from stdin.</dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>specifies the name of the output file to be written. The output file will use the warts format. If '-' is specified, output will be sent to stdout.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>allows the behavior of <code>sc_attach</code> to be further tailored. The current choices for this option are: <ul> <li><b>random:</b> shuffle the input commands randomly.</li> <li><b>impatient:</b> send commands to scamper without waiting for scamper to ask for them.</li> </ul> </dd> 
<dt><code>-p</code> <var>[ip:]port</var></dt> 
<dd>specifies the IP address and port where a scamper(1) is accepting control socket connections. If an IP address is not specified, <code>sc_attach</code> connects to the specified port on the local host.</dd> 
<dt><code>-P</code> <var>priority</var></dt> 
<dd>specifies the mixing priority scamper(1) should assign to the source.</dd> 
<dt><code>-R</code> <var>unix-domain</var></dt> 
<dd>specifies the unix domain socket on the local host where a remote scamper(1) instance is accepting commands.</dd> 
<dt><code>-U</code> <var>unix-domain</var></dt> 
<dd>specifies the unix domain socket on the local host where a local scamper(1) isntance is accepting commands.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Given a set of commands in a file named infile.txt:</p>

<pre>tbit -M 1280 -u 'http://www.example.com/' 2620:0:2d0:200::10
trace -P udp-paris -M 192.0.2.1
ping -P icmp-echo 192.0.32.10</pre>
<p>and a scamper(1) daemon listening on port 31337, then these commands can be executed using:</p>
<p>sc_attach -i infile.txt -o outfile.warts -p 31337</p>
<p>Given a set of addresses in a file named infile2.txt:</p>

<pre>2620:0:2d0:200::10
192.0.2.1
192.0.32.10</pre>
<p>these addresses can be pinged with <code>sc_attach</code> operating as a daemon with:</p>
<p>sc_attach -D -c 'ping' -i infile2.txt -o outfile2.warts -p 31337</p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_wartsdump(1), sc_warts2json(1)</p> <h2>AUTHORS</h2>
<p><code>sc_attach</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
