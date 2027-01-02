---
title: "sc_bdrmap(1)"
name: "sc_bdrmap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_bdrmap/"
description: "sc_bdrmap – scamper driver to map first hop border routers of networks"
---

<p><code>sc_bdrmap</code> – scamper driver to map first hop border routers of networks</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_bdrmap</code></td> <td>[<code>-6ADi</code>] [<code>-a</code> <var>ip2as-file</var>] [<code>-c</code> <var>allyconf</var>] [<code>-C</code> <var>flowid</var>] [<code>-f</code> <var>firsthop</var>] [<code>-l</code> <var>log-file</var>] [<code>-M</code> <var>ipmap-file</var>] [<code>-o</code> <var>output-file</var>] [<code>-O</code> <var>option</var>] [<code>-p</code> <var>port</var>] [<code>-U</code> <var>unix</var>] [<code>-R</code> <var>unix</var>] [<code>-S</code> <var>srcaddr</var>] [<code>-v</code> <var>vpases</var>] [<code>-x</code> <var>ixp-file</var>]</td> </tr>
</table><table> <tr> <td><code>sc_bdrmap</code></td> <td>[<code>-6</code>] [<code>-a</code> <var>ip2as-file</var>] [<code>-d</code> <var>dump</var>] [<code>-g</code> <var>delegated-file</var>] [<code>-M</code> <var>ipmap-file</var>] [<code>-n</code> <var>names-file</var>] [<code>-r</code> <var>relationships-file</var>] [<code>-v</code> <var>vpases</var>] [<code>-x</code> <var>ixp-file</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_bdrmap</code> utility provides the ability to connect to a running scamper(1) instance and use it to map the first hop border routers of networks using the &quot;bdrmap&quot; technique. <code>sc_bdrmap</code> uses targeted traceroutes, alias resolution techniques, knowledge of traceroute idiosyncrasies, and codification of topologicial constraints in a structured set of constraints, to correctly identify interdomain links at the granularity of individual border routers. <code>sc_bdrmap</code> operates in two distinct modes: data collection, and data analysis.</p>
<p>In the data collection mode, <code>sc_bdrmap</code> uses Paris traceroute with ICMP-echo probes to trace the paths towards every distinct address block, using a stop-set to avoid re-probing portions of paths that do not provide useful constraints for the first hop border routers, as well as alias resolution techniques (Mercator, Ally, Prefixscan, and the Too-Big-Trick) to collapse the interface graph into a router-level topology. <code>sc_bdrmap</code> will also use probes with the record-route and pre-specified timestamp IP-level options to collect additional information on the return path from a router, where the probes are usable.</p>
<p>In the data analysis mode, <code>sc_bdrmap</code> uses the collected data to infer a router-level topology of the hosting network and the interconnecting routers belonging to the hosting network's neighbors.</p>
<p>The supported options to <code>sc_bdrmap</code> are as follows:</p>
<dl> 
<dt><code>-6</code></dt> 
<dd>specifies that <code>sc_bdrmap</code> should infer IPv6 border routers, and that the input files are for the IPv6 topology. This feature is currently work in progress.</dd> 
<dt><code>-a</code> <var>ip2as-file</var></dt> 
<dd>specifies the IP prefix to Autonomous System (AS) mapping file that <code>sc_bdrmap</code> should use when collecting and analysing topology data. See the examples section for a description of how this file must be formatted.</dd> 
<dt><code>-A</code></dt> 
<dd>specifies the AS numbers (ASNs) that <code>sc_bdrmap</code> should collect data towards. This option is useful for testing and debugging.</dd> 
<dt><code>-c</code> <var>allyconf</var></dt> 
<dd>specifies the number of times that <code>sc_bdrmap</code> should repeat pair-wise alias inferences that were made implying a central shared IP-ID counter. By default, each pair of aliases is tested five additional times at 5 minute intervals because two IP addresses belonging to two different routers could happen to return IP-ID values that imply a central shared IP-ID counter.</dd> 
<dt><code>-C</code> <var>flowid</var></dt> 
<dd>specifies the checksum that scamper should use in ICMP probes, or the source port that scamper should use in UDP probes, so that traceroutes to the same destination will also use the same flowid. By default, the flowid is 0x420.</dd> 
<dt><code>-d</code> <var>dump</var></dt> 
<dd>specifies the dump ID to use to analyze the collected data. Currently, ID values 1 (routers) and 2 (traces) are valid, which dumps inferred routers and annotated traceroute paths, respectively.</dd> 
<dt><code>-D</code></dt> 
<dd>causes <code>sc_bdrmap</code> to detach and become a daemon.</dd> 
<dt><code>-f</code> <var>firsthop</var></dt> 
<dd>specifies the first hop in a traceroute path that <code>sc_bdrmap</code> should begin at when collecting traceroute paths. If <code>sc_bdrmap</code> is being run behind a NAT router, the private IP address of that router is uninteresting, and this option allows that hop to be skipped.</dd> 
<dt><code>-g</code> <var>delegated-file</var></dt> 
<dd>specifies an IP address delegations file that can be provided to <code>sc_bdrmap</code> to allow inferences in the analysis phase of who operates unrouted IP address space.</dd> 
<dt><code>-i</code></dt> 
<dd>specifies the IP addresses that <code>sc_bdrmap</code> should collect data towards. This option is useful for testing and debugging.</dd> 
<dt><code>-l</code> <var>log-file</var></dt> 
<dd>specifies the name of a file to log progress output from <code>sc_bdrmap</code> generated at run time.</dd> 
<dt><code>-M</code> <var>ipmap-file</var></dt> 
<dd>specifies the name of a file containing individual IP address to ASN mappings, which override heuristics inferring if the IP address is from a reserved address, or an IXP address.</dd> 
<dt><code>-n</code> <var>names-file</var></dt> 
<dd>specifies the name of a file containing IP address to domain name system names.</dd> 
<dt><code>-o</code> <var>output-file</var></dt> 
<dd>specifies the name of the output file to be written during the data collection phase. The output file will use the warts(5) format.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>allows the behavior of <code>sc_bdrmap</code> to be further tailored. The current choices for this option are: <ul> <li><b>dumpborders:</b> only dump inferred border routers, not all VP routers.</li> <li><b>dumponedsts:</b> further annotate routers that were only observed towards one AS.</li> <li><b>dumptracesets:</b> dump the traceroutes observed towards networks where no topology was observed to be routed by a neighbor network.</li> <li><b>impatient:</b> probe the destination ASes in order of number of address blocks, so that the probing will complete fastest.</li> <li><b>noalias:</b> do not do alias resolution probes when collecting topology data.</li> <li><b>nogss:</b> do not use a global stop set when collecting topology data.</li> <li><b>noipopts:</b> do not probe with IP record route and IP prespecified timestamp options.</li> <li><b>nomerge:</b> do not analytically merge IP interfaces to routers based on common adjacent neighbor routers.</li> <li><b>noself:</b> do not report links to other routers operated by the network hosting the vantage point.</li> <li><b>randomdst:</b> probe a random address in each address block, rather than the first.</li> <li><b>udp:</b> probe using UDP traceroute probes.</li> </ul> </dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>specifies the port on the local host where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-r</code> <var>relationships-file</var></dt> 
<dd>specifies the AS relationships file which is used in the analysis phase to reason about who owns each router in the observed topology.</dd> 
<dt><code>-R</code> <var>unix</var></dt> 
<dd>specifies the name of a unix domain socket where a remote scamper(1) instance is accepting remote control socket connections.</dd> 
<dt><code>-S</code> <var>srcaddr</var></dt> 
<dd>specifies the source address that scamper(1) should use in probes.</dd> 
<dt><code>-U</code> <var>unix</var></dt> 
<dd>specifies the name of a unix domain socket where a local scamper(1) instance is accepting control socket connections.</dd> 
<dt><code>-v</code> <var>vpases</var></dt> 
<dd>specifies the name of a file, or a list of ASes, that represent the network hosting the vantage point.</dd> 
<dt><code>-x</code> <var>ixp-file</var></dt> 
<dd>specifies the name of a file that contains a list of prefixes used by an IXP to enable interconnection at their facilities.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Given a set of prefixes with origin AS in a file named ip2as.txt, a list of VP ases in vpases.txt, a list of IXP prefixes in ixp.txt, and a scamper(1) instance listening on port 31337 configured to probe at 100 packets per second started as follows:</p>

<p><code>scamper -P 31337 -p 100</code></p>
<p>the following command will collect raw topology data to support inference of border routers for the network hosting the vantage point, storing raw data into bdrmap.warts, and logging run-time information into logfile1.txt:</p>

<p><code>sc_bdrmap -p 31337 -o bdrmap.warts -l logfile1.txt -a ip2as.txt -v vpases.txt -x ixp.txt</code></p>
<p>To infer border routers from the collected data, using the same input files as above, with a set of AS relationships contained in asrel.txt, and a set of prefix delegations assembled from the Regional Internet Registry (RIR) Statistics files in delegated.txt:</p>

<p><code>sc_bdrmap -d routers -a ip2as.txt -g delegated.txt -r asrel.txt -v vpases.txt -x ixp.txt bdrmap.warts &gt;bdrmap.routers.txt</code></p>
<p>To view annotated traceroutes stored in bdrmap.warts with IP to DNS names information stored in names.txt:</p>

<p><code>sc_bdrmap -d traces -a ip2as.txt -v vpases.txt -x ixp.txt -n names.txt bdrmap.wart &gt;bdrmap.traces.txt</code></p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_ally(1), sc_speedtrap(1), sc_wartsdump(1), sc_warts2text(1), sc_warts2json(1)</p>
<p><cite>M. Luckie, A. Dhamdhere, B. Huffaker, D. Clark, and k. claffy, bdrmap: Inference of Borders Between IP Networks, Proc. ACM/SIGCOMM Internet Measurement Conference 2016.</cite></p>
<p><cite>R. Govindan and H. Tangmunarunkit, Heuristics for Internet Map Discovery, Proc. IEEE INFOCOM 2000.</cite></p>
<p><cite>N. Spring, R. Mahajan, and D. Wetherall, Measuring ISP topologies with Rocketfuel, Proc. ACM SIGCOMM 2002.</cite></p>
<p><cite>B. Donnet, P. Raoult, T. Friedman, and M. Crovella, Efficient algorithms for large-scale topology discovery, Proc. ACM SIGMETRICS 2005.</cite></p>
<p><cite>B. Augustin, X. Cuvellier, B. Orgogozo, F. Viger, T. Friedman, M. Latapy, C. Magnien, and R. Teixeira, Avoiding traceroute anomalies with Paris traceroute, Proc. ACM/SIGCOMM Internet Measurement Conference 2006.</cite></p>
<p><cite>A. Bender, R. Sherwood, and N. Spring, Fixing Ally's growing pains with velocity modeling, Proc. ACM/SIGCOMM Internet Measurement Conference 2008.</cite></p>
<p><cite>M. Luckie, Scamper: a Scalable and Extensible Packet Prober for Active Measurement of the Internet, Proc. ACM/SIGCOMM Internet Measurement Conference 2010.</cite></p>
<p><cite>R. Beverly, W. Brinkmeyer, M. Luckie, and J.P. Rohrer, IPv6 Alias Resolution via Induced Fragmentation, Proc. Passive and Active Measurement Conference 2013.</cite></p>
<p><cite>M. Luckie, R. Beverly, W. Brinkmeyer, and k claffy, Speedtrap: Internet-scale IPv6 Alias Resolution, Proc. ACM/SIGCOMM Internet Measurement Conference 2013.</cite></p>
<p><cite>M. Luckie, B. Huffaker, A. Dhamdhere, V. Giotsas, and k claffy, AS Relationships, Customer Cones, and Validation, Proc. ACM/SIGCOMM Internet Measurement Conference 2013.</cite></p> <h2>AUTHOR</h2>
<p><code>sc_bdrmap</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
