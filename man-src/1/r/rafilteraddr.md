---

title: "rafilteraddr(1)"
name: "rafilteraddr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rafilteraddr/"
description: "rafilteraddr – select argus(8) data based on an IANA IP address file."
---

<p><b>rafilteraddr</b> - select <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data based on an IANA IP address file.</p> <h2>SYNOPSIS</h2>
<pre><code>rafilteraddr [-f address.file [ [-v] [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Rafilteraddr</b> reads <b>argus</b> data from an <i>argus-data</i> source, and selects records that include IP addresses specified by the <b>address.spec</b> file. This program provides high performance address matching for any number of addresses.</p>
 <h2>RAFILTERADDR ADDRESS SPECIFICATION</h2>
<p>Rafilteraddr, reads a number of standard IANA IP address file formats that specify IPv4, CIDR and IPV4 prefix addresses. Examples of these file types are provided in ./support/Config.</p>
<p><b><a href="/docs/linux/man/1-rafilteraddr/">rafilteraddr</a>(1)</b> specific options are:</p>
<dl> 
<dt><b>-f &lt;IPv4 address specification&gt;&gt;</b></dt> 
<dd>Specify the list of addresses used for the address filter. This file can be in several IANA based address specification formats, and is the same format as the address labels for <b>ralabel.1</b>.  </dd> 
<dt><b>-v</b></dt> 
<dd>Invert the logic and print flows that don't match any of the addresses.  </dd>
</dl> <h2>INVOCATION</h2>
<p>This invocation reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>argusfile</b> and prints records that match any of the IP addresses in the iana-ipv4-addresses.</p>
<pre> 
   <b>rafilteraddr</b> -r argusfile -f iana-ipv4-addresses -- ip
 </pre>
<p>An example address specification that describes a mix of CIDR addresses, IPv4 address ranges and explicit addresses:</p>
<pre>  192.168.0.0/24
  192.168.1.3-192.168.2.45
  207.237.36.98</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
 <h2>SEE ALSO</h2>
<p><b>ralabel.conf.5,</b> <b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>
 <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
