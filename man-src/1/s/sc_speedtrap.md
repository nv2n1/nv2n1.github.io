---
title: "sc_speedtrap(1)"
name: "sc_speedtrap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_speedtrap/"
description: "sc_speedtrap – scamper driver to resolve aliases for a set of IPv6 interfaces."
---

<p><code>sc_speedtrap</code> – scamper driver to resolve aliases for a set of IPv6 interfaces.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_speedtrap</code></td> <td>[<code>-I</code>] [<code>-a</code> <var>addressfile</var>] [<code>-A</code> <var>aliasfile</var>] [<code>-l</code> <var>logfile</var>] [<code>-o</code> <var>outfile</var>] [<code>-p</code> <var>port</var>] [<code>-s</code> <var>stop</var>] [<code>-S</code> <var>skipfile</var>] [<code>-U</code> <var>unix-socket</var>]</td> </tr>
</table><table> <tr> <td><code>sc_speedtrap</code></td> <td>[<code>-d</code> <var>dump</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_speedtrap</code> utility provides the ability to connect to a running scamper(1) instance and use it to collect data for alias resolution of a set of IPv6 addresses using the &quot;speedtrap&quot; technique. <code>sc_speedtrap</code> induces each address to send fragmented ICMP echo replies, with the goal of obtaining an incrementing Identifier (ID) field in the fragmentation header. If two addresses are aliases, they will return ICMP echo replies with a monotonically increasing value in the ID field because the ID field is implemented as a counter shared amongst all interfaces. <code>sc_speedtrap</code> implements a scalable algorithm to quickly determine which addresses are aliases. Further information about the algorithm is found in the &quot;see also&quot; section. The supported options to <code>sc_speedtrap</code> are as follows:</p>
<dl> 
<dt><code>-a</code> <var>addressfile</var></dt> 
<dd>specifies the name of the input file which consists of a sequence of IPv6 addresses to resolve for aliases, one address per line.</dd> 
<dt><code>-A</code> <var>aliasfile</var></dt> 
<dd>specifies the name of an output file which will receive pairs of aliases, one address-pair per line.</dd> 
<dt><code>-d</code> <var>dump</var></dt> 
<dd>specifies the number identifying an analysis task to conduct. Valid dump numbers are 1-3. See the examples section.</dd> 
<dt><code>-I</code></dt> 
<dd>specifies that the addressfile contains only interfaces known to send fragmentation headers containing incrementing values.</dd> 
<dt><code>-l</code> <var>logfile</var></dt> 
<dd>specifies the name of a file to log output from <code>sc_speedtrap</code> generated at run time.</dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>specifies the name of the output file to be written. The output file will use the warts format.</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>specifies the port on the local host where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-s</code> <var>stop</var></dt> 
<dd>specifies the step at which <code>sc_speedtrap</code> should halt. The available steps are &quot;classify&quot;, &quot;descend&quot;, &quot;overlap&quot;, &quot;descend2&quot;, &quot;candidates&quot;, and &quot;ally&quot;.</dd> 
<dt><code>-S</code> <var>skipfile</var></dt> 
<dd>specifies the name of an input file which contains known aliases that do not need to be resolved, one address-pair per line.</dd> 
<dt><code>-U</code> <var>unix-socket</var></dt> 
<dd>specifies the name of a unix domain socket where scamper(1) is accepting control socket connections.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Given a set of IPv6 addresses contained in a file named addressfile.txt and a scamper process listening on port 31337 configured to probe at 30 packets per second started as follows:</p>

<p><code>scamper -P 31337 -p 30</code></p>
<p>the following command will resolve the addresses for aliases, store the raw measurements in outfile1.warts, and record the interface-pairs that are aliases in aliases.txt:</p>

<p><code>sc_speedtrap -p 31337 -a addressfile.txt -o outfile1.warts -A aliases.txt</code></p>
<p>The next example is useful when inferring aliases from multiple vantage points. Given the output of aliases.txt from a previous measurement, the following will resolve the addressfile for aliases, skipping those in aliases.txt, and appending the new aliases to aliases.txt:</p>

<p><code>sc_speedtrap -p 31337 -a addressfile.txt -o outfile2.warts -A aliases.txt -S aliases.txt</code></p>
<p>To obtain a transitive closure of routers from an input warts file:</p>

<p><code>sc_speedtrap -d 1 outfile1.warts</code></p>
<p>To obtain a list of the interfaces probed and their IPID behaviour:</p>

<p><code>sc_speedtrap -d 2 outfile1.warts</code></p>
<p>To obtain statistics of how many probes are sent in each stage, and how long the stage takes:</p>

<p><code>sc_speedtrap -d 3 outfile1.warts</code></p> <h2>SEE ALSO</h2>
<p><cite>M. Luckie, R. Beverly, W. Brinkmeyer, and k. claffy, Speedtrap: Internet-scale IPv6 Alias Resolution, Proc. ACM/SIGCOMM Internet Measurement Conference 2013.</cite> scamper(1), sc_ally(1), sc_ipiddump(1), sc_wartsdump(1), sc_warts2text(1), sc_warts2json(1),</p> <h2>AUTHORS</h2>
<p><code>sc_speedtrap</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
