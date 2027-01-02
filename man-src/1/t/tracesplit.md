---
title: "tracesplit(1)"
name: "tracesplit"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tracesplit/"
description: "tracesplit – split traces"
---

<p>tracesplit – split traces</p> <h2>SYNOPSIS</h2>
<pre><code>tracesplit [ -f bpf | --filter=bpf] [ -c count | --count=count] [ -b bytes | --bytes=bytes] [ -i seconds | --seconds=seconds] [ -s unixtime | --starttime=unixtime] [ -e unixtime | --endtime=unixtime] [ -m maxfiles | --maxfiles=maxfiles] [ -S snaplen | --snaplen=snaplen] [ -z level | --compress-level=level] [ -Z method | --compress-type=method] inputuri [inputuri ...] outputuri</code></pre><h2>DESCRIPTION</h2>
<p>tracesplit splits the given input traces into multiple tracefiles</p>
<dl> 
<dt><b>-f</b> bpf filter</dt> 
<dd>output only packets that match tcpdump style bpf filter  </dd> 
<dt><b>-c</b> count</dt> 
<dd>output count packets per output file. The output file will be named after the basename given in the outputuri with the packet number of the first packet in this file.  </dd> 
<dt><b>-b</b> bytes</dt> 
<dd>output bytes bytes per file  </dd> 
<dt><b>-i</b> seconds</dt> 
<dd>start a new tracefile after &quot;seconds&quot; seconds  </dd> 
<dt><b>-s</b> unixtime</dt> 
<dd>don't output any packets before unixtime  </dd> 
<dt><b>-e</b> unixtime</dt> 
<dd>don't output any packets after unixtime  </dd> 
<dt><b>-m</b> maxfiles</dt> 
<dd>do not create more than &quot;maxfiles&quot; trace files  </dd> 
<dt><b>-S</b> snaplen</dt> 
<dd>Truncate packets to &quot;snaplen&quot; bytes long. The default is collect the entire packet.  </dd> 
<dt><b>-z</b> level</dt> 
<dd>Compress the data using the specified compression level, ranging from 0 to 9. Higher compression levels tend to result in better compression but require more processing power to compress.  </dd> 
<dt><b>-Z</b> compression-method</dt> 
<dd>Compress the data using the specified compression algorithm. Accepted methods are &quot;gzip&quot;, &quot;bzip2&quot;, &quot;lzo&quot;, &quot;xz&quot; or &quot;none&quot;. Default value is none unless a compression level is specified, in which case gzip will be used.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>create a 1MB erf trace of port 80 traffic.</p>
<pre>tracesplit -z 1 -Z gzip -f 'port 80' -b $[ 1024 * 1024 ] 
erf:/traces/bigtrace.gz erf:/traces/port80.gz </pre>
 <h2>LINKS</h2>
<p>More details about tracesplit (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracefilter(1), traceconvert(1), tracesplit_dir(1), tracereport(1), tracertstats(1), tracestats(1), tracepktdump(1), traceanon(1), tracesummary(1), tracereplay(1), tracediff(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;</p>
