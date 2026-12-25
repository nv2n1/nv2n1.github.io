---
title: "vconfig(8)"
name: "vconfig"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vconfig/"
description: "vconfig – VLAN (802.1q) configuration program."
---

<p>vconfig – VLAN (802.1q) configuration program.</p> <h2>SYNOPSIS</h2>
<pre><code>vconfig [lots of long options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>vconfig</b> program allows you to create and remove vlan-devices on a vlan enabled kernel. Vlan-devices are virtual ethernet devices which represents the virtual lans on the physical lan.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>add [interface-name] [vlan-id]</b></dt> 
<dd>Creates a vlan-device on [interface-name]. The resulting vlan-device will be called according to the nameing convention set.</dd> 
<dt><b>rem [vlan-device]</b></dt> 
<dd>Removes the named vlan-device.</dd> 
<dt><b>set_flag [vlan-device] 0 | 1</b></dt> 
<dd>When 1 (the default since 2.6.18), ethernet header reorders are turned on. Dumping the device will appear as a common ethernet device without vlans. When 0 however, ethernet headers are not reordered, which results in vlan tagged packets when dumping the device. Usually the default gives no problems, but some packet filtering programs might have problems with it.</dd> 
<dt><b>set_egress_map [vlan-device] [skb-priority] [vlan-qos]</b></dt> 
<dd>This flags that outbound packets with a particular skb-priority should be tagged with the particular vlan priority vlan-qos. The default vlan priority is 0.</dd> 
<dt><b>set_ingress_map [vlan-device] [skb-priority] [vlan-qos]</b></dt> 
<dd>This flags that inbound packets with the particular vlan priority vlan-qos should be queued with a particular skb-priority. The default skb-priority is 0.</dd> 
<dt><b>set_name_type VLAN_PLUS_VID | VLAN_PLUS_VID_NO_PAD | DEV_PLUS_VID | DEV_PLUS_VID_NO_PAD</b></dt> 
<dd>Sets the way vlan-device names are created. Use vconfig without arguments to see the different formats.</dd>
</dl> <h2>NOTES</h2>
<p>VLAN will use Broadcom's NICE interface when the network device supports it. This is necessary, since usually the hardware of these devices already removes the vlan tag from the ethernet packet. The set_flag option on vlan-devices created on such a physical network device will be ignored. Dumping the network-device will show only untagged(non-vlan) traffic, and dumping the vlan-devices will only show traffic intended for that vlan, without the tags.</p> <h2>FILES</h2>
<p><i>/proc/net/vlan/config</i> <br/> <i>/proc/net/vlan/[vlan-device]</i></p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ip/">ip</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Ard van Breemen &lt;ard@kwaak.net&gt; <br/> The vlan patch is written by Ben Greear &lt;greearb@candelatech.com&gt;</p>
