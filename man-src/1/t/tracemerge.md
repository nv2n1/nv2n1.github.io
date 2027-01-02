---
title: "tracemerge(1)"
name: "tracemerge"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracemerge/"
description: "tracemerge – Merge one (or more) traces together"
---

<p>tracemerge – Merge one (or more) traces together</p> <h2>SYNOPSIS</h2>
<pre><code>tracemerge [ -i [ interfaces_per_input ] | --set-interface [ interfaces_per_input ] ] [ -u | --unique-packets ] [ -z | --compress-level &lt;level&gt; ] [ -Z | --compress-type &lt;method&gt; ] outputuri inputuri...</code></pre><h2>DESCRPTION</h2>
<p>tracemerge merges two or more traces together, keeping packets in order.</p>

<dl> 
<dt><b>-i</b><i>[</i><b>interfaces_per_input</b><i>]</i></dt> 
 
<dt><b>--set-interface</b><i>[interfaces_per_input</i><b>]</b></dt> 
<dd>set the interface (&quot;direction&quot;) for each input to be unique. The optional inputs_per_interface parameter is how many inputs to reserve for each trace, and defaults to 1. Thus if you have two traces with two interfaces (in/out), and interfaces_per_input is set to 2, then tracemerge will have the first interface of the first input will be 0, the second interface of the first input will be 1, the first interface of the second input will be 2, and the second interface of the second input will be 3. <p>Beware that erf only supports 4 interfaces, and pcap only supports 2. Limitations apply based on the input trace format (not the output trace format)</p>  </dd> 
<dt><b>-u</b></dt> 
 
<dt><b>--unique-packets</b></dt> 
<dd>Ignore duplicate packets with identical timestamps.  </dd> 
<dt><b>-z</b><i>level</i></dt> 
 
<dt><b>--compress-level</b><i>level</i></dt> 
<dd>Sets the amount of compression performed on the output file. This value can range from 0 (no compression) to 9 (maximum compression). Higher compression levels require more CPU to compress data. Defaults to 0.  </dd> 
<dt><b>-Z</b><i>method</i></dt> 
 
<dt><b>--compress-type</b><i>method</i></dt> 
<dd>Describes the compression algorithm to be used when writing the output trace. Possible methods are &quot;gzip&quot;, &quot;bzip2&quot;, &quot;lzo&quot;, &quot;xz&quot; and &quot;none&quot;. Defaults to &quot;none&quot;.   </dd>
</dl> <h2>LINKS</h2>
<p>More details about tracemerge (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracesplit(1), tracesplit_dir(1), tracefilter(1), traceconvert(1), tracereport(1), tracertstats(1), tracestats(1), tracepktdump(1), traceanon(1), tracesummary(1), tracereplay(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;</p>
