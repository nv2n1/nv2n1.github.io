---
title: "libvdeplug_switch(1)"
name: "libvdeplug_switch"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_switch/"
description: "libvdeplug_switch – multiplexing vdeplug module: switch"
---

<p>libvdeplug_switch – multiplexing vdeplug module: switch</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_switch.so</code></pre><h2>DESCRIPTION</h2>
<p>This is a libvdeplug multiplex module implementing a vde switch.</p>
<p>This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>.</p>
<p>The vde_plug_url syntax of this module is the following:</p>
<p><b>switch://</b>[<i>path</i>]
<br/>
<b>switch://</b>[<i>path</i>]<b>[</b>[<i>OPTION</i>][<b>/</b><i>OPTION</i>][<b>/</b><i>OPTION</i>]...<b>]</b>
</p>
<p>If <i>path</i> is omitted the path of the switch is /tmp/vdenode_$USERNAME (e.g. /tmp/vdenode_john if the username is john).</p>
<p>This switch supports 801.1Q vlan as a trunk switch, i.e. all the VLAN tagged packets are forwarded as such. The forwarding table uses a key including both the MAC address and th VLAN id.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>hashsize=</b><i>NUM</i></dt> 
<dd>set the size of the forwarding hash table. (default value 256)</dd> 
<dt><b>expiretime=</b><i>SECONDS</i></dt> 
<dd>set the expire time of the forwarding table entries. (default value 120)</dd> 
<dt><b>hashseed=</b><i>NUM</i></dt> 
<dd>set a hash seed, in case the hash function generates too many collisions.</dd> 
<dt><b>mode=</b><i>MODE</i></dt> 
<dd>define the permissions for the switch (see chmod). MODE is an octal number. The standard permission mask is: 0600 (only processes owning to the same user can join the network).</dd> 
<dt><b>dirmode=</b><i>DIRMODE</i></dt> 
<dd>define the permissions for the switch control directory(see chmod). MODE is an octal number. If omitted, is computed from mode.</dd> 
<dt><b>grp=</b><i>GROUP</i></dt> 
<dd>define the group ownership of the switch.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>switch:///tmp/switch</b> <br/> Other virtual machines, namespaces or vde_plug can join this switch using <b>vde:///tmp/switch</b> or simply <b>/tmp/switch</b> <br/> <b>switch:///tmp/switch[mode=0666/hashsize=1024]</b> <br/> It is the same switch, but everybody is allowed to connect their processes and the hash table has 1024 entries. <br/> The null plug can be used to create a stand-alone vde switch: <br/> <b>vde_plug null:// switch:///tmp/myswitch</b> <br/> The following command creates a switch connected to a tap virtual interface <br/> <b>vde_plug tap://mytap switch:///tmp/myswitch</b></p>
 <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1),</p>
