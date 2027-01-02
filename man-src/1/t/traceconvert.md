---
title: "traceconvert(1)"
name: "traceconvert"
section: "1"
letter: "t"
url: "/docs/linux/man/1-traceconvert/"
description: "traceconvert – convert a trace from one format to another"
---

<p>traceconvert – convert a trace from one format to another</p> <h2>SYNOPSIS</h2>
<pre><code>traceconvert inputuri outputuri ...</code></pre><h2>DESCRPTION</h2>
<p>traceconvert copies all packets from an inputuri to an output uri converting the trace as necessary.</p>
<p>traceconvert is a shellscript wrapper around tracesplit(1)</p>
 <h2>EXAMPLES</h2>
<pre>traceconvert erf:/traces/bigtrace.gz pcap:- | tcpdump -r - -n</pre>
 <h2>LINKS</h2>
<p>More details about traceconvert (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracesplit(1), tracefilter(1), tracesummary(1), tracereport(1), tracesplit_dir(1), tracestats(1), tracertstats(1), tracepktdump(1), traceanon(1), tracereplay(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;</p>
