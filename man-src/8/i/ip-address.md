---
title: "ip-address(8)"
name: "ip-address"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-address/"
description: "ip-address – protocol address management"
---

<p>ip-address – protocol address management</p> <h2>SYNOPSIS</h2>
<p>ip [ OPTIONS ] address { COMMAND | help }</p><p>ip address { add | change | replace } IFADDR dev IFNAME [ LIFETIME ] [ CONFFLAG-LIST ]</p><p>ip address delete IFADDR dev IFNAME [ mngtmpaddr ]</p><p>ip address { save | flush } [ dev IFNAME ] [ scope SCOPE-ID ] [ metric METRIC ] [ to PREFIX ] [ FLAG-LIST ] [ label PATTERN ] [ { up | down } ]</p><p>ip address [ show [ dev IFNAME ] [ scope SCOPE-ID ] [ to PREFIX ] [ FLAG-LIST ] [ label PATTERN ] [ master DEVICE ] [ type TYPE ] [ vrf NAME ] [ { up | down } ] [ nomaster ] proto ADDRPROTO ] ]</p><p>ip address { showdump | restore }</p><p>IFADDR := PREFIX | ADDR peer PREFIX [ broadcast ADDR ] [ anycast ADDR ] [ label LABEL ] [ scope SCOPE-ID ] [ proto ADDRPROTO ]</p><p>SCOPE-ID := [ host | link | global | NUMBER ]</p><p>ADDRPROTO := [ NAME | NUMBER ]</p><p>FLAG-LIST := [ FLAG-LIST ] FLAG</p><p>FLAG := [ [-]permanent | [-]dynamic | [-]secondary | [-]primary | [-]tentative | [-]deprecated | [-]dadfailed | [-]temporary | CONFFLAG-LIST ]</p><p>CONFFLAG-LIST := [ CONFFLAG-LIST ] CONFFLAG</p><p>CONFFLAG := [ home | mngtmpaddr | nodad | optimistic | noprefixroute | autojoin ]</p><p>LIFETIME := [ valid_lft LFT ] [ preferred_lft LFT ]</p><p>LFT := [ forever | SECONDS ]</p><p>TYPE := [ bridge | bridge_slave | bond | bond_slave | can | dummy | hsr | ifb | ipoib | macvlan | macvtap | vcan | veth | vlan | vxlan | ip6tnl | ipip | sit | gre | gretap | erspan | ip6gre | ip6gretap | ip6erspan | vti | vrf | nlmon | ipvlan | lowpan | geneve | macsec | netkit ]</p><h2>DESCRIPTION</h2>
<p>The <b>address</b> is a protocol (IPv4 or IPv6) address attached to a network device. Each device must have at least one address to use the corresponding protocol. It is possible to have several different addresses attached to one device. These addresses are not discriminated, so that the term <b>alias</b> is not quite appropriate for them and we do not use it in this document.</p>
<p>The <b>ip address</b> command displays addresses and their properties, adds new addresses and deletes old ones.</p>
 <h3>ip address add - add new protocol address.</h3>
