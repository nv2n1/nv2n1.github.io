---
title: "kzonecheck(1)"
name: "kzonecheck"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kzonecheck/"
description: "kzonecheck – Knot DNS zone check tool"
---

<p>kzonecheck – Knot DNS zone check tool</p> <h2>SYNOPSIS</h2>
<pre><code>kzonecheck [options] filename</code></pre><h2>DESCRIPTION</h2>
<p>The utility checks zone file syntax and runs semantic checks on the zone content. The executed checks are the same as the checks run by the Knot DNS server.</p>
<p>Please, refer to the <b>semantic-checks</b> configuration option in <b><a href="/docs/linux/man/5-knot-conf/">knot.conf</a>(5)</b> for the full list of available semantic checks.</p> <h3>Parameters</h3> <dl> 
<dt><b><i>filename</i></b></dt> 
<dd>Path to the zone file to be checked. For reading from <b>stdin</b> use <b>/dev/stdin</b> or just <b>-</b>.</dd>
</dl><h3>Options</h3> <dl> 
<dt><b>-o</b>, <b>--origin</b> <i>origin</i></dt> 
<dd>Zone origin. If not specified, the SOA record owner in the zone file is used and the zone file name (without possible <b>.zone</b> suffix) is considered as the initial zone origin in case the owner isn't FQDN.</dd> 
<dt><b>-d</b>, <b>--dnssec</b> <b>on</b>|<b>off</b></dt> 
<dd>Also check DNSSEC-related records. The default is to decide based on the existence of a RRSIG for SOA.</dd> 
<dt><b>-z</b>, <b>--zonemd</b></dt> 
<dd>Also check the zone hash against a ZONEMD record, which is required to exist.</dd> 
<dt><b>-t</b>, <b>--time</b> <i>time</i></dt> 
<dd>Current time specification. Use UNIX timestamp, YYYYMMDDHHmmSS format, or [+/-]<i>time</i>[unit] format, where unit can be <b>Y</b>, <b>M</b>, <b>D</b>, <b>h</b>, <b>m</b>, or <b>s</b>. Default is current UNIX timestamp.</dd> 
<dt><b>-j</b>, <b>--jobs</b> <i>jobs</i></dt> 
<dd>The number of threads used for DNSSEC validation. Default is all CPU threads available.</dd> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>Print the zone on stdout.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable debug output.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the program help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version. The option <b>-VV</b> makes the program print the compile time configuration summary.</dd>
</dl><h2>EXIT VALUES</h2>
<p>Exit status of 0 means successful operation. Any other exit status indicates an error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-knotd/">knotd</a>(8)</b>, <b><a href="/docs/linux/man/5-knot-conf/">knot.conf</a>(5)</b>.</p> <h2>AUTHOR</h2>
<p>CZ.NIC, z.s.p.o. and contributors &lt;https://www.knot-dns.cz/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) CZ.NIC, z.s.p.o. and contributors</p>
