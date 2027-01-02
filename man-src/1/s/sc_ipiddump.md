---
title: "sc_ipiddump(1)"
name: "sc_ipiddump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_ipiddump/"
description: "sc_ipiddump – utility to dump IP-ID values embedded in ping, traceroute, and dealias objects in warts files."
---

<p><code>sc_ipiddump</code> – utility to dump IP-ID values embedded in ping, traceroute, and dealias objects in warts files.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_ipiddump</code></td> <td>[<code>-i</code> <var>ips</var>] [<code>-O</code> <var>options</var>] [<code>-U</code> <var>userid</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_ipiddump</code> utility dumps the IP-ID values embedded in IPv4 and IPv6 responses to ping, traceroute, and dealias objects. The output contains the transit and receive timestamps, the source address used by scamper when probing, the interface address which replied, and the IPID value (in hexadecimal). The objects are sorted by transmit time. The supported options to <code>sc_ipiddump</code> are as follows:</p>
<dl> 
<dt><code>-i</code> <var>ip</var></dt> 
<dd>restricts the selection of source addresses to those with the given IP address(es).</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>allows the behavior of <code>sc_ipiddump</code> to be further tailored. The current choice for this option is: <ul> <li><b>notrace:</b> do not parse traceroutes for IPID values.</li> </ul> </dd> 
<dt><code>-U</code> <var>userid</var></dt> 
<dd>restricts the selection of warts objects to those with the given userid(s).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Given an input file foo.warts, the following command dumps IP-ID values found in objects with userid values 3 and 4:</p>

<p><code>sc_ipiddump -U 3,4 foo.warts</code></p>
<p>Given an input file foo.warts.gz, the following command dumps IP-ID values found in responses from IP address 192.0.2.1</p>

<p><code>zcat foo.warts.gz | sc_ipiddump -i 192.0.2.1 -</code></p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_wartsdump(1), sc_warts2text(1), sc_warts2json(1)</p> <h2>AUTHORS</h2>
<p><code>sc_ipiddump</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
