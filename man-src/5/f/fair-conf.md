---
title: "fair.conf(5)"
name: "fair-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fair-conf/"
description: "fair.conf – configuration file for the carrousel and transponder daemons"
---

<p><code>fair.conf</code> – configuration file for the carrousel and transponder daemons</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><var>Debug</var> (bool, false)</dt> 
<dd>Runs the program in debug mode: it will not detach, it will print status updates very frequently, it will print extra diagnostic messages to stderr.</dd> 
<dt><var>DropPrivs</var> (bool, true)</dt> 
<dd>The program will switch to a different uid/gid after obtaining root-only resources. See also the UserID and GroupID variables.</dd> 
<dt><var>WorkerService</var> (string, smtp) *</dt> 
<dd>This is the service on which the worker nodes offer the service that is being balanced. Typically this is the service of another daemon, e.g. Postfix. The transponder daemon also uses this as the datagram source service for its status updates.</dd> 
<dt><var>BalancerService</var> (string, smtp) *</dt> 
<dd>The stream service on which the carrousel daemon listens for incoming connections. These connections will be put through to one of the worker nodes.</dd> 
<dt><var>TransponderService</var> (string, rlp) *</dt> 
<dd>The carrousel daemon listens on this service for status update datagrams from the transponders. See also the AllowUDP variable.</dd> 
<dt><var>PingInterval</var> (time, 0.1 seconds)</dt> 
<dd>How often the transponder sends an update to each carrousel. So, if two carrousels are configured and the interval is 0.1 seconds, that transponder sends 20 packets every second.</dd> 
<dt><var>PingTimeout</var> (time, 0.5 seconds)</dt> 
<dd>After this period has elapsed without receiving any status update packets from the transponder, this host is considered dead.</dd> 
<dt><var>IdleTimeout</var> (time, 600.0 seconds)</dt> 
<dd>The connection is terminated if neither party has sent something for this many seconds. For SMTP connections this would have to be at least 600.0 seconds, see RFC 2821 section 4.5.3.2.</dd> 
<dt><var>ConnectTimeout</var> (time, 1.0 seconds)</dt> 
<dd>When connecting to a worker node, abort after this many seconds have elapsed and no connection is established.</dd> 
<dt><var>ConnectAttempts</var> (integer, 3)</dt> 
<dd>When putting through a connection fails, the carrousel will attempt to contact other worker nodes. It will give up after this many tries.</dd> 
<dt><var>BenchPeriod</var> (time, 5.0 seconds)</dt> 
<dd>If a connection to a worker node fails it is excluded from new connections for this many seconds.</dd> 
<dt><var>TrailPeriod</var> (time, 60.0 seconds)</dt> 
<dd>When a connection is finished, pretend it lasted this many seconds more for load calculation purposes.</dd> 
<dt><var>Hysteresis</var> (integer, 0)</dt> 
<dd>Add an advantage to the last used worker node so that it gets selected in preference of others.</dd> 
<dt><var>MaxCapacity</var> (integer, 100)</dt> 
<dd>When sending update packets, the capacity of the worker node measured in terms of concurrent connections. This number is adjusted for the current load average before sending it to the carrousel nodes.</dd> 
<dt><var>MaxBurst</var> (integer, 65536)</dt> 
<dd>Ringbuffer size for load balancer nodes.</dd> 
<dt><var>MinBurst</var> (integer, 1450)</dt> 
<dd>If fewer than this many bytes are available in the ring buffer, do not read anything but try to free up space first.</dd> 
<dt><var>LocalTCP</var> (bool, yes)</dt> 
<dd>Only allow connections over the loopback interface. If this option is set to &quot;no&quot;, connections will be accepted on any interface and on any address.</dd> 
<dt><var>AllowUDP</var> (extended regexp, ^)</dt> 
<dd>Only datagram status packets that match this extended regular expression are accepted. All other datagram packets are logged and silently dropped. Once UDP packets are accepted from a certain source, they are never matched against this regexp again.</dd>
</dl> <h2>SEE ALSO</h2>
<p>carrousel(8), transponder(8)</p>
