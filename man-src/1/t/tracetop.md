---
title: "tracetop(1)"
name: "tracetop"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracetop/"
description: "tracetop – show top flows"
---

<p>tracetop – show top flows</p> <h2>SYNOPSIS</h2>
<pre><code>tracetop [ -f bpf | --filter=bpf] [ -s snaplen | --snaplen=snaplen] [ -p promisc | --promisc=promisc] [ --bits-per-sec ] [ --percent ] [ --wide | -w ] [ -i interval | --interval=interval] [ -h | --help] [ -H | --libtrace-help] inputuri ...</code></pre><h2>DESCRIPTION</h2>
<p>tracetop shows the top 'n' flows every second</p>
<dl> 
<dt><b>-f</b> bpf filter</dt> 
<dd>Count only packets that match tcpdump style bpf filter  </dd> 
<dt><b>-i</b> interval</dt> 
<dd>Wait interval seconds between updates. (default 2).  </dd> 
<dt><b>--wide</b></dt> 
<dd>Expand the display to be able to fit IPv6 addresses. Use this to ensure the formatting lines up in the presence of IPv6 traffic.  </dd> 
<dt><b>--percent</b></dt> 
<dd>Display flow bytes and packets as a percentage of total traffic  </dd> 
<dt><b>--bits-per-second</b></dt> 
<dd>Display flow bandwidth as the number of bits per second.  </dd>
</dl> <h2>LINKS</h2>
<p>More details about tracetop (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracefilter(1), traceconvert(1), tracesplit_dir(1), tracereport(1), tracertstats(1), tracestats(1), tracepktdump(1), traceanon(1), tracesummary(1), tracereplay(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;</p>
