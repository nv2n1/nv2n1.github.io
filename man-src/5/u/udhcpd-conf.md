---
title: "udhcpd.conf(5)"
name: "udhcpd-conf"
section: "5"
letter: "u"
url: "/docs/linux/man/5-udhcpd-conf/"
description: "udhcpd.conf – udhcp server configuration file"
---

<p>udhcpd.conf – udhcp server configuration file</p> <h2>DESCRIPTION</h2>
<p>The file <i>/etc/udhcpd.conf</i> contains configuration information specific to the udhcp server. It should contain one configuration keyword per line, followed by appropriate configuration information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>start </b><i>ADDRESS</i></dt> 
<dd>The starting address of the IP lease block is <i>ADDRESS</i>. The default is <b>192.168.0.20</b>.</dd> 
<dt><b>end </b><i>ADDRESS</i></dt> 
<dd>The ending address of the IP lease block is <i>ADDRESS</i>. The default is <b>192.168.0.254</b>.</dd> 
<dt><b>interface </b><i>INTERFACE</i></dt> 
<dd>The udhcp server should listen on <i>INTERFACE</i>. The default is <b>eth0</b>.</dd> 
<dt><b>max_leases </b><i>LEASES</i></dt> 
<dd>Offer at most <i>LEASES</i> leases (including those reserved by OFFERs, DECLINEs, and ARP conflicts). The default is <b>254</b>.</dd> 
<dt><b>auto_time </b><i>SECONDS</i></dt> 
<dd>Write the lease information to a file every <i>SECONDS</i> seconds. The default is <b>7200</b>.</dd> 
<dt><b>decline_time </b><i>SECONDS</i></dt> 
<dd>Reserve an IP for <i>SECONDS</i> seconds if a DHCP decline message is received. The default is <b>3600</b>.</dd> 
<dt><b>conflict_time </b><i>SECONDS</i></dt> 
<dd>Reserve an IP for <i>SECONDS</i> seconds if an ARP conflict occurs. The default is <b>3600</b>.</dd> 
<dt><b>offer_time </b><i>SECONDS</i></dt> 
<dd>Reserve an IP for <i>SECONDS</i> seconds if it is offered. The default is <b>60</b>.</dd> 
<dt><b>min_lease </b><i>SECONDS</i></dt> 
<dd>Reserve an IP for the full lease time if the lease to be given is less than <i>SECONDS</i> seconds. The default is <b>60</b>.</dd> 
<dt><b>lease_file </b><i>FILE</i></dt> 
<dd>Write the lease information to <i>FILE</i>. The default is <b>/var/lib/misc/udhcpd.leases</b>.</dd> 
<dt><b>pidfile </b><i>FILE</i></dt> 
<dd>Write the process ID to <i>FILE</i>. The default is <b>/var/run/udhcpd.pid</b>.</dd> 
<dt><b>notify_file </b><i>FILE</i></dt> 
<dd>Execute <i>FILE</i> after the lease information is written. By default, no file is executed.</dd> 
<dt><b>siaddr </b><i>ADDRESS</i></dt> 
<dd>BOOTP specific option. The default is <b>0.0.0.0</b>.</dd> 
<dt><b>sname </b><i>NAME</i></dt> 
<dd>BOOTP specific option. There is no default.</dd> 
<dt><b>boot_file </b><i>FILE</i></dt> 
<dd>BOOTP specific option. There is no default.</dd> 
<dt><b>static_lease </b><i>MACADDRESS IPADDRESS</i></dt> 
<dd>Issue IPADDRESS statically to a requester with MACADDRESS.</dd> 
<dt><b>option </b><i>OPTION</i></dt> 
<dd>DHCP specific option.</dd>
</dl> <dl> 
<dt><b>subnet </b><i>ADDRESS</i></dt> 
 
<dt><b>timezone </b><i>OFFSET</i></dt> 
 
<dt><b>router </b><i>ADDRESS...</i></dt> 
 
<dt><b>timesvr </b><i>ADDRESS...</i></dt> 
 
<dt><b>namesvr </b><i>ADDRESS...</i></dt> 
 
<dt><b>dns </b><i>ADDRESS...</i></dt> 
 
<dt><b>logsvr </b><i>ADDRESS...</i></dt> 
 
<dt><b>cookiesvr </b><i>ADDRESS...</i></dt> 
 
<dt><b>lprsvr </b><i>ADDRESS...</i></dt> 
 
<dt><b>hostname </b><i>HOSTNAME</i></dt> 
 
<dt><b>bootsize </b><i>SIZE</i></dt> 
 
<dt><b>domain </b><i>DOMAIN</i></dt> 
 
<dt><b>swapsvr </b><i>ADDRESS</i></dt> 
 
<dt><b>rootpath </b><i>PATH</i></dt> 
 
<dt><b>ipttl </b><i>TTL</i></dt> 
 
<dt><b>mtu </b><i>MTU</i></dt> 
 
<dt><b>broadcast </b><i>ADDRESS</i></dt> 
 
<dt><b>ntpsrv </b><i>ADDRESS...</i></dt> 
 
<dt><b>wins </b><i>ADDRESS...</i></dt> 
 
<dt><b>requestip </b><i>ADDRESS</i></dt> 
 
<dt><b>lease </b><i>SECONDS</i></dt> 
 
<dt><b>dhcptype </b><i>TYPE</i></dt> 
 
<dt><b>serverid </b><i>ADDRESS</i></dt> 
 
<dt><b>tftp </b><i>FILE</i></dt> 
 
<dt><b>wpad URL</b></dt> 
 
<dt><b>bootfile </b><i>FILE</i></dt> 
<dd>The default for <b>lease</b> is <b>864000</b>. There are no defaults for the other options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>udhcpd</b>(8).</p>
