---
title: "tracefilter(1)"
name: "tracefilter"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracefilter/"
description: "tracefilter – apply a bpf filter to a trace"
---

<p>tracefilter – apply a bpf filter to a trace</p> <h2>SYNOPSIS</h2>
<pre><code>tracefilter inputuri bpf outputuri ...</code></pre><h2>DESCRPTION</h2>
<p>tracefilter copies all packets that match a bpf expression to an output file.</p>
<p>tracefilter is a shellscript wrapper around tracesplit(1)</p>
 <h2>LINKS</h2>
<p>More details about tracefilter (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracesplit(1), tracesplit_dir(1), traceconvert(1), tracereport(1), tracestats(1), tracertstats(1), tracepktdump(1), traceanon(1), tracesummary(1), tracereplay(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;</p>
