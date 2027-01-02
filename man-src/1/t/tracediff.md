---
title: "tracediff(1)"
name: "tracediff"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracediff/"
description: "tracediff – find and print differences between two traces"
---

<p>tracediff – find and print differences between two traces</p> <h2>SYNOPSIS</h2>
<pre><code>tracediff [ -m maxdiff ] firsturi seconduri</code></pre><h2>DESCRIPTION</h2>
<p>tracediff compares two trace files and prints the details of packets that differ to standard output. This is useful for finding packets that are present in one trace but not another or for finding conversion or snapping errors.</p>

<dl> 
<dt><b>-m</b> maxdiff</dt> 
<dd>stop processing after displaying 'maxdiff' differences  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>tracediff -m 10 erf:/traces/orig.erf.gz pcapfile:/traces/convert.pcap.gz</pre>
 <h2>BUGS</h2>
<p>Not exactly a bug, but the contents of the framing headers (i.e. the PCAP or ERF encapsulation) are not compared.</p>
 <h2>LINKS</h2>
<p>More details about tracediff (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracefilter(1), traceconvert(1), tracestats(1), tracesummary(1), tracertstats(1), tracesplit(1), tracesplit_dir(1), tracereport(1), tracepktdump(1), traceanon(1), tracereplay(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Shane Alcock &lt;salcock@cs.waikato.ac.nz&gt;</p>
