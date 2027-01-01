---
title: "ax25rtd.conf(5)"
name: "ax25rtd-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-ax25rtd-conf/"
description: "ax25rtd.conf – ax25 routing daemon configuration file"
---

<p>ax25rtd.conf – ax25 routing daemon configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ax25/ax25rtd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The file /etc/ax25/ax25rtd.conf is the configuration file for ax25rtd. The parameters of the options shown here are the default values except the ones marked with (example)</p>
<p>ax25-maxroutes	4096</p>
<dl> 
<dt>ip-maxroutes	4096</dt> 
<dd>The maximum size of the three lists / caches. On overflow, ax25rtd will substitute the oldest entry with the new one.</dd> 
<dt>iproute2-table radio</dt> 
<dd> <p>name (&quot;radio&quot;) of the kernel routing table. This is an advanced routing feature. If you do not need it, just leave this setting as is.</p> <p>The current implementation depends on iproute2 (anyone like to code it directly?).</p> <p>If not set or empty, routes are set in the normal, default, manner. Please configure /etc/iproute2/rt_protos with</p> <p> <br/> 44 ax25rtd</p> <p>and /etc/iproute2/rt_tables with</p> <p> <br/> 210 radio</p> <p>where &quot;radio&quot; is the name of the table, (for the configuration example above).</p> <p>This option is disabled by default.</p> </dd> 
<dt>ip-encaps-dev ipax0</dt> 
<dd>This option was for a patched kernel of the 2.2.x series. Multiple interfaces were aggregated to one interface when sending IP frames. This option is disabled by default.</dd> 
<dt>[1k2]</dt> 
<dd>This marks the beginning of per-port definitions. Note that you have to use port names as defined in <a href="/docs/linux/man/5-axports/">axports</a>(5) here, anywhere else you may use the port or the device name.</dd> 
<dt>ax25-learn-routes no</dt> 
<dd>Set this to &quot;yes&quot;, ax25rtd will add the routing information for every heard frame (with complete digipeater path) to the kernel AX.25 routing table. Note that ax25rtd's internal cache will be updated anyway, regardless of this option.</dd> 
<dt>ax25-learn-only-mine no</dt> 
<dd>If you set it to &quot;yes&quot;, only frames that are sent to (1) the interface callsign, (2) any of the listeners on this device, or (3) the callsigns specified by ax25-more-mycalls will be used to update the internal cache and (depending on ax25-learn-routes) the kernel routing table.</dd> 
<dt>ax25-add-path db0ach	(example)</dt> 
<dd>This is useful on DAMA digipeaters. In this case, the DAMA master has to be used for _every_ AX.25 connection, thus ax25rtd will add this digipeater(s) to every target we learn that has no digipeater path (yet). &quot;db0ach&quot; is just an example here.</dd> 
<dt>ax25-more-mycalls dl1bke dl1bke-8	(example)</dt> 
<dd>You can specify more calls as calls here that belong to this interface... &quot;dl1bke&quot; and &quot;dl1bke-8&quot; are examples.</dd> 
<dt>ip-learn-routes no</dt> 
<dd>If set to &quot;yes&quot;, ax25rtd will modify the IP routing table if it receives an IP frame (directed to us). This is dangerous! <p>It should not screw up your routing table, though. Ax25rtd recognizes the netmask of the device and will adjust the route only if it fits the netmask and the old route points to one of the devices ax25rtd knows about (hence an AX.25 device).</p> <p>The problems begin if you have more than one port and a user is able to hear your outgoing traffic on at least two of them. Due to technical reasons ax25rtd adjusts the route _after_ the kernel has sent the reply to the received TCP frame already. This has technical reasons.</p> <p>If the remote does the same both are switching between the two ports.</p> <p>Don't use this feature unless you know what you are doing.</p> <p>It _should_ be safe do enable this on one-port machines, although I strongly recommend to set a network route instead, i.e.:</p> <p>	route add -net 44.0.0.0 scc3</p> <p>Note that ax25rtd's internal cache will be updated anyway, regardless of this option.</p> </dd> 
<dt>irtt &lt;irtt&gt;</dt> 
<dd>If ip-learn-routes is enabled this will assign newly added routes an initial round trip time (IRTT) for TCP. &lt;irtt&gt; is measured in msec, hence <p>	irtt 10000</p> <p>sets the irtt to 10 seconds. A value of 0 disables this feature (default).</p> </dd> 
<dt>ip-adjust-mode no</dt> 
<dd>If you set this option to &quot;yes&quot; ax25rtd will change the IP encapsulation mode according to the last received IP frame. <p>The problem with this option is that the kernel AX.25 sends a received IP frame to the IP layer regardless if it was sent in UI frame encapsulation &quot;mode datagram (dg)&quot; or in I frame encaps, hence in an AX.25 connection, &quot;mode virtual connect (vc)&quot;. The Linux kernel will respond to this frame before ax25rtd can adjust the mode. If the remote does the same... You get the picture.</p> <p>Don't use this feature unless you know what you are doing.</p> </dd> 
<dt>arp-add	no</dt> 
<dd>This option, if set to &quot;yes&quot;, changes the ARP table to the source callsign of the received frame. It should be harmless, just has the the effect that if it is a new entry, the Linux ARP code will send one ARP request before ax25rtd has adjust the ARP table. If there was already an existing ARP entry for this IP route, one IP datagram will be sent to the old address. Not really a problem, I hope.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ax25rtd</b>(8), <b>ax25rtctl</b>(8).</p> <h2>AUTHORS</h2>
<pre>Joerg Reuter &lt;jreuter@poboxes.com&gt;
Klaus Kudielka OE1KIB</pre>
