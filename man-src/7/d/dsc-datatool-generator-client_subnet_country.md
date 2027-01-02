---
title: "dsc-datatool-generator-client_subnet_country(7)"
name: "dsc-datatool-generator-client_subnet_country"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dsc-datatool-generator-client_subnet_country/"
description: "client_subnet_country – Generates country information based on client subnet using Maxmind database."
---

<p>client_subnet_country – Generates country information based on client subnet using Maxmind database.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dsc-datatool</code></td> <td><b>--generator</b> <i>&quot;;client_subnet_country;&lt;options...&gt;&quot;</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This generator looks up country code in a Maxmind database for the subnets in the <i>client_subnet</i> dataset and the dataset <i>client_subnet_country</i> from that.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>path</b>=&lt;directory&gt;</dt> 
<dd>Search for the Maxmind database in the specified <i>directory</i>. This option can be given multiple times to search in multiple directories. <p>Default search paths are: <i>/var/lib/GeoIP</i>, <i>/usr/share/GeoIP</i>, <i>/usr/local/share/GeoIP</i>.</p> </dd> 
<dt><b>filename</b>=filename</dt> 
<dd>The database filename to search for, default to <i>GeoLite2-Country.mmdb</i>.</dd> 
<dt><b>db</b>=/path/to/database.mmdb</dt> 
<dd>Full path to Maxmind database, this option overrides <i>path</i> and <i>filename</i>.</dd> 
<dt><b>nonstrict</b>=&lt;value&gt;</dt> 
<dd>If set (to any value) then a non-strict mode is enabled which will disregard any bad data in the dataset, skipping it completely. Default is strict mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dsc-datatool</b>(1), <b><a href="/docs/linux/man/1-geoipupdate/">geoipupdate</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/tools/dsc</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://github.com/DNS-OARC/dsc-datatool/issues</i></p>
<p>For question and help please use:</p>

<p><i>https://lists.dns-oarc.net/mailman/listinfo/dsc</i></p>
