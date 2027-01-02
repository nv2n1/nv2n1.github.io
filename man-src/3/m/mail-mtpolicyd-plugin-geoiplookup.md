---
title: "Mail::MtPolicyd::Plugin::GeoIPLookup(3)"
name: "mail-mtpolicyd-plugin-geoiplookup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-geoiplookup/"
description: "Mail::MtPolicyd::Plugin::GeoIPLookup – mtpolicyd plugin for checking geo information of an client_address"
---

<p>Mail::MtPolicyd::Plugin::GeoIPLookup – mtpolicyd plugin for checking geo information of an client_address</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin queries a GeoIP for the country code of the client_address. The plugin is divided in this plugin which does the Lookup and the GeoIPAction plugin which can be used to take actions based on country code.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>database (default: /usr/share/GeoIP/GeoIP.dat)</dt> 
<dd>The path to the geoip country database.</dd>
</dl> <h2>MAXMIND GEOIP COUNTRY DATABASE</h2>
<p>On a debian system you can install the country database with the geoip-database package.</p>
<p>You also download it directly from Maxmind:</p>
<p>http://dev.maxmind.com/geoip/geoip2/geolite2/</p>
<p>(choose &quot;GeoLite2 Country/DB&quot;)</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
