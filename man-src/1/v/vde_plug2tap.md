---
title: "vde_plug2tap(1)"
name: "vde_plug2tap"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vde_plug2tap/"
description: "vde_plug2tap – Virtual Distributed Ethernet plug-to-tap"
---

<p>vde_plug2tap – Virtual Distributed Ethernet plug-to-tap</p> <h2>SYNOPSIS</h2>
<pre><code>vde_plug2tap [OPTION]... tap_name</code></pre><h2>DESCRIPTION</h2>
<p><b>vde_plug2tap</b> is a plug to be connected into a VDE switch. All the data that is catched by the plug is sent to the tap interface <i>tap_name</i> and everything from that interface is injected in the switch. <br/> Example: <br/> <b>vde_plug2tap tap4</b> <br/> <br/> connects the default switch (/var/run/vde.ctl) to the tap4 interface.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--port</b>=<i>portnum</i></dt> 
<dd>It is possible to decide which port of the switch to use. When this option is not specified the switch assigns the first available unused port (if any). It is possible to connect several cables in the same switch port: in this way all this cables work concurrently. It means that packet can result as duplicate but no ARP table loops are generated. Is useful when vde is used for mobility. Several physical interfaces can be used at a time during handoffs to prevent hichups in connectivity.</dd> 
<dt><b>-g</b>, <b>--group</b>=<i>group</i></dt> 
<dd>group ownership of the communication socket. For security when more want to share a switch it is better to use a unix group to own the comm sockets so that the network traffic cannot be sniffed.</dd> 
<dt><b>-m</b>, <b>--mod</b>=<i>octal-mode</i></dt> 
<dd>octal chmod like permissions for the comm sockets</dd> 
<dt><b>-s</b>, <b>--sock</b>=<i>socket</i></dt> 
<dd>specify the UNIX socket to be used by local programs for joining the VDE. The default value is &quot;/var/run/vde.ctl&quot;. When '-' is used in place of the VDE switch directory, <b>vde_plug2tap</b> works as a plug (see vde_plug(1)). The command: <br/> <br/> <b>dpipe vde_plug = ssh remote.machine.org vde_plug2tap -s - tapx</b> <br/> <br/> connects the default local switch to a remote tapx interface.</dd> 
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
