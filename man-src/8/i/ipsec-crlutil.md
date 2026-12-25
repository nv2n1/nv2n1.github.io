---
title: "ipsec-crlutil(8)"
name: "ipsec-crlutil"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-crlutil/"
description: "ipsec-crlutil – Helper to run NSS crlutil on IPsec NSS database"
---

<p>ipsec-crlutil – Helper to run NSS crlutil on IPsec NSS database</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec crlutil</code></pre><h2>DESCRIPTION</h2>
<p><b>ipsec crlutil</b> is a helper that runs NSS's <b>crlutil</b> command against Libreswan's NSS database by adding the option <b>-d </b><b>/var/lib/ipsec/nss</b> to the parameter list. <b>crlutil</b> is a helper to run NSS crlutil on IPsec NSS database with <b>-d /var/lib/ipsec/nss</b> option.</p>
<p>See <b><a href="/docs/linux/man/1-crlutil/">crlutil</a></b>(1) for additional information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-crlutil/">crlutil</a></b>(1), <b>ipsec.conf</b>(5), <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8), <b>ipsec-add</b>(8), <b>ipsec-algparse</b>(8), <b>ipsec-briefconnectionstatus</b>(8), <b>ipsec-briefstatus</b>(8), <b>ipsec-certutil</b>(8), <b>ipsec-checkconfig</b>(8), <b>ipsec-checknflog</b>(8), <b>ipsec-checknss</b>(8), <b>ipsec-connectionstatus</b>(8), <b>ipsec-delete</b>(8), <b>ipsec-down</b>(8), <b>ipsec-ecdsasigkey</b>(8), <b>ipsec-fetchcrls</b>(8), <b>ipsec-fipsstatus</b>(8), <b>ipsec-globalstatus</b>(8), <b>ipsec-import</b>(8), <b>ipsec-initnss</b>(8), <b>ipsec-letsencrypt</b>(8), <b>ipsec-listall</b>(8), <b>ipsec-listcacerts</b>(8), <b>ipsec-listcerts</b>(8), <b>ipsec-listcrls</b>(8), <b>ipsec-listen</b>(8), <b>ipsec-listpubkeys</b>(8), <b>ipsec-modutil</b>(8), <b>ipsec-newhostkey</b>(8), <b>ipsec-ondemand</b>(8), <b>ipsec-pk12util</b>(8), <b>ipsec-pluto</b>(8), <b>ipsec-purgeocsp</b>(8), <b>ipsec-redirect</b>(8), <b>ipsec-replace</b>(8), <b>ipsec-rereadall</b>(8), <b>ipsec-rereadcerts</b>(8), <b>ipsec-rereadsecrets</b>(8), <b>ipsec-restart</b>(8), <b>ipsec-route</b>(8), <b>ipsec-rsasigkey</b>(8), <b>ipsec-setup</b>(8), <b>ipsec-showhostkey</b>(8), <b>ipsec-showroute</b>(8), <b>ipsec-showstates</b>(8), <b>ipsec-shuntstatus</b>(8), <b>ipsec-start</b>(8), <b>ipsec-status</b>(8), <b>ipsec-stop</b>(8), <b>ipsec-trafficstatus</b>(8), <b>ipsec-unroute</b>(8), <b>ipsec-up</b>(8), <b>ipsec-vfychain</b>(8), <b>ipsec-whack</b>(8)</p> <h2>BUGS</h2>
<p>none</p> <h2>AUTHOR</h2>
<p>Tuomo Soini</p>
