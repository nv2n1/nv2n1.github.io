---
title: "tracesplit_dir(1)"
name: "tracesplit_dir"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracesplit_dir/"
description: "tracesplit_dir – split traces into two directions"
---

<p>tracesplit_dir – split traces into two directions</p> <h2>SYNOPSIS</h2>
<pre><code>tracesplit_dir inputuri outputuri_incoming outputuri_outgoing</code></pre><h2>DESCRIPTION</h2>
<p>tracesplit_dir splits one trace into two tracefiles, one for each direction.</p>
 <h2>EXAMPLES</h2>
<pre>tracesplit_dir erf:/traces/bigtrace.gz erf:in.gz erf:out.gz</pre>
 <h2>LINKS</h2>
<p>More details about tracesplit_dir (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracefilter(1), traceconvert(1), tracesplit(1), tracereport(1), tracertstats(1), tracestats(1), tracepktdump(1), traceanon(1), tracesummary(1), tracereplay(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;</p>
