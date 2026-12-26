---
title: "ifconfig(8)"
name: "ifconfig"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifconfig/"
description: "ifconfig – configure a network interface"
---

<p>ifconfig – configure a network interface</p> <h2>SYNOPSIS</h2>
<pre><code>ifconfig [-v] [-a] [-s] [interface]
  
  ifconfig [-v] interface [aftype] options | address ...</code></pre><h2>DESCRIPTION</h2>
<p><b>Ifconfig</b> is used to configure the kernel-resident network interfaces. It is used at boot time to set up interfaces as necessary. After that, it is usually only needed when debugging or when system tuning is needed.</p>
<p>If no arguments are given, <b>ifconfig</b> displays the status of the currently active interfaces. If a single <b>interface</b> argument is given, it displays the status of the given interface only; if a single <b>-a</b> argument is given, it displays the status of all interfaces, even those that are down. Otherwise, it configures an interface.</p>
 <h2>Address Families</h2>
<p>If the first argument after the interface name is recognized as the name of a supported address family, that address family is used for decoding and displaying all protocol addresses. Currently supported address families include <b>inet</b> (TCP/IP, default), <b>inet6</b> (IPv6), <b>ax25</b> (AMPR Packet Radio), <b>ddp</b> (Appletalk Phase 2), <b>ipx</b> (Novell IPX) and <b>netrom</b> (AMPR Packet radio). All numbers supplied as parts in IPv4 dotted decimal notation may be decimal, octal, or hexadecimal, as specified in the ISO C standard (that is, a leading 0x or 0X implies hexadecimal; otherwise, a leading '0' implies octal; otherwise, the number is interpreted as decimal). Use of hexadecimal and octal numbers is not RFC-compliant and therefore its use is discouraged.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>display all interfaces which are currently available, even if down</dd> 
<dt><b>-s</b></dt> 
<dd>display a short list (like netstat -i)</dd> 
<dt><b>-v</b></dt> 
<dd>be more verbose for some error conditions</dd> 
<dt><b>interface</b></dt> 
<dd>The name of the interface. This is usually a driver name followed by a unit number, for example <b>eth0</b> for the first Ethernet interface. If your kernel supports alias interfaces, you can specify them with syntax like <b>eth0:0</b> for the first alias of eth0. You can use them to assign more addresses. To delete an alias interface use <b>ifconfig eth0:0 down</b>. Note: for every scope (i.e. same net with address/netmask combination) all aliases are deleted, if you delete the first (primary).</dd> 
<dt><b>up</b></dt> 
<dd>This flag causes the interface to be activated. It is implicitly specified if an address is assigned to the interface; you can suppress this behavior when using an alias interface by appending an <b>-</b> to the alias (e.g. <b>eth0:0-</b>). It is also suppressed when using the IPv4 0.0.0.0 address as the kernel will use this to implicitly delete alias interfaces.</dd> 
<dt><b>down</b></dt> 
<dd>This flag causes the driver for this interface to be shut down.</dd> 
<dt><b>[-]arp</b></dt> 
<dd>Enable or disable the use of the ARP protocol on this interface.</dd> 
<dt><b>[-]promisc</b></dt> 
<dd>Enable or disable the <b>promiscuous</b> mode of the interface. If selected, all packets on the network will be received by the interface.</dd> 
<dt><b>[-]allmulti</b></dt> 
<dd>Enable or disable <b>all-multicast</b> mode. If selected, all multicast packets on the network will be received by the interface.</dd> 
<dt><b>mtu N</b></dt> 
<dd>This parameter sets the Maximum Transfer Unit (MTU) of an interface.</dd> 
<dt><b>dstaddr addr</b></dt> 
<dd>Set the remote IP address for a point-to-point link (such as PPP). This keyword is now obsolete; use the <b>pointopoint</b> keyword instead.</dd> 
<dt><b>netmask addr</b></dt> 
<dd>Set the IP network mask for this interface. This value defaults to the usual class A, B or C network mask (as derived from the interface IP address), but it can be set to any value.</dd> 
<dt><b>add addr/prefixlen</b></dt> 
<dd>Add an IPv6 address to an interface.</dd> 
<dt><b>del addr/prefixlen</b></dt> 
<dd>Remove an IPv6 address from an interface.</dd> 
<dt><b>tunnel ::aa.bb.cc.dd</b></dt> 
<dd>Create a new SIT (IPv6-in-IPv4) device, tunnelling to the given destination.</dd> 
<dt><b>irq addr</b></dt> 
<dd>Set the interrupt line used by this device. Not all devices can dynamically change their IRQ setting.</dd> 
<dt><b>io_addr addr</b></dt> 
<dd>Set the start address in I/O space for this device.</dd> 
<dt><b>mem_start addr</b></dt> 
<dd>Set the start address for shared memory used by this device. Only a few devices need this.</dd> 
<dt><b>media type</b></dt> 
<dd>Set the physical port or medium type to be used by the device. Not all devices can change this setting, and those that can vary in what values they support. Typical values for <b>type</b> are <b>10base2</b> (thin Ethernet), <b>10baseT</b> (twisted-pair 10Mbps Ethernet), <b>AUI</b> (external transceiver) and so on. The special medium type of <b>auto</b> can be used to tell the driver to auto-sense the media. Again, not all drivers can do this.</dd> 
<dt><b>[-]broadcast [addr]</b></dt> 
<dd>If the address argument is given, set the protocol broadcast address for this interface. Otherwise, set (or clear) the <b>IFF_BROADCAST</b> flag for the interface.</dd> 
<dt><b>[-]pointopoint [addr]</b></dt> 
<dd>This keyword enables the <b>point-to-point</b> mode of an interface, meaning that it is a direct link between two machines with nobody else listening on it. <br/> If the address argument is also given, set the protocol address of the other side of the link, just like the obsolete <b>dstaddr</b> keyword does. Otherwise, set or clear the <b>IFF_POINTOPOINT</b> flag for the interface.</dd> 
<dt><b>hw class address</b></dt> 
<dd>Set the hardware address of this interface, if the device driver supports this operation. The keyword must be followed by the name of the hardware class and the printable ASCII equivalent of the hardware address. Hardware classes currently supported include <b>ether</b> (Ethernet), <b>ax25</b> (AMPR AX.25), <b>ARCnet</b> and <b>netrom</b> (AMPR NET/ROM).</dd> 
<dt><b>multicast</b></dt> 
<dd>Set the multicast flag on the interface. This should not normally be needed as the drivers set the flag correctly themselves.</dd> 
<dt><b>address</b></dt> 
<dd>The IP address to be assigned to this interface.</dd> 
<dt><b>txqueuelen length</b></dt> 
<dd>Set the length of the transmit queue of the device. It is useful to set this to small values for slower devices with a high latency (modem links, ISDN) to prevent fast bulk transfers from disturbing interactive traffic like telnet too much.</dd> 
<dt><b>name <i>newname</i></b></dt> 
<dd>Change the name of this interface to <i>newname</i>. The interface must be shut down first.</dd>
</dl> <h2>NOTES</h2>
<p>Since kernel release 2.2 there are no explicit interface statistics for alias interfaces anymore. The statistics printed for the original address are shared with all alias addresses on the same device. If you want per-address statistics you should add explicit accounting rules for the address using the <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) command.</p>
<p>Interrupt problems with Ethernet device drivers fail with EAGAIN <i>(SIOCSIIFLAGS: Resource temporarily unavailable)</i> it is most likely a interrupt conflict. See <i>http://www.scyld.com/expert/irq-conflict.html</i> for more information.</p> <h2>FILES</h2>
<p><i>/proc/net/dev</i> <br/> <i>/proc/net/if_inet6</i></p> <h2>BUGS</h2>
<p>Ifconfig uses the ioctl access method to get the full address information, which limits hardware addresses to 8 bytes. Because Infiniband hardware address has 20 bytes, only the first 8 bytes are displayed correctly. Please use <b>ip link</b> command from <b>iproute2</b> package to display link layer informations including the hardware address.</p>
<p>While appletalk DDP and IPX addresses will be displayed they cannot be altered by this command.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-route/">route</a></b>(8), <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8), <b><a href="/docs/linux/man/8-arp/">arp</a></b>(8), <b><a href="/docs/linux/man/8-rarp/">rarp</a></b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), <b><a href="/docs/linux/man/8-ifup/">ifup</a></b>(8), <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5) <br/> http://physics.nist.gov/cuu/Units/binary.html - Prefixes for binary multiples</p> <h2>AUTHORS</h2>
<p>Fred N. van Kempen, &lt;waltje@uwalt.nl.mugnet.org&gt; <br/> Alan Cox, &lt;Alan.Cox@linux.org&gt; <br/> Phil Blundell, &lt;Philip.Blundell@pobox.com&gt; <br/> Andi Kleen <br/> Bernd Eckenfels, &lt;net-tools@lina.inka.de&gt;</p>
