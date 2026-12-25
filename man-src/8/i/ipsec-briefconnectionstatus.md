---
title: "ipsec-briefconnectionstatus(8)"
name: "ipsec-briefconnectionstatus"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-briefconnectionstatus/"
description: "ipsec-briefconnectionstatus – Get brief connection status from IPsec service"
---

<p>ipsec-briefconnectionstatus – Get brief connection status from IPsec service</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec briefconnectionstatus [connection]
    [--ctlsocket /run/pluto/pluto.ctl]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipsec briefconnectionstatus</b> list brief connection status from the pluto daemon for all connections or optionally specified <i>connection</i>. Displays one line per connection showing client and host IPs, bytes, connection name, and reqid. Get complete connection status with <b>ipsec connectionstatus</b>.</p> <h2>SEE ALSO</h2>
<p><b>ipsec.conf</b>(5), <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8), <b>ipsec-add</b>(8), <b>ipsec-algparse</b>(8), <b>ipsec-briefstatus</b>(8), <b>ipsec-certutil</b>(8), <b>ipsec-checkconfig</b>(8), <b>ipsec-checknflog</b>(8), <b>ipsec-checknss</b>(8), <b>ipsec-connectionstatus</b>(8), <b>ipsec-crlutil</b>(8), <b>ipsec-delete</b>(8), <b>ipsec-down</b>(8), <b>ipsec-ecdsasigkey</b>(8), <b>ipsec-fetchcrls</b>(8), <b>ipsec-fipsstatus</b>(8), <b>ipsec-globalstatus</b>(8), <b>ipsec-import</b>(8), <b>ipsec-initnss</b>(8), <b>ipsec-letsencrypt</b>(8), <b>ipsec-listall</b>(8), <b>ipsec-listcacerts</b>(8), <b>ipsec-listcerts</b>(8), <b>ipsec-listcrls</b>(8), <b>ipsec-listen</b>(8), <b>ipsec-listpubkeys</b>(8), <b>ipsec-modutil</b>(8), <b>ipsec-newhostkey</b>(8), <b>ipsec-ondemand</b>(8), <b>ipsec-pk12util</b>(8), <b>ipsec-pluto</b>(8), <b>ipsec-purgeocsp</b>(8), <b>ipsec-redirect</b>(8), <b>ipsec-replace</b>(8), <b>ipsec-rereadall</b>(8), <b>ipsec-rereadcerts</b>(8), <b>ipsec-rereadsecrets</b>(8), <b>ipsec-restart</b>(8), <b>ipsec-route</b>(8), <b>ipsec-rsasigkey</b>(8), <b>ipsec-setup</b>(8), <b>ipsec-showhostkey</b>(8), <b>ipsec-showroute</b>(8), <b>ipsec-showstates</b>(8), <b>ipsec-shuntstatus</b>(8), <b>ipsec-start</b>(8), <b>ipsec-status</b>(8), <b>ipsec-stop</b>(8), <b>ipsec-trafficstatus</b>(8), <b>ipsec-unroute</b>(8), <b>ipsec-up</b>(8), <b>ipsec-vfychain</b>(8), <b>ipsec-whack</b>(8)</p> <h2>BUGS</h2>
<p>none</p> <h2>AUTHOR</h2>
<p>Brady Johnson</p>
