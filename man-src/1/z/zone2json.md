---
title: "zone2json(1)"
name: "zone2json"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zone2json/"
description: "zone2json – convert BIND zones to JSON"
---

<p>zone2json – convert BIND zones to JSON</p> <h2>SYNOPSIS</h2>
<pre><code>zone2json {--named-conf=PATH, --zone-file=PATH [--zone-name=NAME]} [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>zone2json</b> parses BIND named.conf files and zonefiles and outputs JSON on standard output, which can then be fed to the PowerDNS API.</p>
<p><b>zone2json</b> understands the BIND master file extension <b>$GENERATE</b> and will also honour <b>$ORIGIN</b> and <b>$TTL</b>.</p>  <h2>INPUT OPTIONS</h2> <dl> 
<dt><b>--named-conf<b>=</b></b><i><b>&lt;PATH&gt;</b></i></dt> 
<dd>Read <i>PATH</i> to get the BIND configuration</dd> 
<dt><b>--zone<b>=</b></b><i><b>&lt;PATH&gt;</b></i></dt> 
<dd>Parse only the zone file at <i>PATH</i> Conflicts with <b>--named-conf</b> parameter.</dd> 
<dt><b>--zone-name<b>=</b></b><i><b>&lt;NAME&gt;</b></i></dt> 
<dd>When parsing a single zone without $ORIGIN statement, set <i>ZONE</i> as the zone name.</dd>
</dl><h2>OTHER OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>List all options</dd> 
<dt><b>--on-error-resume-next</b></dt> 
<dd>Ignore missing zone files during parsing. Dangerous.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Be verbose during conversion.</dd>
</dl><h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pdns_server/">pdns_server</a>(1)</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
