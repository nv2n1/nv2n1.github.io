---
title: "vde_l3(1)"
name: "vde_l3"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vde_l3/"
description: "vde_l3 – Virtual Distributed Ethernet 'Layer 3' Switch."
---

<p>vde_l3 – Virtual Distributed Ethernet 'Layer 3' Switch.</p> <h2>SYNOPSIS</h2>
<pre><code>vde_l3 -v vde_plug:ipaddress/netmask [-v...] [-r target_network/netmask:gateway] [-G default_gw] [-M mgmt_socket]</code></pre><h2>DESCRIPTION</h2>
<p>A <b>vde_l3</b> connects to one or more vde_switches, performing ip forwarding among its virtual interfaces. A new interface is created at startup for each <b>-v</b> option given at command line. Static routes to target networks can be defined using the <b>-r</b> option.</p>
<p><b>vde_l3 -v /var/run/s1.ctl:192.168.0.1/24</b></p>
<p>connects to the vde sock at /var/run/s1.ctl with its virtual interface ve0, having the address 192.168.0.1 and netmask 255.255.255.0.</p>
<p><b>vde_l3 \ </b></p>
<p><b>-v /var/run/s1.ctl:192.168.0.1/24 \ </b></p>
<p><b>-v /var/run/s2.ctl:10.0.0.254/255.255.0.0</b></p>
<p>connects to the two vde socks, with its virtual interfaces ve0 and ve1, having addressess 192.168.1.0 and 10.0.0.254 respectively. Hosts in each network can specify the <b>vde_l3</b> as their gateway to reach the other one.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v<i> vde_plug:ipaddress/netmask</i></b></dt> 
<dd>Creates a virtual network interfaces on the <b>vde_l3</b> box, with address <i>ipaddress</i> and netmask <i>netmask</i>. Please note that the netmask can be specified either in the 'classic' A.B.C.D mode, or just by giving the number of leading bits (f.e., /17 for 255.255.128.0). One can define as many interfaces as she wants.  </dd> 
<dt><b>-r <i>target_network/netmask:gateway</i></b></dt> 
<dd>Specify a static route through <i>gateway</i> to reach hosts in <i>target_network</i> with netmask <i>netmask</i>. One can define as many routes as she wants.  </dd> 
<dt><b>-G <i>default_gw</i></b></dt> 
<dd>Specify a default gateway, to be used whenever no static route is defined for a target host.  </dd> 
<dt><b>-M <i>mgmt_socket</i></b></dt> 
<dd>the unix socket where the parameters (interfaces addresses, routes, etc.) can be checked and changed runtime. <b>unixterm</b>(1) can be used as a remote terminal for wirefilter.   </dd>
</dl> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p>
 <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vdeq</b>(1), <b>unixterm</b>(1), <b>vde_cryptcab</b>(1), <b>wirefilter</b>(1).</p> <h2>AUTHORS</h2>
<p>VDE_L3 is a tool by Daniele Lacamera &lt;root@danielinux.net&gt;</p>
<p>VDE is a project by Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
