---
title: "saxfr(1)"
name: "saxfr"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saxfr/"
description: "saxfr – Perform AXFRs and show information about it"
---

<p>saxfr – Perform AXFRs and show information about it</p> <h2>SYNOPSIS</h2>
<pre><code>saxfr IPADDRESS PORT ZONE [Options]</code></pre><h2>DESCRIPTION</h2>
<p><b>saxfr</b> does a zone-transfer (AXFR) of <i>ZONE</i> from the nameserver at <i>IPADDRESS</i> on port <i>PORT</i> and displays the transferred zone with NSEC3 information truncated. See below how to show this information.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>showdetails</b></dt> 
<dd>Show all the data in the NSEC3 and DNSKEY RDATA.</dd> 
<dt><b>showflags</b></dt> 
<dd>Show the NSEC3 flags in the RDATA.</dd> 
<dt><b>unhash</b></dt> 
<dd>Unhash the NSEC3 names to the normal names.</dd>
</dl><h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
