---
title: "sc_tracediff(1)"
name: "sc_tracediff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_tracediff/"
description: "sc_tracediff – display traceroute paths where the path has changed."
---

<p><code>sc_tracediff</code> – display traceroute paths where the path has changed.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_tracediff</code></td> <td>[<code>-a</code>] [<code>-m</code> <var>method</var>] [<code>-n</code>] file1.warts file2.warts</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_tracediff</code> utility displays pairs of traceroutes to a destination where the path has changed. It takes two warts files as input and displays paths where a hop differs by its address. The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>dump all traceroute pairs regardless of whether they have changed.</dd> 
<dt><code>-m</code> <var>method</var></dt> 
<dd>specifies the method used to match pairs of traceroutes together. If <var>dst</var> is specified, traceroutes are matched if the destination IP address of both traces are the same. If <var>userid</var> is specified, traceroutes are matched if the userid field of both traces are the same. If <var>dstuserid</var> is specified, traceroutes are matched if the destination IP address and userid fields are the same. By default, the destination IP address is used.</dd> 
<dt><code>-n</code></dt> 
<dd>names should be reported instead of IP addresses, where possible.</dd>
</dl>
<p><code>sc_tracediff</code> can be useful in network monitoring to identify when a forward IP path has changed. In this scenario, it is recommended that Paris traceroute is used with the same UDP source and destination ports for each execution of scamper so that only paths that have changed are identified, not merely alternate paths visible due to per-flow load-balancing. By default scamper uses a source port based on the process ID, which will change with each execution of scamper.</p> <h2>EXAMPLES</h2>
<p>The command:</p>
<p>scamper -O warts -o file1.warts -c 'trace -P udp-paris -s 31337' -f list.txt</p>
<p>collects the forward IP paths towards a set of IP addresses found in list.txt using 31337 as the UDP source port value. If the above command is adjusted to subsequently collect file2.warts, then we can identify paths that have subsequently changed with the command:</p>
<p>sc_tracediff file1.warts file2.warts</p>
<p>If Paris traceroute with ICMP probes is preferred, then the following invocation of scamper is appropriate:</p>
<p>scamper -O warts -o file1.warts -c 'trace -P icmp-paris -d 31337' -f list.txt</p>
<p>In this case, scamper uses 31337 as the ICMP checksum value in each probe.</p> <h2>SEE ALSO</h2>
<p>scamper(1),</p>
<p><cite>B. Augustin, X. Cuvellier, B. Orgogozo, F. Viger, T. Friedman, M. Latapy, C. Magnien, and R. Teixeira, Avoiding traceroute anomalies with Paris traceroute, Proc. ACM/SIGCOMM Internet Measurement Conference 2006.</cite></p> <h2>AUTHOR</h2>
<p><code>sc_tracediff</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
