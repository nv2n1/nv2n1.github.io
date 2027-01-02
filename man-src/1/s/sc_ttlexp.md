---
title: "sc_ttlexp(1)"
name: "sc_ttlexp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_ttlexp/"
description: "sc_ttlexp – dump source addresses from ICMP TTL expired messages in warts files"
---

<p><code>sc_ttlexp</code> – dump source addresses from ICMP TTL expired messages in warts files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_ttlexp</code></td> <td>[<code>-O</code> <var>options</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_ttlexp</code> utility provides a dump of source IP addresses contained trace and tracelb records in warts(5) files.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-</code>?</dt> 
<dd>prints a list of command line options and a synopsis of each.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>allows the behavior of <code>sc_ttlexp</code> to be further tailored. The current choices for this option are: <ul> <li><b>nodst:</b> do not dump source address of a TTL expired message if it matches the destination address probed.</li> <li><b>noreserved:</b> do not dump source address of a TTL expired message if the address is a reserved address.</li> </ul> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Given two warts(5) files named file1.warts and file2.warts, the following dumps all source addresses that sent TTL expired messages:</p>

<p><code>sc_ttlexp file1.warts file2.warts</code></p>
<p>Given a compressed warts file named file3.warts.bz2, the following dumps all source addresses that sent TTL expired messages, skipping those that were only observed in TTL expired messages from the destination probed:</p>

<p><code>bzcat file3.warts.bz2 | sc_ttlexp -O nodst</code></p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_wartsdump(1), sc_warts2json(1),</p>
<p><cite>M. Luckie, Scamper: a Scalable and Extensible Packet Prober for Active Measurement of the Internet, Proc. ACM/SIGCOMM Internet Measurement Conference 2010.</cite></p> <h2>AUTHOR</h2>
<p><code>sc_ttlexp</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
