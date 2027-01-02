---
title: "vde_pcapplug(1)"
name: "vde_pcapplug"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vde_pcapplug/"
description: "vde_pcapplug – Virtual Distributed Ethernet libpcap cable"
---

<p>vde_pcapplug – Virtual Distributed Ethernet libpcap cable</p> <h2>SYNOPSIS</h2>
<pre><code>vde_pcapplug [OPTION]... interface</code></pre><h2>DESCRIPTION</h2>
<p><b>vde_pcapplug</b> is a plug to be connected into a VDE switch. All the data that is catched by the plug is injected into <i>interface</i> and everything from that interface is sent in the switch.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--port</b>=<i>portnum</i></dt> 
<dd>It is possible to decide which port of the switch to use. When this option is not specified the switch assigns the first available unused port (if any). It is possible to connect several cables in the same switch port: in this way all this cables work concurrently. It means that packet can result as duplicate but no ARP table loops are generated. Is useful when vde is used for mobility. Several physical interfaces can be used at a time during handoffs to prevent hichups in connectivity.</dd> 
<dt><b>-g</b>, <b>--group</b>=<i>group</i></dt> 
<dd>group ownership of the communication socket. For security when more want to share a switch it is better to use a unix group to own the comm sockets so that the network traffic cannot be sniffed.</dd> 
<dt><b>-m</b>, <b>--mod</b>=<i>octal-mode</i></dt> 
<dd>octal chmod like permissions for the comm sockets</dd> 
<dt><b>-s</b>, <b>--sock</b>=<i>socket</i></dt> 
<dd>specify the UNIX socket to be used by local programs for joining the VDE. The default value is &quot;/tmp/vde.ctl&quot;.</dd> 
<dt><b>-d</b>, <b>--daemon</b></dt> 
<dd>start vde_plug2tap as a background process</dd> 
<dt><b>-P</b>, <b>--pidfile</b>=<i>pidfile</i></dt> 
<dd>put the process ID of vde_plug2tap in <i>pidfile</i>. Can be used with <b>--daemon</b> to store the PID for future killing.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show a brief help  </dd>
</dl> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p>
 <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vde_plug</b>(1), <b>vdeq</b>(1), <b>dpipe</b>(1).</p> <h2>AUTHOR</h2>
<p>VDE is a project by Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
