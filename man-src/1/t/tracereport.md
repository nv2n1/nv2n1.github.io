---
title: "tracereport(1)"
name: "tracereport"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracereport/"
description: "tracereport – produce various reports on a trace (or traceset)"
---

<p>tracereport – produce various reports on a trace (or traceset)</p> <h2>SYNOPSIS</h2>
<p>tracereport [ -f bpf | --filter=bpf ] [ -e | --error ] [ -F | --flow ] [ -m | --misc ] [ -P | --protocol ] [ -p | --port ] [ -T | --tos ] [ -t | --ttl ] [ -O | --tcpoptions ] [ -o | --synoptions ] [ -n | --nlp ] [ -d | --direction ] [ -C | --ecn ] [ -s | --tcpsegment ] inputuri...</p><p>tracereport -H | --help</p><h2>DESCRIPTION</h2>
<p>tracereport can produce a variety of reports on the properties of a trace. The user specifies the reports required using command-line options.</p>
<dl> 
<dt><b>-f</b><i> bpf-filter</i></dt> 
 
<dt><b>--filter</b><i> bpf-filter</i></dt> 
<dd>Only report on packets that match the provided bpf filter. See tcpdump(1) for the syntax of the bpf-filter expression.  </dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--error</b></dt> 
<dd>Produce a report on packet errors (e.g checksum failures, rxerrors)  </dd> 
<dt><b>-F</b></dt> 
 
<dt><b>--flow</b></dt> 
<dd>Produces a report on the number of flows observed in the trace  </dd> 
<dt><b>-m</b></dt> 
 
<dt><b>--misc</b></dt> 
<dd>Provides a report listing the time of the first packet, and the time of the last packet in the trace, the duration, the total number of packets in the trace, and the average number of packets per second.  </dd> 
<dt><b>-P</b></dt> 
 
<dt><b>--protocol</b></dt> 
<dd>Produces a report on which transport layer protocols are observed in the trace  </dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--port</b></dt> 
<dd>Produces a report on which port numbers are observed in the trace  </dd> 
<dt><b>-T</b></dt> 
 
<dt><b>--tos</b></dt> 
<dd>Produces a report on the contents of the IP header's ToS field  </dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--ttl</b></dt> 
<dd>Produces a report on the TTL of packets in the trace  </dd> 
<dt><b>-O</b></dt> 
 
<dt><b>--tcpoptions</b></dt> 
<dd>Produces a report on which TCP options are observed on all packets in the trace  </dd> 
<dt><b>-o</b></dt> 
 
<dt><b>--synoptions</b></dt> 
<dd>Produces a report on which combinations of TCP options are observed on SYN packets in the trace  </dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--nlp</b></dt> 
<dd>Produces a report on the network layer protocols observed in the trace  </dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--direction</b></dt> 
<dd>Produces a report on how much traffic is travelling in each direction  </dd> 
<dt><b>-C</b></dt> 
 
<dt><b>--ecn</b></dt> 
<dd>Produces a report on the usage of the ECN field of the TCP header  </dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--tcpsegment</b></dt> 
<dd>Produces a report on the sizes of TCP segments in the trace  </dd> 
<dt><b>-H</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Provides usage instructions   </dd>
</dl> <h2>LINKS</h2>
<p>More details about tracereport (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracesplit(1), tracesplit_dir(1), tracefilter(1), traceconvert(1), tracestats(1), tracertstats(1), tracereport(1), tracepktdump(1), traceanon(1), tracesummary(1), tracereplay(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;</p>
