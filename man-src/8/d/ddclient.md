---
title: "ddclient(8)"
name: "ddclient"
section: "8"
letter: "d"
url: "/docs/linux/man/8-ddclient/"
description: "ddclient – Update IP addresses at dynamic DNS services"
---

<p>ddclient – Update IP addresses at dynamic DNS services</p> <h2>SYNOPSIS</h2>
<p>ddclient {-help}</p><p>ddclient [-daemon interval] [-proxy host] [-server host] [-protocol type] [-file configfile] [-cache cachefile] [-pid pidfile] [-use mechanism] {-if interface | -ip ipaddress | -web {provider | url} | -fw firewall | -cmd command}</p><h2>DESCRIPTION</h2>
<p>A perl based client to update your dynamic IP address at DynDNS.com (or other dynamic DNS services such as Hammernode, Zoneedit or EasyDNS), thus allowing you and others to use a fixed hostname (myhost.dyndns.org) to access your machine. This client supports both the dynamic and (near) static services, MX setting, and alternative host. It caches the address, and only attempts the update if the address actually changes.</p>
<p>For usage information please run <b>ddclient -help</b> until this manpage is finished.</p>
