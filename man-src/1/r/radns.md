---
title: "radns(1)"
name: "radns"
section: "1"
letter: "r"
url: "/docs/linux/man/1-radns/"
description: "radns – process DNS data from argus(8) data streams / files."
---

<p><b>radns</b> - process DNS data from <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data streams / files.</p> <h2>SYNOPSIS</h2>
<pre><code>radns [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Radns</b> reads <b>argus</b> data from an <i>argus-data</i> source, and extracts and tracks DNS transaction data from the argus data records. <b>radns</b> is a flow record labeler, and can be configured to label flow records with the dns names of the <b>saddr</b> and <b>daddr</b> addresses seen in the outer IP DSR of flow records. As a result, <b>radns</b> can be a stage in an argus data flow stream, enhancing real-time flow records with DNS metadata.</p>
 <h2>OPTIONS</h2>
<p>Radns, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression, and the ability to specify the output style, format and contents for printing data. See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for a complete description of <b>ra options</b>. <b>radns(1)</b> specific options are:</p>

<dl> 
<dt><b>-M</b><i> modes</i></dt> 
<dd>Supported modes are:</dd>
</dl>
 <dl> 
<dt><b>json</b></dt> 
<dd>Print the DNS transaction data in json format.</dd>
</dl>  <h2>CONFIGURATION</h2>
<p><b>radns(1)</b> can be configured using a <b>radns.conf(5)</b> configuration file. See <b>radns.conf(5)</b> for a complete description of <b>radns configuration options</b>.</p>

 <h2>INVOCATION</h2>
<p>A sample invocation of <b>radns(1)</b>. This call reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>inputfile</b> and prints the DNS transaction content as it is read from the <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data.</p>

<pre>% radns -R /usr/local/argus/archive/*/en0/2024/02/05/*.05.10.0* -N 1200
02/05.05:12:50.506561: AAAA? KitAppTV.local. : 
02/05.05:14:30.116963: AAAA? qosient.mail.pairserver.com. :  SOA pairserver.com. ns1.pair.com. root.pair.com. 2024020506 3600 300 604800 7200
02/05.10:01:06.404054: PTR? lb._dns-sd._udp.0.129.37.10.in-addr.arpa. :  SOA 10.in-addr.arpa. prisoner.iana.org. hostmaster.root-servers.org. 1 604800 60 604800 604800
apophis:argus-clients-5.0 carter$ bin/radns -M json -R /usr/local/argus/archive/*/en0/2024/02/05/*.05.10.0* -N 1250
02/05.05:12:50.506561: AAAA? KitAppTV.local. : 
02/05.05:14:30.116963: AAAA? qosient.mail.pairserver.com. :  SOA pairserver.com. ns1.pair.com. root.pair.com. 2024020506 3600 300 604800 7200
02/05.10:01:06.404054: PTR? lb._dns-sd._udp.0.129.37.10.in-addr.arpa. :  SOA 10.in-addr.arpa. prisoner.iana.org. hostmaster.root-servers.org. 1 604800 60 604800 604800
02/05.10:01:45.717174: Type65? init.push.apple.com. :  CNAME init.push.apple.com. init.push-apple.com.akadns.net. SOA akadns.net. internal.akadns.net. hostmaster.akamai.com. 1629813934 90000 90000 90000 180
02/05.10:01:45.717302: AAAA? init.push.apple.com. :  AAAA init.push-apple.com.akadns.net. 2620:149:208:430a::4[28],2620:149:208:430e::4[28],2620:149:208:430c::4[28],2620:149:208:430b::4[28],2620:149:208:430d::4[28] CNAME init.push.apple.com. init.push-apple.com.akadns.net.
02/05.10:01:45.717432: A? init.push.apple.com. :  A init.push-apple.com.akadns.net. 17.188.179.2[16],17.188.178.2[16],17.188.178.226[16],17.188.178.34[16],17.188.143.158[16],17.188.143.157[16],17.188.179.34[16],17.188.143.187[16] CNAME init.push.apple.com. init.push-apple.com.akadns.net.
02/05.10:01:45.736437: Type65? init.push-apple.com.akadns.net. :  SOA akadns.net. internal.akadns.net. hostmaster.akamai.com. 1629813934 90000 90000 90000 180
</pre>
<p>A sample invocation of <b>radns(1)</b>. This call reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>inputfile</b> and uses the -q option to suppress DNS transaction reporting. <b>radns(1)</b> caches its DNS server, clients and transaction data in memory, and when finished reading data, resolve queries about the data.</p>
<p>In this example, it reads a days of data and looks up references to a specific DNS query, printing its output as json data.</p>

<pre>% radns -M json -R /usr/local/argus/archive/*/en0/2024/02/05 -qM search:qosient.com.
{ &quot;name&quot;:&quot;qosient.com.&quot;, &quot;ref&quot;:&quot;3&quot;, &quot;stime&quot;:&quot;1707147521&quot;,&quot;ltime&quot;:&quot;1707183149&quot;, &quot;addr&quot;:[ &quot;216.92.14.146&quot; ], &quot;server&quot;:[ &quot;2603:7000:c00:b053:ea9f:80ff:fe85:5cc5&quot; ], &quot;client&quot;:[ &quot;2603:7000:c00:b053:987f:ad32:81c:e70f&quot;, &quot;2603:7000:c00:b053:f9f2:6d70:ff9c:48d7&quot; ] }
</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><b>radns.conf(5),</b> <b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>  <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
