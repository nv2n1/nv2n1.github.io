---
title: "ip-ntable(8)"
name: "ip-ntable"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-ntable/"
description: "ip-ntable – neighbour table configuration"
---

<p>ip-ntable – neighbour table configuration</p> <h2>SYNOPSIS</h2>
<p>ip [ OPTIONS ] ntable { COMMAND | help }</p><p>ip ntable change name NAME [ dev DEV ] [ thresh1 VAL ] [ thresh2 VAL ] [ thresh3 VAL ] [ gc_int MSEC ] [ base_reachable MSEC ] [ retrans MSEC ] [ gc_stale MSEC ] [ delay_probe MSEC ] [ queue LEN ] [ app_probes VAL ] [ ucast_probes VAL ] [ mcast_probes VAL ] [ mcast_reprobes VAL ] [ anycast_delay MSEC ] [ proxy_delay MSEC ] [ proxy_queue LEN ] [ locktime MSEC ]</p><p>ip ntable show [ dev DEV ] [ name NAME ]</p><h2>DESCRIPTION</h2>
<p><i>ip ntable</i> controls the parameters for the neighbour tables.</p>
 <h3>ip ntable show - list the ip neighbour tables</h3>
<p>This commands displays neighbour table parameters and statistics.</p>

<dl> 
<dt><b>dev</b><i> DEV</i></dt> 
<dd>only list the table attached to this device.  </dd> 
<dt><b>name</b><i> NAME</i></dt> 
<dd>only lists the table with the given name.  </dd>
</dl> <h3>ip ntable change - modify table parameter</h3>
<p>This command allows modifying table parameters such as timers and queue lengths.</p>
<dl> 
<dt><b>name</b><i> NAME</i></dt> 
<dd>the name of the table to modify.  </dd> 
<dt><b>dev</b><i> DEV</i></dt> 
<dd>the name of the device to modify the table values.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>ip ntable show dev eth0</p>
<p>Shows the neighbour table (IPv4 ARP and IPv6 ndisc) parameters on device eth0.</p>
<p>ip ntable change name arp_cache queue 8 dev eth0</p>
<p>Changes the number of packets queued while address is being resolved from the default value (3) to 8 packets.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Manpage by Stephen Hemminger</p>
