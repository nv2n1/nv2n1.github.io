---
title: "ipsec-ondemand(8)"
name: "ipsec-ondemand"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-ondemand/"
description: "ipsec-ondemand – Add and route a connection"
---

<p>ipsec-ondemand – Add and route a connection</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec ondemand connection
    [--config /etc/ipsec.conf]
    [--ctlsocket /run/pluto/pluto.ctl] [--dry-run]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipsec ondemand</b> is equivalent to running <b>ipsec add </b><b></b><i>connection</i><b> </b> followed by <b>ipsec route </b><b></b><i>connection</i><b> </b>, having the same effect as the connection configuration option <b>auto=route</b> or <b>auto=ondemand</b>. This sets up connection to be <b>on demand</b>, causing connection to establish only when triggered by outbound traffic.</p>
<p>Note: you might also need to run <b>ipsec rereadsecrets</b> when your new connection uses pre-shared key (PSK) authentication, <b>authby=secret</b> because secrets keys are only being read at startup.</p>
<p>With <b>--dry-run</b> the underlying <b>whack</b> or <b>addconn</b> command is displayed but not executed.</p> <h2>SEE ALSO</h2>
<p><b>ipsec.conf</b>(5), <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8), <b>ipsec-add</b>(8), <b>ipsec-algparse</b>(8), <b>ipsec-briefconnectionstatus</b>(8), <b>ipsec-briefstatus</b>(8), <b>ipsec-certutil</b>(8), <b>ipsec-checkconfig</b>(8), <b>ipsec-checknflog</b>(8), <b>ipsec-checknss</b>(8), <b>ipsec-connectionstatus</b>(8), <b>ipsec-crlutil</b>(8), <b>ipsec-delete</b>(8), <b>ipsec-down</b>(8), <b>ipsec-ecdsasigkey</b>(8), <b>ipsec-fetchcrls</b>(8), <b>ipsec-fipsstatus</b>(8), <b>ipsec-globalstatus</b>(8), <b>ipsec-import</b>(8), <b>ipsec-initnss</b>(8), <b>ipsec-letsencrypt</b>(8), <b>ipsec-listall</b>(8), <b>ipsec-listcacerts</b>(8), <b>ipsec-listcerts</b>(8), <b>ipsec-listcrls</b>(8), <b>ipsec-listen</b>(8), <b>ipsec-listpubkeys</b>(8), <b>ipsec-modutil</b>(8), <b>ipsec-newhostkey</b>(8), <b>ipsec-pk12util</b>(8), <b>ipsec-pluto</b>(8), <b>ipsec-purgeocsp</b>(8), <b>ipsec-redirect</b>(8), <b>ipsec-replace</b>(8), <b>ipsec-rereadall</b>(8), <b>ipsec-rereadcerts</b>(8), <b>ipsec-rereadsecrets</b>(8), <b>ipsec-restart</b>(8), <b>ipsec-route</b>(8), <b>ipsec-rsasigkey</b>(8), <b>ipsec-setup</b>(8), <b>ipsec-showhostkey</b>(8), <b>ipsec-showroute</b>(8), <b>ipsec-showstates</b>(8), <b>ipsec-shuntstatus</b>(8), <b>ipsec-start</b>(8), <b>ipsec-status</b>(8), <b>ipsec-stop</b>(8), <b>ipsec-trafficstatus</b>(8), <b>ipsec-unroute</b>(8), <b>ipsec-up</b>(8), <b>ipsec-vfychain</b>(8), <b>ipsec-whack</b>(8)</p> <h2>BUGS</h2>
<p>none</p> <h2>AUTHOR</h2>
<p>Tuomo Soini</p>
