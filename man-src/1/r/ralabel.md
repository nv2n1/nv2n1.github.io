---

title: "ralabel(1)"
name: "ralabel"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ralabel/"
description: "ralabel – inserts fixed form or free form metadata labels into argus(8). ralabel supports a number of strategies for labeling including 1) address based, providing free form metadata, country code, geo data and fully..."
---

<p><b>ralabel</b> - inserts fixed form or free form metadata labels into <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b>. <b>ralabel</b> supports a number of strategies for labeling including 1) address based, providing free form metadata, country code, geo data and fully qualified domain name (FQDN) labeling; 2)port based, providing free form labels using IANA port definitions, and 3) flow filter, providing free form labels based on argus filter specicfications.</p>

 <h2>SYNOPSIS</h2>
<pre><code>ralabel -f address.file [-M addr] [-m mask] [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ralabel</b> reads <b>argus</b> data from an <i>argus-data</i> source, and selects records that include IP addresses specified by the <b>address.spec</b> file. This program provides high performance address matching for any number of addresses.</p>
 <h2>RALABEL ADDRESS SPECIFICATION</h2>
<p>Ralabel, reads a number of standard IANA IP address file formats that specific IPv4 addresses, CIDR addresses and IPV4 prefix address specification. Examples of these file types are provided in ./support/Config.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> label.strategy.specification.file</i></dt> 
<dd>Provide a label specification file.</dd> 
<dt><b>-M</b><i> addr</i></dt> 
<dd>If the label specification is a simple address list, specify this option.</dd> 
<dt><b>-m</b><i> saddr, daddr</i></dt> 
<dd>For IANA address labeling, specify which address should be labeled (default saddr and daddr).  </dd>
</dl> <h2>INVOCATION</h2>
<p>This invocation reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>argusfile</b> and labels records that match any options in the <b>ralabel.conf</b> file.</p>
<pre> 
   <b>ralabel</b> -r argusfile -f ralabel.conf - ip
 </pre>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
 <h2>SEE ALSO</h2>
<p><b>ralabel.conf.5,</b> <b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>
 <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