<dl> 
<dt><b>dev</b><i> IFNAME </i></dt> 
<dd>the name of the device to add the address to.  </dd> 
<dt><b>local</b><i> ADDRESS </i><b>(default)</b></dt> 
<dd>the address of the interface. The format of the address depends on the protocol. It is a dotted quad for IP and a sequence of hexadecimal halfwords separated by colons for IPv6. The <i>ADDRESS</i> may be followed by a slash and a decimal number which encodes the network prefix length.  </dd> 
<dt><b>peer</b><i> ADDRESS</i></dt> 
<dd>the address of the remote endpoint for pointopoint interfaces. Again, the <i>ADDRESS</i> may be followed by a slash and a decimal number, encoding the network prefix length. If a peer address is specified, the local address cannot have a prefix length. The network prefix is associated with the peer rather than with the local address.  </dd> 
<dt><b>broadcast</b><i> ADDRESS</i></dt> 
<dd>the broadcast address on the interface. <p>It is possible to use the special symbols <b>'+'</b> and <b>'-'</b> instead of the broadcast address. In this case, the broadcast address is derived by setting/resetting the host bits of the interface prefix.</p>  </dd> 
<dt><b>label</b><i> LABEL</i></dt> 
<dd>Each address may be tagged with a label string. The maximum allowed total length of label is 15 characters.  </dd> 
<dt><b>scope</b><i> SCOPE_VALUE</i></dt> 
<dd>the scope of the area where this address is valid. The available scopes are listed in <b>/usr/share/iproute2/rt_scopes</b> or <b>/etc/iproute2/rt_scopes</b> (has precedence if exists). Predefined scope values are: <p> <br/> <b>global</b> - the address is globally valid.</p> <p><b>site</b> - (IPv6 only, deprecated) the address is site local, i.e. it is valid inside this site.</p> <p><b>link</b> - the address is link local, i.e. it is valid only on this device.</p> <p><b>host</b> - the address is valid only inside this host.</p>  </dd> 
<dt><b>metric</b><i> NUMBER</i></dt> 
<dd>priority of prefix route associated with address.  </dd> 
<dt><b>valid_lft</b><i> LFT</i></dt> 
<dd>the valid lifetime of this address; see section 5.5.4 of RFC 4862. When it expires, the address is removed by the kernel. Defaults to <b>forever</b>.  </dd> 
<dt><b>preferred_lft</b><i> LFT</i></dt> 
<dd>the preferred lifetime of this address; see section 5.5.4 of RFC 4862. When it expires, the address is no longer used for new outgoing connections. Defaults to <b>forever</b>.  </dd> 
<dt><b>home</b></dt> 
<dd>(IPv6 only) designates this address the &quot;home address&quot; as defined in RFC 6275.  </dd> 
<dt><b>mngtmpaddr</b></dt> 
<dd>(IPv6 only) make the kernel manage temporary addresses created from this one as template on behalf of Privacy Extensions (RFC3041). For this to become active, the <b>use_tempaddr</b> sysctl setting has to be set to a value greater than zero. The given address needs to have a prefix length of 64. This flag allows to use privacy extensions in a manually configured network, just like if stateless auto-configuration was active.  </dd> 
<dt><b>nodad</b></dt> 
<dd>(IPv6 only) do not perform Duplicate Address Detection (RFC 4862) when adding this address.  </dd> 
<dt><b>optimistic</b></dt> 
<dd>(IPv6 only) When performing Duplicate Address Detection, use the RFC 4429 optimistic variant.  </dd> 
<dt><b>noprefixroute</b></dt> 
<dd>Do not automatically create a route for the network prefix of the added address, and don't search for one to delete when removing the address. Changing an address to add this flag will remove the automatically added prefix route, changing it to remove this flag will create the prefix route automatically.  </dd> 
<dt><b>autojoin</b></dt> 
<dd>Joining multicast groups on Ethernet level via <b>ip maddr</b> command does not work if connected to an Ethernet switch that does IGMP snooping since the switch would not replicate multicast packets on ports that did not have IGMP reports for the multicast addresses. <p>Linux VXLAN interfaces created via <b>ip link add vxlan</b> have the <b>group</b> option that enables them to do the required join.</p> <p>Using the <b>autojoin</b> flag when adding a multicast address enables similar functionality for Openvswitch VXLAN interfaces as well as other tunneling mechanisms that need to receive multicast traffic.</p>  </dd> 
<dt><b>proto</b><i> ADDRPROTO</i></dt> 
<dd>the protocol identifier of this route. <i>ADDRPROTO</i> may be a number or a string from the file <b>/usr/share/iproute2/rt_addrprotos</b> or <b>/etc/iproute2/rt_addrprotos</b> (has precedence if exists). A directory named <b>rt_addrprotos.d</b> is also scanned in either location. If the protocol ID is not given, <p><b>ip assumes protocol 0. Several protocol</b> values have a fixed interpretation. Namely:</p> <p> <br/> <b>kernel_lo</b> - The ::1 address that kernel installs on a loopback netdevice has this <br/> protocol value</p>  <p><b>kernel_ra</b> - IPv6 addresses installed in response to router advertisement messages</p>  <p><b>kernel_ll</b> - Link-local addresses have this protocol value</p>   <p>The rest of the values are not reserved and the administrator is free to assign (or not to assign) protocol tags.</p>  </dd>
</dl> <h3>ip address delete - delete protocol address</h3>
<p><b>Arguments:</b> coincide with the arguments of <b>ip address add.</b></p>
<p>The device name is a required argument.</p>
 <h3>ip address show - look at protocol addresses</h3>
