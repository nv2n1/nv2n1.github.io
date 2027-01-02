---
title: "tracertstats(1)"
name: "tracertstats"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracertstats/"
description: "tracertstats – perform simple filter based analysis on a trace"
---

<p>tracertstats – perform simple filter based analysis on a trace</p> <h2>SYNOPSIS</h2>
<p>tracertstats [ -f | --filter bpf ] [ -i | --interval interval ] [ -c | --count count ] [ -o | --output-format csv,txt,png,html ] [ -m | --merge-inputs ] inputuri...</p><p>tracertstats -H|--libtrace-help</p><h2>DESCRPTION</h2>
<p>tracertstats takes a list of bpf expressions and outputs the number of packets and bytes that match that expression every interval seconds, or count packets.</p>
<dl> 
<dt><b>-f</b><i> bpf-filter</i></dt> 
 
<dt><b>--filter</b><i> bpf-filter</i></dt> 
<dd>Add another &quot;bpf filter&quot;  </dd> 
<dt><b>-i</b><i> interval</i></dt> 
 
<dt><b>--interval</b><i> interval</i></dt> 
<dd>Output results every <i>interval</i> seconds.  </dd> 
<dt><b>-c</b><i> count</i></dt> 
 
<dt><b>--count</b><i> count</i></dt> 
<dd>Output results every <i>count</i> packets.  </dd> 
<dt><b>-m</b></dt> 
 
<dt><b>--merge-inputs</b></dt> 
<dd>Treats all inputs as a single input, resulting a single unified output rather than an output for each input. Works best with traces that are consecutive to create a single CSV, for instance.  </dd> 
<dt><b>-o</b><i> format</i></dt> 
 
<dt><b>--output-format</b><i> format</i></dt> 
<dd>Selects the output format.  </dd>
</dl> <dl> 
<dt>txt</dt> 
<dd>Human readable text. This is the default output format which provides output easily understood by a human. This format has the disadvantage that it takes up quite a bit of horizontal space.  </dd> 
<dt>csv</dt> 
<dd>Comma Seperated Values. This is suitable for further analysis in a spreadsheet, or other program.  </dd> 
<dt>png</dt> 
<dd>PNG Graphic. Produces a fairly incomprehensible png graph. This relies on gdc being available at compile time.  </dd> 
<dt>html</dt> 
<dd>This produces output suitable for display to a human in a webbrowser.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>tracertstats --filter 'host sundown' \
	--filter 'port http' \
	--filter 'port ftp or ftp-data' \
	--filter 'port smtp' \
	--filter 'tcp[tcpflags] &amp; tcp-syn!=0' \
	--filter 'not ip' \
	--filter 'ether[0] &amp; 1 == 1' \
	--filter 'icmp[icmptype] == icmp-unreach' \
	--output-format html
	erf:/traces/trace1.gz \
	erf:/traces/trace2.gz </pre>
 <h2>LINKS</h2>
<p>More details about tracertstats (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracesplit(1), tracesplit_dir(1), tracefilter(1), traceconvert(1), tracereport(1), tracepktdump(1), traceanon(1), tracesummary(1), traceconvert(1), tracereplay(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;</p>
