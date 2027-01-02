---
title: "ladvdc(8)"
name: "ladvdc"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ladvdc/"
description: "ladvdc – display link layer advertisements"
---

<p>ladvdc – display link layer advertisements</p> <h2>SYNOPSIS</h2>
<pre><code>ladvdc [ INTERFACE ] [ INTERFACE ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ladvdc</b> displays link layer advertisements received by <b>ladvd</b>(8) running in receive mode (via -a or -z). Optionally a list of protocols and/or interfaces can be supplied to limit the amount of information displayed. Only users in the ladvd group are allowed to connect to the daemon.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-b</dt> 
<dd>Print output in a format suitable for inclusion in shell scripts.</dd> 
<dt>-d</dt> 
<dd>Dump pcap-compatible packets to stdout which can be piped to tcpdump (via &quot;| tcpdump -r -&quot;) or redirected to a file for further analysis.</dd> 
<dt>-f</dt> 
<dd>Print a full decode of each advertisement (not implemented).</dd> 
<dt>-h</dt> 
<dd>Print usage instructions.</dd> 
<dt>-o</dt> 
<dd>Only print the first advertisement.</dd> 
<dt>-p http://domain.tld/script</dt> 
<dd>Post decoded packets to the supplied url.</dd> 
<dt>-v</dt> 
<dd>Increase logging verbosity.</dd> 
<dt>-L</dt> 
<dd>Parse LLDP (Link Layer Discovery Protocol).</dd> 
<dt>-C</dt> 
<dd>Parse CDP (Cisco Discovery Protocol).</dd> 
<dt>-E</dt> 
<dd>Parse EDP (Extreme Discovery Protocol).</dd> 
<dt>-F</dt> 
<dd>Parse FDP (Foundry Discovery Protocol).</dd> 
<dt>-N</dt> 
<dd>Parse NDP (Nortel Discovery Protocol) formerly called SynOptics Network Management Protocol (SONMP).</dd>
</dl> <h2>AUTHOR</h2>
<p>Sten Spans &lt;sten@blinkenlights.nl&gt;</p>
