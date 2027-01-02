---
title: "tracetopends(1)"
name: "tracetopends"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracetopends/"
description: "tracetopends – reports the endpoints that are responsible for the most traffic in a trace"
---

<p>tracetopends – reports the endpoints that are responsible for the most traffic in a trace</p> <h2>SYNOPSIS</h2>
<pre><code>tracetopends [ -f bpf ] [ -A addrtype ] [ -s ] [ -d ] [ -b ] [ -a ] [ -p ] [ -n topcount ] inputuri [inputuri ...]</code></pre><h2>DESCRIPTION</h2>
<p>tracetopends reports the number of bytes and packets sent and received by the busiest endpoints observed in the input trace(s).</p>

<dl> 
<dt><b>-f</b> bpf filter</dt> 
<dd>Output only packets that match tcpdump style bpf filter.  </dd> 
<dt><b>-n</b> top count</dt> 
<dd>Report the top N endpoints (defaults to 10).  </dd> 
<dt><b>-A</b> address type</dt> 
<dd>Specifies how an endpoint should be defined. Suitable options are &quot;mac&quot;, &quot;v4&quot; and &quot;v6&quot; which will report endpoint stats for each observed MAC address, IPv4 address and IPv6 address respectively.  </dd> 
<dt><b>-s</b></dt> 
<dd>Sort endpoints based on the amount of outgoing traffic (will cancel any previous -d option. This is on by default.  </dd> 
<dt><b>-d</b></dt> 
<dd>Sort endpoints based on the amount of incoming traffic (will cancel any previous -s option.  </dd> 
<dt><b>-b</b></dt> 
<dd>Sort endpoints based on the amount of IP traffic (will cancel any previous -a or -p options. This is on by default.  </dd> 
<dt><b>-a</b></dt> 
<dd>Sort endpoints based on the amount of application layer traffic (will cancel any previous -b or -p options.  </dd> 
<dt><b>-p</b></dt> 
<dd>Sort endpoints based on the amount of packets (will cancel any previous -b or -a options.  </dd>
</dl> <h2>OUTPUT</h2>
<p>Output is written to stdout in columns separated by blank space.</p>
<p>The columns are (in order): <br/> * Endpoint address <br/> * Time last observed <br/> * Packets originating from the endpoint <br/> * Bytes originating from the endpoint (IP header onwards) <br/> * Payload originating from the endpoint (post transport header) <br/> * Packets sent to the endpoint <br/> * Bytes sent to the endpoint (IP header onwards) <br/> * Payload sent to the endpoint (post transport header)</p>
 <h2>EXAMPLES</h2>
<p>Find the IPv4 addresses that are sending the most traffic.</p>
<pre>tracetopends -A v4 -b -s erf:trace.erf.gz</pre>
 <h2>LINKS</h2>
<p>More details about tracetopends (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracefilter(1), traceconvert(1), tracesplit_dir(1), tracereport(1), tracertstats(1), tracestats(1), tracepktdump(1), traceanon(1), tracesummary(1), tracereplay(1), tracediff(1), traceends(1)</p>
 <h2>AUTHORS</h2>
<p>Shane Alcock &lt;salcock@cs.waikato.ac.nz&gt;</p>
