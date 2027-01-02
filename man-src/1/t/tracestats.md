---
title: "tracestats(1)"
name: "tracestats"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracestats/"
description: "tracestats – perform simple analysis on a trace"
---

<p>tracestats – perform simple analysis on a trace</p> <h2>SYNOPSIS</h2>
<pre><code>tracestats [ -f | --filter bpf ]... inputuri...</code></pre><h2>DESCRPTION</h2>
<p>tracestats reads one or more traces and outputs summaries for each trace of how many packets/bytes match each bpf filter, as well as totals. If instead of doing this for the entire trace, but to do it for portions then use tracertstats(1) instead.</p>
<dl> 
<dt><b>-f</b><i> bpf-filter</i></dt> 
 
<dt><b>--filter</b><i> bpf-filter</i></dt> 
<dd>Add another bpf filter  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>tracestats --filter 'host sundown' \
	--filter 'port http' \
	--filter 'port ftp or ftp-data' \
	--filter 'port smtp' \
	--filter 'tcp[tcpflags] &amp; tcp-syn!=0' \
	--filter 'not ip' \
	--filter 'ether[0] &amp; 1 == 1' \
	--filter 'icmp[icmptype] == icmp-unreach' \
	erf:/traces/trace1.gz \
	erf:/traces/trace2.gz \</pre>
 <h2>LINKS</h2>
<p>More details about tracestats (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracefilter(1), traceconvert(1), tracesplit(1), tracesplit_dir(1), tracereport(1), tracertstats(1), tracepktdump(1), traceanon(1), tracesummary(1), tracereplay(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;</p>
