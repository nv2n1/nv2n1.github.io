---
title: "ipsec-down(8)"
name: "ipsec-down"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-down/"
description: "ipsec-down – Down all tunnels sharing same IPsec connection."
---

<p>ipsec-down – Down all tunnels sharing same IPsec connection.</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec down connection
    [--ctlsocket /run/pluto/pluto.ctl]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipsec down</b> commands pluto to tear down all connections matching specified <i>connection</i> in internal configuration database. This connection definitions in place so remotes can immediately connect back. If you want tunnel to go permanently down, use <b>ipsec delete</b> instead.</p>
<p>Normally, pluto's route to a destination remains in place when an <b>ipsec down</b> is used to take the connection down (or if connection setup, or later automatic rekeying, fails). This permits establishing a new connection (perhaps using a different specification; the route is altered as necessary) without having a “window” in which packets might go elsewhere based on a more general route. Such a route can be removed using the <b>ipsec unroute</b> operation (and is implicitly removed by <b>ipsec delete</b>).</p> <h2>SEE ALSO</h2>
<p><b>ipsec.conf</b>(5), <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8), <b>ipsec-add</b>(8), <b>ipsec-algparse</b>(8), <b>ipsec-briefconnectionstatus</b>(8), <b>ipsec-briefstatus</b>(8), <b>ipsec-certutil</b>(8), <b>ipsec-checkconfig</b>(8), <b>ipsec-checknflog</b>(8), <b>ipsec-checknss</b>(8), <b>ipsec-connectionstatus</b>(8), <b>ipsec-crlutil</b>(8), <b>ipsec-delete</b>(8), <b>ipsec-ecdsasigkey</b>(8), <b>ipsec-fetchcrls</b>(8), <b>ipsec-fipsstatus</b>(8), <b>ipsec-globalstatus</b>(8), <b>ipsec-import</b>(8), <b>ipsec-initnss</b>(8), <b>ipsec-letsencrypt</b>(8), <b>ipsec-listall</b>(8), <b>ipsec-listcacerts</b>(8), <b>ipsec-listcerts</b>(8), <b>ipsec-listcrls</b>(8), <b>ipsec-listen</b>(8), <b>ipsec-listpubkeys</b>(8), <b>ipsec-modutil</b>(8), <b>ipsec-newhostkey</b>(8), <b>ipsec-ondemand</b>(8), <b>ipsec-pk12util</b>(8), <b>ipsec-pluto</b>(8), <b>ipsec-purgeocsp</b>(8), <b>ipsec-redirect</b>(8), <b>ipsec-replace</b>(8), <b>ipsec-rereadall</b>(8), <b>ipsec-rereadcerts</b>(8), <b>ipsec-rereadsecrets</b>(8), <b>ipsec-restart</b>(8), <b>ipsec-route</b>(8), <b>ipsec-rsasigkey</b>(8), <b>ipsec-setup</b>(8), <b>ipsec-showhostkey</b>(8), <b>ipsec-showroute</b>(8), <b>ipsec-showstates</b>(8), <b>ipsec-shuntstatus</b>(8), <b>ipsec-start</b>(8), <b>ipsec-status</b>(8), <b>ipsec-stop</b>(8), <b>ipsec-trafficstatus</b>(8), <b>ipsec-unroute</b>(8), <b>ipsec-up</b>(8), <b>ipsec-vfychain</b>(8), <b>ipsec-whack</b>(8)</p> <h2>BUGS</h2>
<p>none</p> <h2>AUTHOR</h2>
<p>Tuomo Soini</p>
