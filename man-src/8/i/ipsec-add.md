---
title: "ipsec-add(8)"
name: "ipsec-add"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-add/"
description: "ipsec-add – Add a connection specification to pluto internal database from /etc/ipsec.conf"
---

<p>ipsec-add – Add a connection specification to pluto internal database from /etc/ipsec.conf</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec add [connection | --checkconfig]
    [--dry-run] [--config /etc/ipsec.conf]
    [--ctlsocket /run/pluto/pluto.ctl]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipsec add </b><b></b><i>connection</i><b> </b> adds a connection specification from /etc/ipsec.conf to internal database within pluto, The Libreswan IKE daemon. If there already was connection specification with same connectionname, old tunnels are torn down and new specification replaces old one.</p>
<p>This only adds the connection specification making it possible for remote to connect. To establish the connection you need to use <b>ipsec up </b><b></b><i>connection</i> or to do both <b>add</b> and <b>up</b> with one run you can use <b>ipsec start </b><b></b><i>connection</i>.</p>
<p>Note: you might also need to run <b>ipsec rereadsecrets</b> when your new connection uses pre-shared key (PSK) authentication, <b>authby=secret</b> because secrets keys are only being read at startup.</p>
<p>With <b>ipsec add --checkconfig</b> you can validate your configuration file. This will return 0 if config was valid. Optionally you can add <b>--verbose</b> for more detailed analysis.</p>
<p>With <b>--dry-run</b> the underlying <b>whack</b> or <b>addconn</b> command is displayed but not executed.</p> <h2>SEE ALSO</h2>
<p><b>ipsec.conf</b>(5), <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8), <b>ipsec-algparse</b>(8), <b>ipsec-briefconnectionstatus</b>(8), <b>ipsec-briefstatus</b>(8), <b>ipsec-certutil</b>(8), <b>ipsec-checkconfig</b>(8), <b>ipsec-checknflog</b>(8), <b>ipsec-checknss</b>(8), <b>ipsec-connectionstatus</b>(8), <b>ipsec-crlutil</b>(8), <b>ipsec-delete</b>(8), <b>ipsec-down</b>(8), <b>ipsec-ecdsasigkey</b>(8), <b>ipsec-fetchcrls</b>(8), <b>ipsec-fipsstatus</b>(8), <b>ipsec-globalstatus</b>(8), <b>ipsec-import</b>(8), <b>ipsec-initnss</b>(8), <b>ipsec-letsencrypt</b>(8), <b>ipsec-listall</b>(8), <b>ipsec-listcacerts</b>(8), <b>ipsec-listcerts</b>(8), <b>ipsec-listcrls</b>(8), <b>ipsec-listen</b>(8), <b>ipsec-listpubkeys</b>(8), <b>ipsec-modutil</b>(8), <b>ipsec-newhostkey</b>(8), <b>ipsec-ondemand</b>(8), <b>ipsec-pk12util</b>(8), <b>ipsec-pluto</b>(8), <b>ipsec-purgeocsp</b>(8), <b>ipsec-redirect</b>(8), <b>ipsec-replace</b>(8), <b>ipsec-rereadall</b>(8), <b>ipsec-rereadcerts</b>(8), <b>ipsec-rereadsecrets</b>(8), <b>ipsec-restart</b>(8), <b>ipsec-route</b>(8), <b>ipsec-rsasigkey</b>(8), <b>ipsec-setup</b>(8), <b>ipsec-showhostkey</b>(8), <b>ipsec-showroute</b>(8), <b>ipsec-showstates</b>(8), <b>ipsec-shuntstatus</b>(8), <b>ipsec-start</b>(8), <b>ipsec-status</b>(8), <b>ipsec-stop</b>(8), <b>ipsec-trafficstatus</b>(8), <b>ipsec-unroute</b>(8), <b>ipsec-up</b>(8), <b>ipsec-vfychain</b>(8), <b>ipsec-whack</b>(8)</p> <h2>BUGS</h2>
<p>none</p> <h2>AUTHOR</h2>
<p>Tuomo Soini</p>
