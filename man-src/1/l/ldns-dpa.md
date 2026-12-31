---

title: "ldns-dpa(1)"
name: "ldns-dpa"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-dpa/"
description: "dpa – DNS Packet Analyzer. Analyze DNS packets in ip trace files"
---

<p>dpa – DNS Packet Analyzer. Analyze DNS packets in ip trace files</p> <h2>SYNOPSIS</h2>
<pre><code>dpa [ OPTION ] TRACEFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>dpa</b> is used to analyze dns packets in trace files. It has 3 main options: count, filter, and count uniques (i.e. count all different occurrences).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>expressionlist</i></dt> 
<dd>Count occurrences of matching expressions  </dd> 
<dt><b>-f</b> <i>expression</i></dt> 
<dd>Filter: only process packets that match the expression  </dd> 
<dt><b>-h</b></dt> 
<dd>Show usage  </dd> 
<dt><b>-p</b></dt> 
<dd>Show the total number of correct DNS packets, and percentage of -u and -c values (of the total of matching on the -f filter. if no filter is given, percentages are on all correct dns packets)  </dd> 
<dt><b>-of</b> <i>file</i></dt> 
<dd>Write all packets that match the -f flag to file, as pcap data.  </dd> 
<dt><b>-ofh</b> <i>file</i></dt> 
<dd>Write all packets that match the -f flag to file, in hexadecimal format, readable by drill.  </dd> 
<dt><b>-s</b></dt> 
<dd>Show possible match names  </dd> 
<dt><b>-s</b> <i>matchname</i></dt> 
<dd>show possible match operators and values for name  </dd> 
<dt><b>-sf</b></dt> 
<dd>Only evaluate packets (in representation format) that match the -f filter. If no -f was given, evaluate all correct dns packets.  </dd> 
<dt><b>-u</b> <i>matchnamelist</i></dt> 
<dd>Count every occurrence of every value of the matchname (for instance, count all packetsizes, see EXAMPLES in <a href="/docs/linux/man/1-ldns-dpa/">ldns-dpa</a>(1) ).  </dd> 
<dt><b>-ua</b></dt> 
<dd>For every matchname in -u, show the average value of all matches. Behaviour for match types that do not have an integer value is undefined.  </dd> 
<dt><b>-uac</b></dt> 
<dd>For every matchname in -u, show the average number of times this value was encountered.  </dd> 
<dt><b>-um</b> <i>number</i></dt> 
<dd>Only show the results from -u for values that occurred more than &lt;number&gt; times.  </dd> 
<dt><b>-v</b> <i>level</i></dt> 
<dd>Set verbosity to level (1-5, 5 being the highest). Mostly used for debugging.  </dd> 
<dt><b>-notip</b> <i>file</i></dt> 
<dd>Write packets that were not recognized as IP packets to file (as pcap data).  </dd> 
<dt><b>-baddns</b> <i>file</i></dt> 
<dd>Write dns packets that were too mangled to parse to file (as pcap data).  </dd> 
<dt><b>-version</b></dt> 
<dd>Show version and exit  </dd>
</dl> <h2>LIST AND MATCHES</h2>
<p>A &lt;matchnamelist&gt; is a comma separated list of match names (use -s to see possible match names). A &lt;expressionlist&gt; is a comma separated list of expressions.</p>
<p>An expression has the following form: &lt;expr&gt;: (&lt;expr&gt;) <br/> &lt;expr&gt; | &lt;expr&gt; <br/> &lt;expr&gt; &amp; &lt;expr&gt; <br/> &lt;match&gt;</p>
<p>&lt;match&gt;: &lt;matchname&gt; &lt;operator&gt; &lt;value&gt;</p>
<p>&lt;operator&gt;: 	=	equal to &lt;value&gt; 	!=	not equal to &lt;value&gt; 	&gt;	greater than &lt;value&gt; 	&lt;	lesser than &lt;value&gt; 	&gt;=	greater than or equal to &lt;value&gt; 	&lt;=	lesser than or equal to &lt;value&gt; 	~=	contains &lt;value&gt;</p>
<p>See the -s option for possible matchnames, operators and values.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>ldns-dpa -u packetsize -p test.tr</dt> 
<dd>Count all different packetsizes in test.tr and show the percentages.  </dd> 
<dt>ldns-dpa -f &quot;edns=1&amp;qr=0&quot; -of edns.tr test.tr</dt> 
<dd>Filter out all edns enable queries in test.tr and put them in edns.tr  </dd> 
<dt>ldns-dpa -f edns=1 -c tc=1 -u rcode test.tr</dt> 
<dd>For all edns packets, count the number of truncated packets and all their rcodes in test.tr.  </dd> 
<dt>ldns-dpa -c tc=1,qr=0,qr=1,opcode=QUERY test.tr</dt> 
<dd>For all packets, count the number of truncated packets, the number of packets with qr=0, the number of packets with qr=1 and the number of queries in test.tr.  </dd> 
<dt>ldns-dpa -u packetsize -ua test.tr</dt> 
<dd>Show all packet sizes and the average packet size per packet.  </dd> 
<dt>ldns-dpa -u srcaddress -uac test.tr</dt> 
<dd>Show all packet source addresses and the average number of packets sent from this address.  </dd> 
<dt>sudo tcpdump -i eth0 -s 0 -U -w - port 53 | ldns-dpa -f qr=0 -sf</dt> 
<dd>Print all query packets seen on the specified interface.   </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Jelte Jansen for NLnetLabs.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
