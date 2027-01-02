---
title: "tracepktdump(1)"
name: "tracepktdump"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracepktdump/"
description: "tracepktdump – output packets in human readable format"
---

<p>tracepktdump – output packets in human readable format</p> <h2>SYNOPSIS</h2>
<pre><code>tracepktdump [ -f exp | --filter=exp ] [ -c num | --count=num ] inputuri ...</code></pre><h2>DESCRPTION</h2>
<p>tracepktdump verbosely outputs packets in a human readable form, suitable for diagnosing packets.</p>
<p>tracepktdump uses the libpacketdump library. There is an example tracepktdump program in the examples directory that shows how to use libpacketdump.</p>

<dl> 
<dt><b>-f</b><i> bpf-filter</i></dt> 
 
<dt><b>--filter</b><i> bpf-filter</i></dt> 
<dd>Output only packets that match the <i>bpf-filter</i> expression. See tcpdump(1) for the syntax of the bpf-filter expression.  </dd> 
<dt><b>-c</b><i> num</i></dt> 
 
<dt><b>--count</b><i> num</i></dt> 
<dd>stop after displaying <i>num</i> packets.  </dd>
</dl> <h2>LINKS</h2>
<p>More details about tracepktdump (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracesplit(1), tracesplit_dir(1), tracefilter(1), tracestats(1), tracesummary(1), traceconvert(1), tracereport(1), tracertstats(1), traceanon(1), tracereplay(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;, Daniel Lawson &lt;dlawson@cs.waikato.ac.nz&gt;</p>
