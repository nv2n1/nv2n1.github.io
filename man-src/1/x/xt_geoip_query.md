---
title: "xt_geoip_query(1)"
name: "xt_geoip_query"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xt_geoip_query/"
description: "xt_geoip_query – dump a country database to stdout"
---

<p>xt_geoip_query – dump a country database to stdout</p> <h2>Syntax</h2>
<p><b>xt_geoip_query</b> [<b>-D</b> <i>database_dir</i>] [<b>-4</b>] [<b>-6</b>] <i>cc</i> [ <i>cc</i> ... ]</p> <h2>Description</h2>
<p>xt_geoip_query reads a country's IPv4 or IPv6 databases and dumps them to standard output as a sorted, non-overlapping list of ranges (which is how they are represented in the database), suitable for browsing or further processing.</p>
<dl> 
<dt><b>-D</b> <i>database_dir</i></dt> 
<dd>Specifies the directory into which the files have been put. Defaults to &quot;.&quot;.</dd> 
<dt><b>-4</b></dt> 
<dd>Specifies IPv4 data only.</dd> 
<dt><b>-6</b></dt> 
<dd>Specifies IPv6 data only.</dd> 
<dt><i>cc</i> [ <i>cc</i> ... ]</dt> 
<dd>The ISO 3166 country code names of the desired countries' databases.</dd>
</dl> <h2>Application</h2>
<p>Shell command to dump the list of Swiss IPv6 address ranges:</p>
<p>xt_geoip_query -D /usr/share/xt_geoip -6 ch</p> <h2>See also</h2>
<p>xt_geoip_build(1)</p>
