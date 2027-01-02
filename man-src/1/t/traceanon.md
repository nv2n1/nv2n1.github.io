---
title: "traceanon(1)"
name: "traceanon"
section: "1"
letter: "t"
url: "/docs/linux/man/1-traceanon/"
description: "traceanon – anonymise ip addresses of traces"
---

<p>traceanon – anonymise ip addresses of traces</p> <h2>SYNOPSIS</h2>
<pre><code>traceanon [ -s | --encrypt-source ] [ -d | --encrypt-dest ] [ -p prefix | --prefix=prefix ] [ -c key | --cryptopan=key ] [ -f key-file | --keyfile=file ] [ -z level | --compress-level=level ] [ -Z method | --compress-type=method ] sourceuri desturi</code></pre><h2>DESCRPTION</h2>
<p>traceanon anonymises a trace by replacing IP addresses found in the IP header, and any embedded packets inside an ICMP packet. It also fixes the checksums inside TCP and UDP headers.</p>
<p>Two anonymisation schemes are supported, the first replaces a prefix with another prefix. This can be used for instance to replace a /16 with the equivilent prefix from RFC1918. The other scheme is cryptopan which is a prefix preserving encryption scheme based on AES.</p>
<dl> 
<dt><b>-s</b></dt> 
 
<dt><b>--encrypt-source</b></dt> 
<dd>encrypt only source ip addresses.  </dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--encrypt-dest</b></dt> 
<dd>encrypt only destination ip addresses.  </dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--prefix=prefix</b></dt> 
<dd>substitute the high bits of the IP addresses with the provided prefix.  </dd> 
<dt><b>-c</b></dt> 
 
<dt><b>--cryptopan=key</b></dt> 
<dd>encrypt the IP addresses using the prefix-preserving cryptopan method using the key &quot;key&quot;. The key can be up to 32 bytes long, and will be padded with NULL characters.   </dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--keyfile=file</b></dt> 
<dd>encrypt the IP addresses using the prefix-preserving cryptopan method using the key specified in the file &quot;file&quot;. The key must be 32 bytes long. A suitable method of generating a key is by using the command dd to read from /dev/urandom.   </dd> 
<dt><b>-z</b></dt> 
 
<dt><b>--compress-level=level</b></dt> 
<dd>compress the output trace using a compression level of &quot;level&quot;. Compression level can range from 0 (no compression) through to 9. Higher compression levels require more CPU to compress data. Defaults to no compression.  </dd> 
<dt><b>-Z</b></dt> 
 
<dt><b>--compress-type=method</b></dt> 
<dd>compress the output trace using the compression algorithm &quot;method&quot;. Possible algorithms are &quot;gzip&quot;, &quot;bzip2&quot;, &quot;lzo&quot;, &quot;xz&quot; and &quot;none&quot;. Default is &quot;none&quot;.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>traceanon --cryptopan=&quot;fish go moo, oh yes they do&quot; \
	--encrypt-source \
	--encrypt-dest \
	--compress-level=1 \
	--compress-type=gzip \
	erf:/traces/unenc.gz \
	erf:/traces/enc.gz \</pre>
 <h2>BUGS</h2>
<p>This software should support encrypting based on the direction/interface flag.</p>
<p>IP addresses inside ARP's are not encrypted.</p>
 <h2>LINKS</h2>
<p>More details about traceanon (and libtrace) can be found at http://www.wand.net.nz/trac/libtrace/wiki/UserDocumentation</p>
 <h2>SEE ALSO</h2>
<p>libtrace(3), tracemerge(1), tracefilter(1), traceconvert(1), tracestats(1), tracesummary(1), tracertstats(1), tracesplit(1), tracesplit_dir(1), tracereport(1), tracepktdump(1), tracediff(1), tracereplay(1), traceends(1), tracetopends(1)</p>
 <h2>AUTHORS</h2>
<p>Perry Lorier &lt;perry@cs.waikato.ac.nz&gt;</p>
