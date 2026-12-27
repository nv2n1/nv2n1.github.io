---
title: "vlan-interfaces(5)"
name: "vlan-interfaces"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vlan-interfaces/"
description: "/etc/network/interfaces (vlan) – legacy VLAN extensions for the interfaces(5) file format"
---

<p>/etc/network/interfaces (vlan) – legacy VLAN extensions for the <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5) file format</p> <h2>DESCRIPTION</h2>
<p>/etc/network/interfaces contains network interface configuration information for the <b><a href="/docs/linux/man/8-ifup/">ifup</a></b>(8) and <b><a href="/docs/linux/man/8-ifdown/">ifdown</a></b>(8) commands. This manpage describes the VLAN extensions to the standard <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5) file format.</p>
<p>Primary extensions exist to make and destroy VLAN interfaces, secondary extensions exist for IPv4 interface manipulation which are generally needed when using (a lot of) VLANs.</p> <h2>VLAN CREATION</h2>
<p>VLAN interface definitions exist of the VLAN interface name, and an optional ´raw-device´ parameter. Vlan interfaces are numbered 1 to 4095. You have the option to have interface names zero-padded to 4 numbers, or just the plain digits without leading zero. The following example shows four ways to create a VLAN with id 1 on interface eth0. They all result in different names.</p>
<p> <br/> iface eth0.1 inet static <br/> address 192.168.1.1 <br/> netmask 255.255.255.0</p>
<p> <br/> iface vlan1 inet static <br/> vlan-raw-device eth0 <br/> address 192.168.1.1 <br/> netmask 255.255.255.0</p>
<p> <br/> iface eth0.0001 inet static <br/> address 192.168.1.1 <br/> netmask 255.255.255.0</p>
<p> <br/> iface vlan0001 inet static <br/> vlan-raw-device eth0 <br/> address 192.168.1.1 <br/> netmask 255.255.255.0</p>
<p> <br/> # We don't have br support out of the box <br/> iface br0.2 inet static <br/> vlan-raw-device br0 <br/> address 192.168.1.1 <br/> netmask 255.255.255.0</p>
<p> <br/> # Aliases are ignored <br/> iface br0.2:1 inet static <br/> address 192.168.1.1 <br/> netmask 255.255.255.255</p>
 <h2>EXTRA IFACE OPTIONS</h2>
<p>Usually someone who uses vlans also wants to do some other manipulations with the ip stack or interface.</p>
<dl> 
<dt><b>vlan-raw-device</b><i> devicename</i></dt> 
<dd>Indicates the device to create the vlan on. This is ignored when the devicename is part of the vlan interface name.</dd> 
<dt><b>ip-proxy-arp</b><i> 0|1</i></dt> 
<dd>Turn proxy-arp off or on for this specific interface. This also works on plain ethernet like devices.</dd> 
<dt><b>ip-rp-filter</b><i> 0|1|2</i></dt> 
<dd>Set the return path filter for this specific interface. This also works on plain ethernet like devices.</dd> 
<dt><b>hw-mac-address</b><i> mac-address</i></dt> 
<dd>This sets the mac address of the interface before bringing it up. This works on any device that allows setting the hardware address with the ip command.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was adapted from <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) by Ard van Breemen &lt;ard@kwaak.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-vconfig/">vconfig</a>(8)</b>, <b><a href="/docs/linux/man/5-interfaces/">interfaces</a>(5)</b></p>