<dl> 
<dt><b>dev</b><i> IFNAME </i><b>(default)</b></dt> 
<dd>name of device.  </dd> 
<dt><b>scope</b><i> SCOPE_VAL</i></dt> 
<dd>only list addresses with this scope.  </dd> 
<dt><b>to</b><i> PREFIX</i></dt> 
<dd>only list addresses matching this prefix.  </dd> 
<dt><b>label</b><i> PATTERN</i></dt> 
<dd>only list addresses with labels matching the <i>PATTERN</i>. <i>PATTERN</i> is a usual shell style pattern.  </dd> 
<dt><b>master</b><i> DEVICE</i></dt> 
<dd>only list interfaces enslaved to this master device.  </dd> 
<dt><b>vrf</b><i> NAME </i></dt> 
<dd>only list interfaces enslaved to this vrf.  </dd> 
<dt><b>type</b><i> TYPE</i></dt> 
<dd>only list interfaces of the given type. <p>Note that the type name is not checked against the list of supported types - instead it is sent as-is to the kernel. Later it is used to filter the returned interface list by comparing it with the relevant attribute in case the kernel didn't filter already. Therefore any string is accepted, but may lead to empty output.</p>  </dd> 
<dt><b>up</b></dt> 
<dd>only list running interfaces.  </dd> 
<dt><b>down</b></dt> 
<dd>only list not running interfaces.  </dd> 
<dt><b>nomaster</b></dt> 
<dd>only list interfaces with no master.  </dd> 
<dt><b>dynamic</b> and <b>permanent</b></dt> 
<dd>(IPv6 only) only list addresses installed due to stateless address configuration or only list permanent (not dynamic) addresses. These two flags are inverses of each other, so <b>-dynamic</b> is equal to <b>permanent</b> and <b>-permanent</b> is equal to <b>dynamic</b>.  </dd> 
<dt><b>tentative</b></dt> 
<dd>(IPv6 only) only list addresses which have not yet passed duplicate address detection.  </dd> 
<dt><b>-tentative</b></dt> 
<dd>(IPv6 only) only list addresses which are not in the process of duplicate address detection currently.  </dd> 
<dt><b>deprecated</b></dt> 
<dd>(IPv6 only) only list deprecated addresses.  </dd> 
<dt><b>-deprecated</b></dt> 
<dd>(IPv6 only) only list addresses not being deprecated.  </dd> 
<dt><b>dadfailed</b></dt> 
<dd>(IPv6 only) only list addresses which have failed duplicate address detection.  </dd> 
<dt><b>-dadfailed</b></dt> 
<dd>(IPv6 only) only list addresses which have not failed duplicate address detection.  </dd> 
<dt><b>temporary</b> or <b>secondary</b></dt> 
<dd>List temporary IPv6 or secondary IPv4 addresses only. The Linux kernel shares a single bit for those, so they are actually aliases for each other although the meaning differs depending on address family.  </dd> 
<dt><b>-temporary</b> or <b>-secondary</b></dt> 
<dd>These flags are aliases for <b>primary</b>.  </dd> 
<dt><b>primary</b></dt> 
<dd>List only primary addresses, in IPv6 exclude temporary ones. This flag is the inverse of <b>temporary</b> and <b>secondary</b>.  </dd> 
<dt><b>-primary</b></dt> 
<dd>This is an alias for <b>temporary</b> or <b>secondary</b>.  </dd> 
<dt><b>proto</b><i> ADDRPROTO</i></dt> 
<dd>Only show addresses with a given protocol, or those for which the kernel response did not include protocol. See the corresponding argument to <b>ip address add</b> for details about address protocols.  </dd>
</dl> <h3>ip address flush - flush protocol addresses</h3>
<p>This command flushes the protocol addresses selected by some criteria.</p>

<p>This command has the same arguments as <b>show</b> except that <b>type</b> and <b>master</b> selectors are not supported. Another difference is that it does not run when no arguments are given.</p>

<p><b>Warning:</b> This command and other <b>flush</b> commands are unforgiving. They will cruelly purge all the addresses.</p>

<p>With the <b>-statistics</b> option, the command becomes verbose. It prints out the number of deleted addresses and the number of rounds made to flush the address list. If this option is given twice, <b>ip address flush</b> also dumps all the deleted addresses in the format described in the previous subsection.</p>
 <h2>EXAMPLES</h2>
<p>ip address show</p>
<p>Shows IPv4 and IPv6 addresses assigned to all network interfaces. The 'show' subcommand can be omitted.</p>
<p>ip address show up</p>
<p>Same as above except that only addresses assigned to active network interfaces are shown.</p>
<p>ip address show dev eth0</p>
<p>Shows IPv4 and IPv6 addresses assigned to network interface eth0.</p>
<p>ip address add 2001:0db8:85a3::0370:7334/64 dev eth1</p>
<p>Adds an IPv6 address to network interface eth1.</p>
<p>ip address delete 2001:0db8:85a3::0370:7334/64 dev eth1</p>
<p>Delete the IPv6 address added above.</p>
<p>ip address flush dev eth4 scope global</p>
<p>Removes all global IPv4 and IPv6 addresses from device eth4. Without 'scope global' it would remove all addresses including IPv6 link-local ones.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Michail Litvak &lt;mci@owl.openwall.com&gt;</p>
