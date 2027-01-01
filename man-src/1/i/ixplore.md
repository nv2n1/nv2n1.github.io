---
title: "ixplore(1)"
name: "ixplore"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ixplore/"
description: "ixplore – A tool that provides insights into IXFRs"
---

<p>ixplore – A tool that provides insights into IXFRs</p> <h2>SYNOPSIS</h2>
<p>ixplore COMMAND COMMAND_OPT...</p><p>ixplore diff ZONE BEFORE AFTER</p><p>ixplore track IP ADDRESS PORT ZONE DIRECTORY</p><h2>DESCRIPTION</h2>
<p><b>ixplore</b> is a tool to work with IXFR (incremental zonetransfers) in two modes (specified by <i>COMMAND</i>): diff or track.</p>
<p>In the 'diff' mode, it will show a <a href="/docs/linux/man/1-diff/">diff</a>(1)-like output between <i>BEFORE</i> and <i>AFTER</i>.</p>
<p>In the 'track' mode, <b>ixplore</b> consumes IXFRs from <i>IP ADDRESS</i> and writes the resulting zonefiles out to <i>DIRECTORY</i>/<i>ZONE</i>-serial. If no initial zonefiles exist, an initial AXFR will be done first. <b>ixplore</b> will then check the SOA serial on <i>IP ADDRESS</i> for <i>ZONE</i> every SOA Refresh seconds and perform an IXFR if the serial has increased.</p>  <h2>DIFF-MODE</h2> <dl> 
<dt><b>ZONE</b></dt> 
<dd>The name of the zone from which the IXFRs are consumed.</dd> 
<dt><b>BEFORE</b></dt> 
<dd>Path to the 'before' zonefile.</dd> 
<dt><b>AFTER</b></dt> 
<dd>Path to the 'after' zonefile.</dd>
</dl><h2>TRACK-MODE</h2> <dl> 
<dt><b>IP ADDRESS</b></dt> 
<dd>The IP address to consume IXFRs from.</dd> 
<dt><b>PORT</b></dt> 
<dd>The port to use on <i>IP ADDRESS</i>.</dd> 
<dt><b>ZONE</b></dt> 
<dd>Name of the zone to track changes of.</dd> 
<dt><b>DIRECTORY</b></dt> 
<dd>Directory where the zonefiles will be stored.</dd>
</dl><h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-diff/">diff</a>(1)</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
