---
title: "vde_over_ns(1)"
name: "vde_over_ns"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vde_over_ns/"
description: "vde_over_ns – Steganographic cable over NS protocol for Virtual Distributed Ethernet"
---

<p>vde_over_ns – Steganographic cable over NS protocol for Virtual Distributed Ethernet</p> <h2>SYNOPSIS</h2>
<pre><code>vde_over_ns [-D] [-c server_address] [-s vde_plug] [-i ip.to.bi.nd] domain.name</code></pre><h2>DESCRIPTION</h2>
<p>A <b>vde_over_ns</b> allows to connect two remote vde_switches through steganographic NS query/response datagrams. e.g.:</p>
<p><b>dpipe vde_plug /tmp/s1 = vde_over_ns tun.mydomain.vde</b></p>
<p>binds to udp port 53 and listen for incoming steganographic NS queries (server mode). All the traffic to/from stdout/stdin is redirected to the client via ns responses.</p>
<p>creates a wire between two vde_switches (with sockets /tmp/s1 and /tmp/s2 respectively). This cable looses 10% of the packets in each direction.</p>
<p>The same vde_over_dns server can be created using:</p>
<p><b>vde_over_ns -s /tmp/s1 tun.mydomain.vde</b></p>
<p>The syntax is almost identical for the client mode, except that to have a vde_over_ns client connect to that server, the <b> -c </b><i>server</i> option must be specified.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s <i>vdeplug</i></b></dt> 
<dd>If specified, the vde_over_ns will connect to the local vde socket <i>vdeplug</i> instead pf stdin/stdout, using the libvdeplug library.</dd> 
<dt><b>-D</b></dt> 
<dd>Detach console and send the process to background.</dd> 
<dt><b>-b <i>ip.to.bind</i></b></dt> 
<dd>The NS server will bind only to the specified ip, instead of any ip. Only valid in server mode (without -c)</dd> 
<dt><b>-c <i>server_addr</i></b></dt> 
<dd>If specified, client mode is enabled. Vde_over_ns will try to send NS requests to <i>server_addr</i>. If not specified, server mode is enabled by default.  </dd>
</dl> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p>
 <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vdeq</b>(1). <b>dpipe</b>(1). <b>unixterm</b>(1).</p> <h2>AUTHORS</h2>
<p>VDE_OVER_NS is a tool by Daniele Lacamera &lt;root@danielinux.net&gt;</p>
<p>VDE is a project by Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
<p>based on nstx, a steganographic ns client/server software by:</p>
<p>	Florian Heinz &lt;sky@sysv.de&gt;</p>
<p>	Julien Oster &lt;frodo@sysv.de&gt;</p>
