---
title: "traceends(1)"
name: "traceends"
section: "1"
letter: "t"
url: "/docs/linux/man/1-traceends/"
description: "traceends – summarise traffic done by every endpoint observed in a trace"
---

<p>traceends – summarise traffic done by every endpoint observed in a trace</p> <h2>SYNOPSIS</h2>
<p>tracetopends [ -f bpf | --filter=bpf] [ -a addrtype | --address=addrtype] [ -H | --help]</p><p>inputuri [inputuri ...]</p><h2>DESCRIPTION</h2>
<p>traceends reports the number of bytes and packets sent and received by each endpoint observed in the input trace(s). Usually, you don't want to run this program directly -- see <b>tracetopends</b> instead.</p>

<dl> 
<dt><b>-f</b> bpf filter</dt> 
<dd>output only packets that match tcpdump style bpf filter  </dd> 
<dt><b>-A</b> address type</dt> 
<dd>Specifies how an endpoint should be defined. Suitable options are &quot;mac&quot;, &quot;v4&quot; and &quot;v6&quot; which will report endpoint stats for each observed MAC address, IPv4 address and IPv6 address respectively.  </dd>
</dl> <h2>OUTPUT</h2>
<p>Output is written to stdout in columns separated by blank space.</p>
<p>The columns are (in order): <br/> * Endpoint address <br/> * Time last observed <br/> * Packets originating from the endpoint <br/> * Bytes originating from the endpoint (IP header onwards) <br/> * Payload originating from the endpoint (post transport header) <br/> * Packets sent to the endpoint <br/> * Bytes sent to the endpoint (IP header onwards) <br/> * Payload sent to the endpoint (post transport header)</p>
 <h2>EXAMPLES</h2>
<p>Get stats for each individual MAC address in a trace:</p>
<pre>traceends -a mac erf:trace.erf.gz</pre>
 <h2>LINKS</h2>
<p>More details about traceends (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracefilter(1), traceconvert(1), tracesplit_dir(1), tracereport(1), tracertstats(1), tracestats(1), tracepktdump(1), traceanon(1), tracesummary(1), tracereplay(1), tracediff(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Shane Alcock &lt;salcock@cs.waikato.ac.nz&gt;</p>
