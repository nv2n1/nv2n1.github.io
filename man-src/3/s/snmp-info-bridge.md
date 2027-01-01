---
title: "SNMP::Info::Bridge(3)"
name: "snmp-info-bridge"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-bridge/"
description: "SNMP::Info::Bridge – SNMP Interface to SNMP data available through the BRIDGE-MIB (RFC1493)"
---

<p>SNMP::Info::Bridge – SNMP Interface to SNMP data available through the BRIDGE-MIB (RFC1493)</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> my $bridge = new SNMP::Info (
                             AutoSpecify =&gt; 1,
                             Debug       =&gt; 1,
                             DestHost    =&gt; 'switch',
                             Community   =&gt; 'public',
                             Version     =&gt; 2
                             );
 my $class = $bridge-&gt;class();
 print " Using device sub class : $class\n";
 # Grab Forwarding Tables
 my $interfaces = $bridge-&gt;interfaces();
 my $fw_mac     = $bridge-&gt;fw_mac();
 my $fw_port    = $bridge-&gt;fw_port();
 my $bp_index   = $bridge-&gt;bp_index();
 foreach my $fw_index (keys %$fw_mac){
    my $mac   = $fw_mac-&gt;{$fw_index};
    my $bp_id = $fw_port-&gt;{$fw_index};
    my $iid   = $bp_index-&gt;{$bp_id};
    my $port  = $interfaces-&gt;{$iid};
    print "Port:$port forwarding to $mac\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p><i>BRIDGE-MIB</i> is used by most Layer 2 devices, and holds information like the MAC Forwarding Table and Spanning Tree Protocol info.</p>
<p><i>Q-BRIDGE-MIB</i> holds 802.1q information -- VLANs and Trunking. Cisco tends not to use this MIB, but some proprietary ones. HP and some nicer vendors use this. This is from &quot;RFC2674_q&quot;.</p>
<p>Create or use a subclass of SNMP::Info that inherits this class. Do not use directly.</p>
<p>For debugging you can call <b>new()</b> directly as you would in SNMP::Info</p>

<pre> my $bridge = new SNMP::Info::Bridge(...);
</pre> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>BRIDGE-MIB</i></dt> 
 
<dt><i>Q-BRIDGE-MIB</i></dt> 
 
<dt><i>RSTP-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$bridge-&gt;<b>b_mac()</b></dt> 
<dd>Returns the MAC Address of the root bridge port <p>(&quot;dot1dBaseBridgeAddress&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>b_ports()</b></dt> 
<dd>Returns the number of ports in device <p>(&quot;dot1dBaseNumPorts&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>b_type()</b></dt> 
<dd>Returns the type of bridging this bridge can perform, transparent and/or source route. <p>(&quot;dot1dBaseType&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_ver()</b></dt> 
<dd>Returns what version of STP the device is running. <p>(&quot;dot1dStpProtocolSpecification&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_time()</b></dt> 
<dd>Returns time since last topology change detected. (100ths/second) <p>(&quot;dot1dStpTimeSinceTopologyChange&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_root()</b></dt> 
<dd>Returns root of STP. <p>(&quot;dot1dStpDesignatedRoot&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_vlans_max()</b></dt> 
<dd>Maximum number of VLANS supported on this device. <p>(&quot;dot1qMaxSupportedVlans&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_vlans()</b></dt> 
<dd>Current number of VLANs that are configured in this device. <p>(&quot;dot1qNumVlans&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_next_vlan_index()</b></dt> 
<dd>The next available value for &quot;dot1qVlanIndex&quot; of a local VLAN entry in &quot;dot1qVlanStaticTable&quot; <p>(&quot;dot1qNextFreeLocalVlanIndex&quot;)</p> </dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$bridge-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the PVID or default VLAN.</dd> 
<dt>$vtp-&gt;<b>i_untagged()</b></dt> 
<dd>An alias for &quot;i_vlan&quot;.</dd> 
<dt>$bridge-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the egress list for the port.  <pre>  Example:
  my $interfaces = $bridge-&gt;interfaces();
  my $vlans      = $bridge-&gt;i_vlan_membership();
  foreach my $iid (sort keys %$interfaces) {
    my $port = $interfaces-&gt;{$iid};
    my $vlan = join(',', sort(@{$vlans-&gt;{$iid}}));
    print &quot;Port: $port VLAN: $vlan\n&quot;;
  }
    </pre> </dd> 
<dt>$bridge-&gt;<b>i_vlan_membership_untagged()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the untagged egress list for the port.</dd> 
<dt>$bridge-&gt;<b>qb_i_vlan_t()</b></dt> 
<dd>Returns reference to hash: key = &quot;dot1dBasePort&quot;, value = either 'trunk' for tagged ports or the VLAN ID.</dd> 
<dt>$bridge-&gt;<b>qb_fdb_index()</b></dt> 
<dd>Returns reference to hash: key = FDB ID, value = VLAN ID.</dd> 
<dt>$bridge-&gt;<b>v_index()</b></dt> 
<dd>Returns VLAN IDs</dd>
</dl> <h3>Forwarding Table (&quot;dot1dTpFdbEntry&quot;)</h3>
<dl> 
<dt>$bridge-&gt;<b>fw_mac()</b></dt> 
<dd>Returns reference to hash of forwarding table MAC Addresses <p>(&quot;dot1dTpFdbAddress&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>fw_port()</b></dt> 
<dd>Returns reference to hash of forwarding table entries port interface identifier (iid) <p>(&quot;dot1dTpFdbPort&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>fw_status()</b></dt> 
<dd>Returns reference to hash of forwarding table entries status <p>(&quot;dot1dTpFdbStatus&quot;)</p> </dd>
</dl> <h3>Bridge Port Table (&quot;dot1dBasePortEntry&quot;)</h3>
<dl> 
<dt>$bridge-&gt;<b>bp_index()</b></dt> 
<dd>Returns reference to hash of bridge port table entries map back to interface identifier (iid) <p>(&quot;dot1dBasePortIfIndex&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>bp_port()</b></dt> 
<dd>Returns reference to hash of bridge port table entries for a port which (potentially) has the same value of &quot;dot1dBasePortIfIndex&quot; as another port on the same bridge, this object contains the name of an	object instance unique to this port. <p>(&quot;dot1dBasePortCircuit&quot;)</p> </dd>
</dl> <h3>Spanning Tree Instance Globals</h3>
<p>These are not part of a table, but return a hash reference to ease API compatibility with MST and PVST implementations indexed by a spanning tree instance id.</p>
<dl> 
<dt>$bridge-&gt;<b>stp_i_time()</b></dt> 
<dd>Returns time since last topology change detected. (100ths/second) <p>(&quot;dot1dStpTimeSinceTopologyChange&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_i_time()</b></dt> 
<dd>Returns the total number of topology changes detected. <p>(&quot;dot1dStpTopChanges&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_i_root()</b></dt> 
<dd>Returns root of STP. <p>(&quot;dot1dStpDesignatedRoot&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_i_root_port()</b></dt> 
<dd>Returns the port number of the port that offers the lowest cost path to the root bridge. <p>(&quot;dot1dStpRootPort&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_i_priority()</b></dt> 
<dd>Returns the port number of the port that offers the lowest cost path to the root bridge. <p>(&quot;dot1dStpPriority&quot;)</p> </dd>
</dl> <h3>Spanning Tree Protocol Table (&quot;dot1dStpPortTable&quot;)</h3>
<p>Descriptions are straight from <i>BRIDGE-MIB.my</i></p>
<dl> 
<dt>$bridge-&gt;<b>stp_p_id()</b></dt> 
<dd>&quot;The port number of the port for which this entry contains Spanning Tree Protocol management information.&quot; <p>(&quot;dot1dStpPort&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_p_priority()</b></dt> 
<dd>&quot;The value of the priority field which is contained in the first (in network byte order) octet of the (2 octet long) Port ID. The other octet of the Port ID is given by the value of &quot;dot1dStpPort&quot;.&quot; <p>(&quot;dot1dStpPortPriority&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_p_state()</b></dt> 
<dd>&quot;The port's current state as defined by application of the Spanning Tree Protocol. This state controls what action a port takes on reception of a frame. If the bridge has detected a port that is malfunctioning it will place that port into the <b>broken</b>(6) state. For ports which are disabled (see &quot;dot1dStpPortEnable&quot;), this object will have a value of <b>disabled</b>(1).&quot;  <pre> disabled(1)
 blocking(2)
 listening(3)
 learning(4)
 forwarding(5)
 broken(6)
    </pre> <p>(&quot;dot1dStpPortState&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_p_cost()</b></dt> 
<dd>&quot;The contribution of this port to the path cost of paths towards the spanning tree root which include this port. 802.1D-1990 recommends that the default value of this parameter be in inverse proportion to the speed of the attached LAN.&quot; <p>(&quot;dot1dStpPortPathCost&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_p_root()</b></dt> 
<dd>&quot;The unique Bridge Identifier of the Bridge recorded as the Root in the Configuration BPDUs transmitted by the Designated Bridge for the segment to which the port is attached.&quot; <p>(&quot;dot1dStpPortDesignatedRoot&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_p_bridge()</b></dt> 
<dd>&quot;The Bridge Identifier of the bridge which this port considers to be the Designated Bridge for this port's segment.&quot; <p>(&quot;dot1dStpPortDesignatedBridge&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>stp_p_port()</b></dt> 
<dd>(&quot;dot1dStpPortDesignatedPort&quot;) <p>&quot;The Port Identifier of the port on the Designated Bridge for this port's segment.&quot;</p> </dd> 
<dt>$bridge-&gt;<b>i_stp_port()</b></dt> 
<dd>Returns the mapping of (&quot;dot1dStpPortDesignatedPort&quot;) to the interface index (iid).</dd> 
<dt>$bridge-&gt;<b>i_stp_state()</b></dt> 
<dd>Returns the mapping of (&quot;dot1dStpPortState&quot;) to the interface index (iid).</dd> 
<dt>$bridge-&gt;<b>i_stp_id()</b></dt> 
<dd>Returns the mapping of (&quot;dot1dStpPort&quot;) to the interface index (iid).</dd> 
<dt>$bridge-&gt;<b>i_stp_bridge()</b></dt> 
<dd>Returns the mapping of (&quot;dot1dStpPortDesignatedBridge&quot;) to the interface index (iid).</dd>
</dl> <h3>Q-BRIDGE Port VLAN Table (&quot;dot1qPortVlanTable&quot;)</h3>
<dl> 
<dt>$bridge-&gt;<b>qb_i_vlan()</b></dt> 
<dd>The PVID, the VLAN ID assigned to untagged frames or Priority-Tagged frames received on this port. <p>(&quot;dot1qPvid&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_i_vlan_type()</b></dt> 
<dd>Either &quot;admitAll&quot; or &quot;admitOnlyVlanTagged&quot;. This is a good spot to find trunk ports. <p>(&quot;dot1qPortAcceptableFrameTypes&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_i_vlan_in_flt()</b></dt> 
<dd>When this is &quot;true&quot; the device will discard incoming frames for VLANs which do not include this Port in its Member set. When &quot;false&quot;, the port will accept all incoming frames. <p>(&quot;dot1qPortIngressFiltering&quot;)</p> </dd>
</dl> <h3>Q-BRIDGE VLAN Current Table (&quot;dot1qVlanCurrentTable&quot;)</h3>
<dl> 
<dt>$bridge-&gt;<b>qb_cv_egress()</b></dt> 
<dd>The set of ports which are assigned to the egress list for this VLAN. <p>(&quot;dot1qVlanCurrentEgressPorts&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_cv_untagged()</b></dt> 
<dd>The set of ports which should transmit egress packets for this VLAN as untagged. <p>(&quot;dot1qVlanCurrentUntaggedPorts&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_cv_stat()</b></dt> 
<dd>Status of the VLAN, other, permanent, or dynamicGvrp. <p>(&quot;dot1qVlanStatus&quot;)</p> </dd>
</dl> <h3>Q-BRIDGE VLAN Static Table (&quot;dot1qVlanStaticTable&quot;)</h3>
<dl> 
<dt>$bridge-&gt;<b>qb_v_name()</b></dt> 
<dd>Human-entered name for vlans. <p>(&quot;dot1qVlanStaticName&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_v_egress()</b></dt> 
<dd>The set of ports which are assigned to the egress list for this VLAN. <p>(&quot;dot1qVlanStaticEgressPorts&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_v_fbdn_egress()</b></dt> 
<dd>The set of ports which are prohibited from being included in the egress list for this VLAN. <p>(&quot;dot1qVlanForbiddenEgressPorts&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_v_untagged()</b></dt> 
<dd>The set of ports which should transmit egress packets for this VLAN as untagged. <p>(&quot;dot1qVlanStaticUntaggedPorts&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_v_stat()</b></dt> 
<dd>&quot;active&quot; ! <p>(&quot;dot1qVlanStaticRowStatus&quot;)</p> </dd>
</dl> <h3>Q-BRIDGE Filtering Database Table (&quot;dot1qFdbTable&quot;)</h3>
<dl> 
<dt>$bridge-&gt;<b>qb_fw_mac()</b></dt> 
<dd>Returns reference to hash of forwarding table MAC Addresses <p>(&quot;dot1qTpFdbAddress&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_fw_port()</b></dt> 
<dd>Returns reference to hash of forwarding table entries port interface identifier (iid) <p>(&quot;dot1qTpFdbPort&quot;)</p> </dd> 
<dt>$bridge-&gt;<b>qb_fw_vlan()</b></dt> 
<dd>Returns reference to hash of forwarding table entries VLAN ID</dd> 
<dt>$bridge-&gt;<b>qb_fw_status()</b></dt> 
<dd>Returns reference to hash of forwarding table entries status <p>(&quot;dot1qTpFdbStatus&quot;)</p> </dd>
</dl> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt>$bridge-&gt;set_i_vlan(vlan, ifIndex)</dt> 
<dd>Currently unsupported. Throws an error and returns.</dd> 
<dt>$bridge-&gt;set_i_untagged(vlan, ifIndex)</dt> 
<dd>An alias for &quot;set_i_vlan&quot;.</dd> 
<dt>$bridge-&gt;set_i_pvid(pvid, ifIndex)</dt> 
<dd>Currently unsupported. Throws an error and returns.</dd> 
<dt>$bridge-&gt;set_add_i_vlan_tagged(vlan, ifIndex)</dt> 
<dd>Currently unsupported. Throws an error and returns.</dd> 
<dt>$bridge-&gt;set_remove_i_vlan_tagged(vlan, ifIndex)</dt> 
<dd>Currently unsupported. Throws an error and returns.</dd>
</dl>
