---
title: "SNMP::Info::Layer3(3)"
name: "snmp-info-layer3"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3/"
description: "SNMP::Info::Layer3 – SNMP Interface to network devices serving Layer3 or Layers 2 & 3"
---

<p>SNMP::Info::Layer3 – SNMP Interface to network devices serving Layer3 or Layers 2 &amp; 3</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $l3 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $l3-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";
 # Let's get some basic Port information
 my $interfaces = $l3-&gt;interfaces();
 my $i_up       = $l3-&gt;i_up();
 my $i_speed    = $l3-&gt;i_speed();
 foreach my $iid (keys %$interfaces) {
    my $port  = $interfaces-&gt;{$iid};
    my $up    = $i_up-&gt;{$iid};
    my $speed = $i_speed-&gt;{$iid}
    print "Port $port is $up. Port runs at $speed.\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This class is usually used as a superclass for more specific device classes listed under SNMP::Info::Layer3::* Please read all docs under SNMP::Info first.</p>
<p>Provides generic methods for accessing SNMP data for Layer 3 network devices. Includes support for Layer2+3 devices.</p>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>

<pre> my $l3 = new SNMP::Info::Layer3(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info</dt> 
 
<dt>SNMP::Info::Bridge (For L2/L3 devices)</dt> 
 
<dt>SNMP::Info::EtherLike</dt> 
 
<dt>SNMP::Info::Entity</dt> 
 
<dt>SNMP::Info::PowerEthernet</dt> 
 
<dt>SNMP::Info::IPv6</dt> 
 
<dt>SNMP::Info::LLDP</dt> 
 
<dt>SNMP::Info::DocsisHE</dt> 
 
<dt>SNMP::Info::AdslLine</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>IP-MIB</i></dt> 
 
<dt><i>ISIS-MIB</i></dt> 
 
<dt><i>OSPF-MIB</i></dt> 
 
<dt><i>BGP4-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;REQUIREMENTS&quot; in SNMP::Info for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Bridge for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::EtherLike for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Entity for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::PowerEthernet for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::IPv6 for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::LLDP for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::DocsisHE for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::AdslLine for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$l3-&gt;<b>mac()</b></dt> 
<dd>Returns root port mac address <p>(&quot;ifPhysAddress.1&quot;)</p> </dd> 
<dt>$l3-&gt;<b>router_ip()</b></dt> 
<dd>(&quot;ospfRouterId.0&quot;)</dd> 
<dt>$l3-&gt;<b>bgp_id()</b></dt> 
<dd>(&quot;bgpIdentifier.0&quot;) <p>Returns the BGP identifier of the local system</p> </dd> 
<dt>$l3-&gt;<b>bgp_local_as()</b></dt> 
<dd>Returns the local autonomous system number <p>(&quot;bgpLocalAs.0&quot;)</p> </dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$l3-&gt;<b>model()</b></dt> 
<dd>Tries to reference $l3-&gt;<b>id()</b> to one of the product MIBs listed above <p>Removes 'cisco' from cisco devices for readability.</p> </dd> 
<dt>$l3-&gt;<b>serial()</b></dt> 
<dd>Returns a serial number if found from <i>ENTITY-MIB</i> and <i>OLD-CISCO-</i>... MIB.</dd> 
<dt>$l3-&gt;<b>vendor()</b></dt> 
<dd>Tries to cull a Vendor name from &quot;sysDescr&quot;</dd> 
<dt>$l3-&gt;<b>root_ip()</b></dt> 
<dd>Returns the primary IP used to communicate with the device. Returns the first found: OSPF Router ID (&quot;ospfRouterId&quot;) or any OSPF Host IP Address (&quot;ospfHostIpAddress&quot;).</dd>
</dl> <h3>Globals imported from SNMP::Info</h3>
<p>See &quot;USAGE&quot; in SNMP::Info for details.</p> <h3>Global Methods imported from SNMP::Info::Bridge</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Bridge for details.</p> <h3>Global Methods imported from SNMP::Info::EtherLike</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::EtherLike for details.</p> <h3>Global Methods imported from SNMP::Info::Entity</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Entity for details.</p> <h3>Global Methods imported from SNMP::Info:PowerEthernet</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::PowerEthernet for details.</p> <h3>Global Methods imported from SNMP::Info::IPv6</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::IPv6 for details.</p> <h3>Global Methods imported from SNMP::Info::LLDP</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::LLDP for details.</p> <h3>Global Methods imported from SNMP::Info::DocsisHE</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::DocsisHE for details.</p> <h3>Global Methods imported from SNMP::Info::AdslLine</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::AdslLine for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$l3-&gt;<b>interfaces()</b></dt> 
<dd>Returns the map between SNMP Interface Identifier (iid) and physical port name. <p>Only returns those iids that have a description listed in $l3-&gt;<b>i_description()</b></p> </dd> 
<dt>$l3-&gt;<b>i_subinterfaces()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of &quot;ifIndex&quot;. These are the VLAN subinterfaces (&quot;l2vlan&quot; type) for the parent (&quot;ethernetCsmacd&quot; type) interface.  <pre>  Example:
  my $interfaces = $l3-&gt;interfaces();
  my $i_subs     = $l3-&gt;i_subinterfaces();
  foreach my $iid (sort keys %$interfaces) {
    my $port = $interfaces-&gt;{$iid};
    my $subs = join(',', sort(map {$interfaces-&gt;{$_}} @{$i_subs-&gt;{$iid}}));
    print &quot;Port: $port has subinterfaces: $subs\n&quot;;
  }
    </pre> </dd> 
<dt>$l3-&gt;<b>i_name()</b></dt> 
<dd>Returns reference to hash of iid to human set name. <p>Defaults to &quot;ifName&quot;, but checks for an &quot;ifAlias&quot;</p> </dd> 
<dt>$l3-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash of iid to current link duplex setting. <p>Maps $l3-&gt;<b>el_index()</b> to $l3-&gt;el_duplex, then culls out full,half, or auto and sets the map to that value.</p> <p>See SNMP::Info::EtherLike for the <b>el_index()</b> and <b>el_duplex()</b> methods.</p> </dd>
</dl> <h3><i>IP-MIB</i> Arp Cache Table (&quot;ipNetToMediaTable&quot;)</h3>
<dl> 
<dt>$l3-&gt;<b>at_index()</b></dt> 
<dd>Returns reference to hash. Maps ARP table entries to Interface IIDs <p>(&quot;ipNetToMediaIfIndex&quot;)</p> <p>If the device doesn't support &quot;ipNetToMediaIfIndex&quot;, this will try the deprecated &quot;atIfIndex&quot;.</p> </dd> 
<dt>$l3-&gt;<b>at_paddr()</b></dt> 
<dd>Returns reference to hash. Maps ARP table entries to MAC addresses. <p>(&quot;ipNetToMediaPhysAddress&quot;)</p> <p>If the device doesn't support &quot;ipNetToMediaPhysAddress&quot;, this will try the deprecated &quot;atPhysAddress&quot;.</p> </dd> 
<dt>$l3-&gt;<b>at_netaddr()</b></dt> 
<dd>Returns reference to hash. Maps ARP table entries to IP addresses. <p>(&quot;ipNetToMediaNetAddress&quot;)</p> <p>If the device doesn't support &quot;ipNetToMediaNetAddress&quot;, this will try the deprecated &quot;atNetAddress&quot;.</p> </dd>
</dl> <h3>ARP Cache Entries</h3>
<p>The &quot;atTable&quot; has been deprecated since 1991. You should never need to use these methods. See &quot;ipNetToMediaTable&quot; above.</p>
<dl> 
<dt>$l3-&gt;<b>old_at_index()</b></dt> 
<dd>Returns reference to map of IID to Arp Cache Entry <p>(&quot;atIfIndex&quot;)</p> </dd> 
<dt>$l3-&gt;<b>old_at_paddr()</b></dt> 
<dd>Returns reference to hash of Arp Cache Entries to MAC address <p>(&quot;atPhysAddress&quot;)</p> </dd> 
<dt>$l3-&gt;<b>old_at_netaddr()</b></dt> 
<dd>Returns reference to hash of Arp Cache Entries to IP Address <p>(&quot;atNetAddress&quot;)</p> </dd>
</dl> <h3>BGP Peer Table (&quot;bgpPeerTable&quot;)</h3>
<dl> 
<dt>$l3-&gt;<b>bgp_peers()</b></dt> 
<dd>Returns reference to hash of BGP peer to local IP address <p>(&quot;bgpPeerLocalAddr&quot;)</p> </dd> 
<dt>$l3-&gt;<b>bgp_peer_id()</b></dt> 
<dd>Returns reference to hash of BGP peer to BGP peer identifier <p>(&quot;bgpPeerIdentifier&quot;)</p> </dd> 
<dt>$l3-&gt;<b>bgp_peer_state()</b></dt> 
<dd>Returns reference to hash of BGP peer to BGP peer state <p>(&quot;bgpPeerState&quot;)</p> </dd> 
<dt>$l3-&gt;<b>bgp_peer_as()</b></dt> 
<dd>Returns reference to hash of BGP peer to BGP peer autonomous system number <p>(&quot;bgpPeerRemoteAs&quot;)</p> </dd> 
<dt>$l3-&gt;<b>bgp_peer_addr()</b></dt> 
<dd>Returns reference to hash of BGP peer to BGP peer IP address <p>(&quot;bgpPeerRemoteAddr&quot;)</p> </dd> 
<dt>$l3-&gt;<b>bgp_peer_fsm_est_trans()</b></dt> 
<dd>Returns reference to hash of BGP peer to the total number of times the BGP FSM transitioned into the established state <p>(&quot;bgpPeerFsmEstablishedTransitions&quot;)</p> </dd> 
<dt>$l3-&gt;<b>bgp_peer_in_tot_msgs()</b></dt> 
<dd>Returns reference to hash of BGP peer to the total number of messages received from the remote peer on this connection <p>(&quot;bgpPeerInTotalMessages&quot;)</p> </dd> 
<dt>$l3-&gt;<b>bgp_peer_in_upd_el_time()</b></dt> 
<dd>Returns reference to hash of BGP peer to the elapsed time in seconds since the last BGP UPDATE message was received from the peer. <p>(&quot;bgpPeerInUpdateElapsedTime&quot;)</p> </dd> 
<dt>$l3-&gt;<b>bgp_peer_in_upd()</b></dt> 
<dd>Returns reference to hash of BGP peer to the number of BGP UPDATE messages received on this connection <p>(&quot;bgpPeerInUpdates&quot;)</p> </dd> 
<dt>$l3-&gt;<b>bgp_peer_out_tot_msgs()</b></dt> 
<dd>Returns reference to hash of BGP peer to the total number of messages transmitted to the remote peer on this connection <p>(&quot;bgpPeerOutTotalMessages&quot;)</p> </dd> 
<dt>$l3-&gt;<b>bgp_peer_out_upd()</b></dt> 
<dd>Returns reference to hash of BGP peer to the number of BGP UPDATE messages transmitted on this connection <p>(&quot;bgpPeerOutUpdates&quot;)</p> </dd>
</dl> <h3>OSPF Interface Table (&quot;ospfIfTable&quot;)</h3>
<dl> 
<dt>$l3-&gt;<b>ospf_if_ip()</b></dt> 
<dd>Returns reference to hash of OSPF interface IP addresses <p>(&quot;ospfIfIpAddress&quot;)</p> </dd> 
<dt>$l3-&gt;<b>ospf_if_area()</b></dt> 
<dd>Returns reference to hash of the OSPF area to which the interfaces connect <p>(&quot;ospfIfAreaId&quot;)</p> </dd> 
<dt>$l3-&gt;<b>ospf_if_type()</b></dt> 
<dd>Returns reference to hash of the OSPF interfaces' type <p>(&quot;ospfIfType&quot;)</p> </dd> 
<dt>$l3-&gt;<b>ospf_if_hello()</b></dt> 
<dd>Returns reference to hash of the OSPF interfaces' hello interval <p>(&quot;ospfIfHelloInterval&quot;)</p> </dd> 
<dt>$l3-&gt;<b>ospf_if_dead()</b></dt> 
<dd>Returns reference to hash of the OSPF interfaces' dead interval <p>(&quot;ospfIfRtrDeadInterval&quot;)</p> </dd> 
<dt>$l3-&gt;<b>ospf_if_admin()</b></dt> 
<dd>Returns reference to hash of the OSPF interfaces' administrative status <p>(&quot;ospfIfAdminStat&quot;)</p> </dd> 
<dt>$l3-&gt;<b>ospf_if_state()</b></dt> 
<dd>Returns reference to hash of the OSPF interfaces' state <p>(&quot;ospfIfState&quot;)</p> </dd>
</dl> <h3>OSPF Neighbor Table (&quot;ospfNbrTable&quot;)</h3>
<dl> 
<dt>$l3-&gt;<b>ospf_peers()</b></dt> 
<dd>Returns reference to hash of IP addresses the neighbor is using in its IP Source Addresses <p>(&quot;ospfNbrIpAddr&quot;)</p> </dd> 
<dt>$l3-&gt;<b>ospf_peer_id()</b></dt> 
<dd>Returns reference to hash of neighbor Router IDs <p>(&quot;ospfNbrRtrId&quot;)</p> </dd> 
<dt>$l3-&gt;<b>ospf_peer_state()</b></dt> 
<dd>Returns reference to hash of state of the relationship with the neighbor routers <p>(&quot;ospfNbrState&quot;)</p> </dd>
</dl> <h3>IS-IS Circuit Table</h3>
<dl> 
<dt>$l3-&gt;<b>isis_circ_if_idx()</b></dt> 
<dd>Returns reference to hash of the interface index associated with the IS-IS circuit (&quot;isisCircIfIndex&quot;)</dd> 
<dt>$l3-&gt;<b>isis_circ_admin()</b></dt> 
<dd>Returns reference to hash of the IS-IS circuit's admin status <p>(&quot;isisCircAdminState&quot;)</p> </dd> 
<dt>$l3-&gt;<b>isis_circ_type()</b></dt> 
<dd>Returns reference to hash of the IS-IS circuit's type <p>(&quot;isisCircType&quot;)</p> </dd> 
<dt>$l3-&gt;<b>isis_circ_level_type()</b></dt> 
<dd>Returns reference to hash of the IS-IS circuit's level <p>(&quot;isisCircLevelType&quot;)</p> </dd>
</dl> <h3>IS-IS Adjacency Table</h3>
<dl> 
<dt>$l3-&gt;<b>isis_adj_id()</b></dt> 
<dd>Returns reference to hash of the peer id of adjacencies. <p>(&quot;isisISAdjNeighSysID&quot;)</p> </dd> 
<dt>$l3-&gt;<b>isis_adj_type()</b></dt> 
<dd>Returns reference to hash of the type of adjacencies (Level 1 Intermediate System, Level 2 Intermediate System, Level 1+2 Intermediate System, unknown) <p>(&quot;isisISAdjNeighSysType&quot;)</p> </dd> 
<dt>$l3-&gt;<b>isis_adj_usage()</b></dt> 
<dd>Returns reference to hash of the type of adjacencies in use (undefined, Level 1, Level 2, Level1+2) <p>(&quot;isisISAdjNeighUsage&quot;)</p> </dd> 
<dt>$l3-&gt;<b>isis_adj_ip_type()</b></dt> 
<dd>Returns reference to hash of type of address (IPv4, IPv6, etc) on adjacencies. <p>(&quot;isisISAdjIPAddrType&quot;)</p> </dd> 
<dt>$l3-&gt;<b>isis_adj()</b></dt> 
<dd>Returns reference to hash of addresses (IPv4, IPv6, etc) on adjacencies. Note this returns hash-strings, for IPs, use $l3-&gt;<b>isis_peers()</b> <p>(&quot;isisISAdjIPAddrAddress&quot;)</p> </dd> 
<dt>$l3-&gt;<b>isis_peers()</b></dt> 
<dd>Returns reference to hash of addresses (IPv4, IPv6) on adjacencies. Convert hash strings from isis_adj to proper IP (v4 and v6) formatting.</dd>
</dl> <h3>Table Methods imported from SNMP::Info</h3>
<p>See &quot;USAGE&quot; in SNMP::Info for details.</p> <h3>Table Methods imported from SNMP::Info::Bridge</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Bridge for details.</p> <h3>Table Methods imported from SNMP::Info::EtherLike</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::EtherLike for details.</p> <h3>Table Methods imported from SNMP::Info::Entity</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Entity for details.</p> <h3>Table Methods imported from SNMP::Info::PowerEthernet</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::PowerEthernet for details.</p> <h3>Table Methods imported from SNMP::Info::IPv6</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::IPv6 for details.</p> <h3>Table Methods imported from SNMP::Info::LLDP</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::LLDP for details.</p> <h3>Table Methods imported from SNMP::Info::DocsisHE</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::DocsisHE for details.</p> <h3>Table Methods imported from SNMP::Info::AdslLine</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::AdslLine for details.</p>
