---

title: "racount(1)"
name: "racount"
section: "1"
letter: "r"
url: "/docs/linux/man/1-racount/"
description: "racount – count things from an argus(8) data file/stream."
---

<p><b>racount</b> - count things from an <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data file/stream.</p> <h2>SYNOPSIS</h2>
<pre><code>racount [-M addr proto] [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Racount</b> reads <b>argus</b> data from an <i>argus-file</i> list, and prints out various counts from the data in the file. Racount supports, by default, a single line output that provide total records and pkt and byte counts, broken down by source and destination.</p>
 <h2>OPTIONS</h2>
<p>Racount, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression. See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for a complete description of <b>ra options</b>.</p>
<p><b>racount</b> specfic options are:</p>

<dl> 
<dt><b>-M</b><i> modes</i></dt> 
<dd>Supported modes are:</dd>
</dl>
 <dl> 
<dt><b>proto</b></dt> 
<dd>Print a count breakdown on protocols seen. <b>racount</b> will report on IP protocols, ether protocols, arp, rarp and unknowwn.  </dd> 
<dt><b>addr</b></dt> 
<dd>Print a summary report of the occurence of the various types of network addresses encountered. The current list of IANA standard network address types include: <br/> IPv4 Unicast ThisNet, Reserved, LoopBack, LinkLocal, TestNet and Private <br/> IPv4 Multicast Local, Internet, AdHoc, Reserved, SdpSap, Nasdaq, DisTrans, SrcSpec, Glop, Admin, OrgLocal and SiteLocal <br/> IPv6 Loopback, LinkLocal, SiteLocal, Global, V4Compat, V4Mapped and Unspecified <br/> IPv6 MulticastNodeLocal, MulticastLinkLocal, MulticastSiteLocal, MulticastOrgLocal and MulticastGlobal  </dd>
</dl> <h2>EXAMPLE INVOCATION</h2>
<p>This example runs <b>racount</b> against a single argus data file, generating the default output.</p>

<pre>% racount -r argus.2012.02.13.17.20.00.out.gz
racount   records     total_pkts     src_pkts       dst_pkts       total_bytes        src_bytes          dst_bytes
    sum   336         21319          9266           12053          16954495           1329172            15625323          
</pre>
<p>This example runs <b>racount</b> against a directory containing argus data, generating a protocol breakdown as well as generating a network address summary.</p>

<pre>% racount -M proto addr -r argus.2012.02.13.17.20.00.out.gz
racount   records     total_pkts     src_pkts       dst_pkts       total_bytes        src_bytes          dst_bytes
    sum   336         21319          9266           12053          16954495           1329172            15625323          
Protocol Summary
    udp   1           28             28             0              14692              14692              0                 
     ip   222         20751          8891           11860          16799531           1238670            15560861          
    udp   103         513            324            189            138274             74068              64206             
    udp   1           1              1              0              422                422                0                 
    arp   7           16             12             4              936                680                256               
Address Summary
  IPv4 Unicast              src 0           dst 40        
  IPv4 Unicast Private      src 6           dst 3         
  IPv6 LinkLocal            src 3           dst 0         
  IPv6 Multicast Link Local src 0           dst 3 </pre>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p> <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ra/">ra</a></b>(1), <b><a href="/docs/linux/man/5-rarc/">rarc</a></b>(5), <b><a href="/docs/linux/man/8-argus/">argus</a></b>(8)</p>
