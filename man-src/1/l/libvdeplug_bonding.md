---
title: "libvdeplug_bonding(1)"
name: "libvdeplug_bonding"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_bonding/"
description: "libvdeplug_bonding – multiplexing vdeplug module: bonding links"
---

<p>libvdeplug_bonding – multiplexing vdeplug module: bonding links</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_bonding.so</code></pre><h2>DESCRIPTION</h2>
<p>This is a libvdeplug multiplex module implementing the bonding of multiple links.</p>
<p>The common usage of this module is to support multiple links between virtual machines or switches. This module transmit packets on all the available links in a round-robin manner. If the links use several paths and channels it is possible to reach a higher bandwidth.</p>
<p>This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>.</p>
<p>The vde_plug_url syntax of this module is the following:</p>
<p><b>bonding://[<i>path</i>]</b>
<br/>
<b>bonding://[<i>path</i>]<b>[</b>[<i>OPTION</i>][<b>/</b><i>OPTION</i>][<b>/</b><i>OPTION</i>]...<b>]</b></b>
</p>
<p>If <i>path</i> is omitted the path of the bonding is /tmp/vdenode_$USERNAME (e.g. /tmp/vdenode_john if the username is john).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>mode=</b><i>MODE</i></dt> 
<dd>define the permissions for the bonding node (see chmod). MODE is an octal number. The standard permission mask is: 0600 (only processes owning to the same user can join the network).</dd> 
<dt><b>dirmode=</b><i>DIRMODE</i></dt> 
<dd>define the permissions for the bonding node control directory(see chmod). MODE is an octal number. If omitted, is computed from mode.</dd> 
<dt><b>grp=</b><i>GROUP</i></dt> 
<dd>define the group ownership of the bonding node.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>bonding:///tmp/bonding</b> <br/> Other virtual machines, namespaces or vde_plug can join this bondinglink using <b>vde:///tmp/hub</b> or simply <b>/tmp/hub</b> <br/> Given two virtual machines using <b>bonding:///tmp/vm1</b> and <b>bonding:///tmp/vm2</b> respectively, it is possible to connect them using <b>vde_plug /tmp/vm1 /tmp/vm2</b>. If the second virtual machine is running on a remote hosts; <b>ip1.vm2.domain.org</b> and <b>ip2.vm2.domain.org</b> are two ip addresses permitting to reach that remote host using different paths, the commands <b>vde_plug /tmp/vm1 = ssh ip1.vm2.domain.org vde_plug /tmp/vm2</b> and <b>vde_plug /tmp/vm1 = ssh ip2.vm2.domain.org vde_plug /tmp/vm2</b> create two channels between the two virtual machines. Packets are sent in turns on one or the other link. <br/> <b>bonding:///tmp/bonding[mode=0666]</b> <br/> It is the same bondinglink, but everybody is allowed to connect their processes.</p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1),</p>
