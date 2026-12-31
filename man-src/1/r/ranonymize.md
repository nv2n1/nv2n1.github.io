---

title: "ranonymize(1)"
name: "ranonymize"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ranonymize/"
description: "ranonymize – anonymize argus(8) data fields."
---

<p><b>ranonymize</b> - anonymize <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data fields.</p> <h2>SYNOPSIS</h2>
<pre><code>ranonymize [-f anonymize.conf] [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ranonymize</b> reads <b>argus</b> data from an <i>argus-data</i> source, strips out specific fields, and anonymizes the remaining fields in Argus records, including the network addresses, protocol specific port numbers, timestamps, transaction reference numbers, TCP base sequence numbers, IP identifiers, and any record sequence numbers.</p>
<p>Anonymization is controlled through an anonymization configuration file. See <b><a href="/docs/linux/man/5-ranonymize/">ranonymize</a>(5)</b> for a complete description.</p>
 <h2>OPTIONS</h2>
<p>Ranonymize, shares all the same options as <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b>. See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for a complete description of <b>ra options</b>. <b><a href="/docs/linux/man/1-ranonymize/">ranonymize</a>(1)</b> specific options are:</p>

<dl> 
<dt><b>-f</b></dt> 
<dd>anonymization.confile  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/5-ranonymize/">ranonymize</a>(5),</b></p>  <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
