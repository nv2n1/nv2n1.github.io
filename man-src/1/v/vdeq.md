---
title: "vdeq(1)"
name: "vdeq"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vdeq/"
description: "vdeq – Virtual Distributed Ethernet wrapper for QEMU/KVM virtual machines"
---

<p>vdeq – Virtual Distributed Ethernet wrapper for QEMU/KVM virtual machines</p> <h2>SYNOPSIS</h2>
<pre><code>vdeq qemu [ --mod octalmode ] QEMU_OPTIONS -net vde[,vlan=n][,sock=socketpath][,port=n] QEMU_OPTIONS
vdeq kvm [ --mod octalmode ] KVM_OPTIONS -net vde[,vlan=n][,sock=socketpath][,port=n] KVM_OPTIONS
vde{qemu_name} [ --mod octalmode ] QEMU_OPTIONS -net vde[,vlan=n][,sock=socketpath][,port=n] QEMU_OPTIONS</code></pre><h2>OLD SYNOPSIS</h2>
<p><b>vdeq</b> <b>qemu</b> [ <b>--mod</b> <i>octalmode</i> ] [ <b>-sock</b> <i>socketpath</i> [ <i>,socketpath</i> [ <i>,...</i> ] ] ] [ qemu_args ] <br/> <b>vde<i>{</i><i>qemu_name</i><i>}</i></b> <i>[</i> <b>-sock</b> <i>socketpath</i> [ <i>,socketpath</i> [ <i>,...</i> ] ] ] [ qemu_args ]</p>
 <h2>DESCRIPTION</h2>
<p><b>vdeq</b> is a wrapper to start a QEMU/KVM virtual machine connected to a VDE network. It uses the qemu/kvm <b> -tun-fd </b> parameter to set up the connection with a vde_switch.</p>
<p>The command</p>
<p><br/>
<b>vdeq qemu -b c -hda=sampledisk</b></p><p>starts a qemu machine which boots from the sampledisk image and has a ne2000 ethernet interface connected to the standard vde_switch. The command</p><p><br/>
<b>vdeq kvm -b c -hda=sampledisk</b></p><p>starts a kvm machine which boots from the sampledisk image and has a ne2000 ethernet interface connected to the standard vde_switch.</p><p>It is also possible to create symbolic links to the vdeq executable to have a simpler command. If the link has a name that begins with vde the remaining part of the name is taken as the qemu command. For example if vdeq is linked to vdeqemu:</p>
<p><br/>
<b>vdeqemu -b c -hda=sampledisk</b></p><p>starts qemu as above. If vdeq is linked to vdekvm:</p><p><br/>
<b>vdekvm -b c -hda=sampledisk</b></p><p>starts kvm with the same parameters.</p><p>The new syntax is consistent with the new Qemu 0.8.0 network parameters. Using vdeq is possible to specify a vde interface in the same way as user,tap or socket interfaces. The <b>sock=</b> parameter can be used to use a specific socket. Please note that what qemu names as vlan is not related to the 802.1q VLAN managed by the vde_switch. <b>port=</b> can be used to specify the port of the switch, otherwise the first allocatable port is assigned. The following command run a qemu VM with two ethernet interface connected to the standard switch and to the switch with local socket &quot;/tmp/my.ctl&quot;, port 10, respectively</p>
<p><br/>
<b>vde qemu -net nic,vlan=0 -net nic,vlan=1 -net vde,vlan=0 -net vde,vlan=1,sock=/tmp/my.ctl,port=10</b></p>
<p><br/>
<b>vdeqemu -net nic,vlan=0 -net nic,vlan=1 -net vde,vlan=0 -net vde,vlan=1,sock=/tmp/my.ctl,port=10</b></p><p>The following command run a kvm VM with two ethernet interface connected to the standard switch and to the switch with local socket &quot;/tmp/my.ctl&quot;, port 10, respectively</p><p><br/>
<b>vde kvm -net nic,vlan=0 -net nic,vlan=1 -net vde,vlan=0 -net vde,vlan=1,sock=/tmp/my.ctl,port=10</b></p>
<p><br/>
<b>vdekvm -net nic,vlan=0 -net nic,vlan=1 -net vde,vlan=0 -net vde,vlan=1,sock=/tmp/my.ctl,port=10</b></p>
<p>The old syntax can be used with Qemu 0.8.0 but all the vde interfaces are assigned to vlan 0.</p>
<p><br/>
<b>vdeq qemu -sock /tmp/vde.ctl,/tmp/my.ctl -b c -hda=sampledisk</b></p>
<p><br/>
<b>vdeqemu -sock /tmp/vde.ctl,/tmp/my.ctl -b c -hda=sampledisk</b></p><p>both start qemu with <b>one</b> ethernet interface connected both to the standard switch and to the switch with local socket &quot;/tmp/my.ctl&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--mod</b></dt> 
<dd><i>octalmode,</i> specify the mode for comm socket.</dd> 
<dt><b>-sock</b></dt> 
<dd><i>socketpath,</i> specify the UNIX socket to be used by local programs for joining the VDE. The default value is &quot;/tmp/vde.ctl&quot; It is also possible to indicate several socketpath (comma separated, no blanks): in this case several interfaces are defined. The first socketpath is connected to the first ne2k interface and so on.</dd> 
<dt><b>-h, -help, --help</b></dt> 
<dd>print a Usage help.</dd>
</dl> <h2>NOTE</h2>
<p>Qemu has changed its syntax for networking (cvs Nov.15 2005). As a temporary solution use vdeoq and vdeoqemu instead of vdeq and vdeqemu if you are running a qemu with the old syntax. <br/> By default qemu uses the same MAC address for every virtual machine, so if you plan to use several instances of qemu be sure to explicitly set a different MAC address for each virtual machine. While generating your address beware to not use broadcast/multicast reserved MACs, ethernet rules say: the multicast bit is the low-order bit of the first byte, which is &quot;the first bit on the wire&quot;. For example <i>34:12:de:ad:be:ef</i> is an unicast address, <i>35:12:de:ad:be:ef</i> is a multicast address (see ETHERNET MULTICAST ADDRESSES section in http://www.iana.org/assignments/ethernet-numbers for more informations).</p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p>
 <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vde_plug</b>(1), <b>vde_plug2tap</b>(1), <b>dpipe</b>(1).</p> <h2>AUTHOR</h2>
<p>VDE is a project by Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
