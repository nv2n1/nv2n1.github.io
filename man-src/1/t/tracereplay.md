---
title: "tracereplay(1)"
name: "tracereplay"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracereplay/"
description: "tracereplay – Replay a trace in trace time from one uri to another"
---

<p>tracereplay – Replay a trace in trace time from one uri to another</p> <h2>SYNOPSIS</h2>
<pre><code>tracereplay [-b | --broadcast] [-s --snaplength [ snaplength] ] [-f | --filter [ filter string ] ] inputuri outputuri</code></pre><h2>DESCRPTION</h2>
<p>tracereplay replays inputuri to outputuri in trace time. Checksums are recomputed on the fly.</p>

<dl> 
<dt><b>-b</b></dt> 
 
<dt><b>--broadcast</b></dt> 
<dd> <p>Change the 802.3 (ethernet) destination address to the broadcast address. This will send the transmitted packets to any hosts on the local network.</p>  </dd> 
<dt><b>-s</b><i>[snaplength]</i></dt> 
 
<dt><b>--snaplength</b><i>[snaplength]</i></dt> 
<dd>Truncate the packets to the length specified. This only makes a difference if the inputuri is a capture device. The value should be &gt; 0. Inappropriate values will be ignored, but a warning will be printed.  </dd> 
<dt><b>-f</b><i>[</i><b>filter</b><i>string</i><b>]</b></dt> 
 
<dt><b>--filter</b><i>[</i><b>filter</b><i>]</i></dt> 
<dd>Apply a filter to the inputuri.  </dd>
</dl> <h2>LINKS</h2>
<p>More details about tracereplay (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracesplit(1), tracesplit_dir(1), tracefilter(1), tracemerge(1), traceconvert(1), tracereport(1), tracertstats(1), tracestats(1), tracepktdump(1), traceanon(1), tracesummary(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Andreas Loef &lt;andreas.lof@cs.waikato.ac.nz&gt;, Yuwei Wang &lt;yww4@cs.waikato.ac.nz&gt;</p>
