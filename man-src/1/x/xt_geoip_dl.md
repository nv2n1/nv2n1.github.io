---
title: "xt_geoip_dl(1)"
name: "xt_geoip_dl"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xt_geoip_dl/"
description: "xt_geoip_dl – download GeoIP database files"
---

<p>xt_geoip_dl – download GeoIP database files</p> <h2>Syntax</h2>
<p><i>/usr/libexec/xt_geoip/</i><b>xt_geoip_dl</b></p> <h2>Description</h2>
<p>Downloads the DB-IP Country Lite databases for IPv4 and IPv6 and unpacks them to the current directory. The alternate <b>xt_geoip_dl_maxmind</b> script can be used for MaxMind formatted CSV databases.</p>
<p>Since the script is usually installed to the libexec directory of the xtables-addons package and this is outside $PATH (on purpose), invoking the script requires it to be called with a path.</p> <h2>Options</h2>
<p>None.</p> <h2>See also</h2>
<p>xt_geoip_build(1)</p>
