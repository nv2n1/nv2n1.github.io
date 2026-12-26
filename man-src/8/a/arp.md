---
title: "arp(8)"
name: "arp"
section: "8"
letter: "a"
url: "/docs/linux/man/8-arp/"
description: "arp – manipulate the system ARP cache"
---

<p>arp – manipulate the system ARP cache</p> <h2>SYNOPSIS</h2>
<p>arp [-vn] [-H type] [-i if] [-ae] [hostname]</p><p>arp [-v] [-i if] -d hostname [pub]</p><p>arp [-v] [-H type] [-i if] -s hostname hw_addr [temp]</p><p>arp [-v] [-H type] [-i if] -s hostname hw_addr [netmask nm] pub</p><p>arp [-v] [-H type] [-i if] -Ds hostname ifname [netmask nm] pub</p><p>arp [-vnD] [-H type] [-i if] -f [filename]</p><h2>DESCRIPTION</h2>
<p><b>Arp</b> manipulates or displays the kernel's IPv4 network neighbour cache. It can add entries to the table, delete one or display the current content.</p>
<p><b>ARP</b> stands for Address Resolution Protocol, which is used to find the media access control address of a network neighbour for a given IPv4 Address.</p> <h2>MODES</h2>
<p><b>arp</b> with no mode specifier will print the current content of the table. It is possible to limit the number of entries printed, by specifying an hardware address type, interface name or host address.</p>
<p><b>arp -d</b> <i>address</i> will delete a ARP table entry. Root or netadmin privilege is required to do this. The entry is found by IP address. If a hostname is given, it will be resolved before looking up the entry in the ARP table.</p>
<p><b>arp -s</b> <i>address hw_addr</i> is used to set up a new table entry. The format of the <i>hw_addr</i> parameter is dependent on the hardware class, but for most classes one can assume that the usual presentation can be used. For the Ethernet class, this is 6 bytes in hexadecimal, separated by colons. When adding proxy arp entries (that is those with the <b>pub</b>lish flag set) a <b>netmask</b> may be specified to proxy arp for entire subnets. This is not good practice, but is supported by older kernels because it can be useful. If the <b>temp</b> flag is not supplied entries will be permanent stored into the ARP cache. To simplify setting up entries for one of your own network interfaces, you can use the <b>arp -Ds</b> <i>address ifname</i> form. In that case the hardware address is taken from the interface with the specified name.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Tell the user what is going on by being verbose.</dd> 
<dt><b>-n, --numeric</b></dt> 
<dd>shows numerical addresses instead of trying to determine symbolic host, port or user names.</dd> 
<dt><b>-H</b><i> type</i>, <b>--hw-type</b><i> type</i>, <b>-t</b><i> type</i></dt> 
<dd>When setting or reading the ARP cache, this optional parameter tells <b>arp</b> which class of entries it should check for. The default value of this parameter is <b>ether</b> (i.e. hardware code 0x01 for IEEE 802.3 10Mbps Ethernet). Other values might include network technologies such as ARCnet (<b>arcnet</b>) , PROnet (<b>pronet</b>) , AX.25 (<b>ax25</b>) and NET/ROM (<b>netrom</b>).</dd> 
<dt><b>-a</b></dt> 
<dd>Use alternate BSD style output format (with no fixed columns).</dd> 
<dt><b>-e</b></dt> 
<dd>Use default Linux style output format (with fixed columns).</dd> 
<dt><b>-D, --use-device</b></dt> 
<dd>Instead of a hw_addr, the given argument is the name of an interface. <b>arp</b> will use the MAC address of that interface for the table entry. This is usually the best option to set up a proxy ARP entry to yourself.</dd> 
<dt><b>-i</b><i> If</i>, <b>--device</b><i> If</i></dt> 
<dd>Select an interface. When dumping the ARP cache only entries matching the specified interface will be printed. When setting a permanent or <b>temp</b> ARP entry this interface will be associated with the entry; if this option is not used, the kernel will guess based on the routing table. For <b>pub</b> entries the specified interface is the interface on which ARP requests will be answered. <br/> <b>NOTE:</b> This has to be different from the interface to which the IP datagrams will be routed. <b>NOTE:</b> As of kernel 2.2.0 it is no longer possible to set an ARP entry for an entire subnet. Linux instead does automagic proxy arp when a route exists and it is forwarding. See <b><a href="/docs/linux/man/7-arp/">arp</a></b>(7) for details. Also the <b>dontpub</b> option which is available for delete and set operations cannot be used with 2.4 and newer kernels.</dd> 
<dt><b>-f</b><i> filename</i>, <b>--file</b><i> filename</i></dt> 
<dd>Similar to the <b>-s</b> option, only this time the address info is taken from file <i>filename</i>. This can be used if ARP entries for a lot of hosts have to be set up. The name of the data file is very often <i>/etc/ethers</i>, but this is not official. If no filename is specified <i>/etc/ethers</i> is used as default. <p>The format of the file is simple; it only contains ASCII text lines with a hostname, and a hardware address separated by whitespace. Additionally the <b>pub</b>,<b> temp</b> and<b> netmask</b> flags can be used.</p> </dd>
</dl>
<p>In all places where a <b>hostname</b> is expected, one can also enter an <b>IP address</b> in dotted-decimal notation.</p>
<p>As a special case for compatibility the order of the hostname and the hardware address can be exchanged.</p>
<p>Each complete entry in the ARP cache will be marked with the <b>C</b> flag. Permanent entries are marked with <b>M</b> and published entries have the <b>P</b> flag.</p> <h2>EXAMPLES</h2>
<p><b>/usr/sbin/arp -i eth0 -Ds 10.0.0.2 eth1 pub</b></p>
<p>This will answer ARP requests for 10.0.0.2 on eth0 with the MAC address for eth1.</p>
<p><b>/usr/sbin/arp -i eth1 -d 10.0.0.1</b></p>
<p>Delete the ARP table entry for 10.0.0.1 on interface eth1. This will match published proxy ARP entries and permanent entries.</p> <h2>FILES</h2>
<p><i>/proc/net/arp</i> <br/> <i>/etc/networks</i> <br/> <i>/etc/hosts</i> <br/> <i>/etc/ethers</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-ethers/">ethers</a></b>(5), <b><a href="/docs/linux/man/8-rarp/">rarp</a></b>(8), <b><a href="/docs/linux/man/8-route/">route</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Fred N. van Kempen &lt;waltje@uwalt.nl.mugnet.org&gt;, Bernd Eckenfels &lt;net-tools@lina.inka.de&gt;.</p>
