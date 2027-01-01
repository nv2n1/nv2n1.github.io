---
title: "SNMP::Info::Layer3::Extreme(3)"
name: "snmp-info-layer3-extreme"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-extreme/"
description: "SNMP::Info::Layer3::Extreme – Perl5 Interface to Extreme Network Devices"
---

<p>SNMP::Info::Layer3::Extreme – Perl5 Interface to Extreme Network Devices</p> <h2>AUTHOR</h2>
<p>Eric Miller, Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $extreme = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $extreme-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from an Extreme device through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::MAU</dt> 
 
<dt>SNMP::Info::EDP</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>EXTREME-BASE-MIB</i></dt> 
 
<dt><i>EXTREME-SYSTEM-MIB</i></dt> 
 
<dt><i>EXTREME-FDB-MIB</i></dt> 
 
<dt><i>EXTREME-VLAN-MIB</i></dt> 
 
<dt><i>EXTREME-POE-MIB</i></dt> 
 
<dt><i>EXTREME-STP-EXTENSIONS-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See classes listed above for their required MIBs.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$extreme-&gt;<b>model()</b></dt> 
<dd>Returns model type. Checks $extreme-&gt;<b>id()</b> against the <i>EXTREME-BASE-MIB</i>.</dd> 
<dt>$extreme-&gt;<b>vendor()</b></dt> 
<dd>Returns &quot;extreme&quot;</dd> 
<dt>$extreme-&gt;<b>os()</b></dt> 
<dd>Returns &quot;xos&quot; or &quot;extremeware&quot; depending on <b>description()</b></dd> 
<dt>$extreme-&gt;<b>os_ver()</b></dt> 
<dd>Parses device operating system version from <b>description()</b></dd> 
<dt>$extreme-&gt;<b>serial()</b></dt> 
<dd>Returns serial number <p>(&quot;extremeSystemID&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>temp()</b></dt> 
<dd>Returns system temperature <p>(&quot;extremeCurrentTemperature&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>ps1_status()</b></dt> 
<dd>Returns status of power supply 1 <p>(&quot;extremePowerSupplyStatus.1&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>ps2_status()</b></dt> 
<dd>Returns status of power supply 2 <p>(&quot;extremePowerSupplyStatus.2&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>fan()</b></dt> 
<dd>Returns fan status <p>(&quot;extremeFanOperational.1&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>mac()</b></dt> 
<dd>Returns base mac <p>(&quot;dot1dBaseBridgeAddress&quot;)</p> </dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Globals imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h3>Globals imported from SNMP::Info::EDP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::EDP for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$extreme-&gt;<b>interfaces()</b></dt> 
<dd>Returns a mapping between the Interface Table Index (iid) and the physical port name.</dd> 
<dt>$extreme-&gt;<b>i_duplex()</b></dt> 
<dd>Parses mau_index and mau_link to return the duplex information for interfaces.</dd> 
<dt>$extreme-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Parses &quot;mac_index&quot;,&quot;mau_autostat&quot;,&quot;mau_type_admin&quot; in order to find the admin duplex setting for all the interfaces. <p>Returns either (auto,full,half).</p> </dd> 
<dt>$extreme-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash. Increments value of IID if port is to be ignored. <p>Ignores VLAN meta interfaces and loopback</p> </dd> 
<dt>$extreme-&gt;<b>fw_mac()</b></dt> 
<dd>(&quot;extremeFdbMacFdbMacAddress&quot;)</dd> 
<dt>$extreme-&gt;<b>fw_port()</b></dt> 
<dd>(&quot;extremeFdbMacFdbPortIfIndex&quot;)</dd> 
<dt>$extreme-&gt;<b>fw_status()</b></dt> 
<dd>(&quot;extremeFdbMacFdbStatus&quot;)</dd> 
<dt>$extreme-&gt;<b>lldp_if()</b></dt> 
<dd>Returns the mapping to the SNMP Interface Table. Extreme LLDP uses the bridge index rather than ifIndex.</dd> 
<dt>$extreme-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the VLAN.</dd> 
<dt>$extreme-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the egress list for the port.  <pre>  Example:
  my $interfaces = $extreme-&gt;interfaces();
  my $vlans      = $extreme-&gt;i_vlan_membership();
  foreach my $iid (sort keys %$interfaces) {
    my $port = $interfaces-&gt;{$iid};
    my $vlan = join(',', sort(@{$vlans-&gt;{$iid}}));
    print &quot;Port: $port VLAN: $vlan\n&quot;;
  }
    </pre> </dd> 
<dt>$extreme-&gt;<b>i_vlan_membership_untagged()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the untagged egress list for the port.</dd> 
<dt>$extreme-&gt;<b>v_index()</b></dt> 
<dd>Returns VLAN IDs</dd> 
<dt>$extreme-&gt;<b>v_name()</b></dt> 
<dd>Returns VLAN names <p>(&quot;extremeVlanIfDescr&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>bp_index()</b></dt> 
<dd>Returns reference to hash of bridge port table entries map back to interface identifier (iid) <p>Returns (&quot;ifIndex&quot;) for both key and value since we're using <i>EXTREME-FDB-MIB</i> rather than <i>BRIDGE-MIB</i>.</p> </dd> 
<dt>$extreme-&gt;<b>peth_port_power()</b></dt> 
<dd>Power supplied by PoE ports, in milliwatts <p>(&quot;extremePethPortMeasuredPower&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>peth_power_watts()</b></dt> 
<dd>The configured maximum amount of in-line power available to the slot. <p>(&quot;extremePethSlotPowerLimit&quot;)</p> </dd>
</dl> <h3>Spanning Tree Instance Globals</h3>
<dl> 
<dt>$extreme-&gt;<b>stp_i_mac()</b></dt> 
<dd>Returns the MAC extracted from (&quot;extremeStpDomainBridgeId&quot;).</dd> 
<dt>$extreme-&gt;<b>stp_i_id()</b></dt> 
<dd>Returns the unique identifier of the STP domain. <p>(&quot;extremeStpDomainStpdInstance&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>stp_i_time()</b></dt> 
<dd>Returns time since last topology change detected. (100ths/second) <p>(&quot;extremeStpDomainTimeSinceTopologyChange&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>stp_i_time()</b></dt> 
<dd>Returns time since last topology change detected. (100ths/second) <p>(&quot;extremeStpDomainTimeSinceTopologyChange&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>stp_i_time()</b></dt> 
<dd>Returns the total number of topology changes detected. <p>(&quot;extremeStpDomainTopChanges&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>stp_i_root()</b></dt> 
<dd>Returns root of STP. <p>(&quot;extremeStpDomainDesignatedRoot&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>stp_i_root_port()</b></dt> 
<dd>Returns the port number of the port that offers the lowest cost path to the root bridge. <p>(&quot;extremeStpDomainRootPortIfIndex&quot;)</p> </dd> 
<dt>$extreme-&gt;<b>stp_i_priority()</b></dt> 
<dd>Returns the port number of the port that offers the lowest cost path to the root bridge. <p>(&quot;extremeStpDomainBridgePriority&quot;)</p> </dd>
</dl> <h3>Spanning Tree Protocol Port Table</h3>
<dl> 
<dt>$extreme-&gt;<b>stp_p_id()</b></dt> 
<dd>(&quot;extremeStpPortPortIfIndex&quot;)</dd> 
<dt>$extreme-&gt;<b>stp_p_stg_id()</b></dt> 
<dd>(&quot;extremeStpDomainStpdInstance&quot;)</dd> 
<dt>$extreme-&gt;<b>stp_p_priority()</b></dt> 
<dd>(&quot;extremeStpPortPortPriority&quot;)</dd> 
<dt>$extreme-&gt;<b>stp_p_state()</b></dt> 
<dd>(&quot;extremeStpPortPortState&quot;)</dd> 
<dt>$extreme-&gt;<b>stp_p_cost()</b></dt> 
<dd>(&quot;extremeStpPortPathCost&quot;)</dd> 
<dt>$extreme-&gt;<b>stp_p_root()</b></dt> 
<dd>(&quot;extremeStpPortDesignatedRoot&quot;)</dd> 
<dt>$extreme-&gt;<b>stp_p_bridge()</b></dt> 
<dd>(&quot;extremeStpPortDesignatedBridge&quot;)</dd> 
<dt>$extreme-&gt;<b>stp_p_port()</b></dt> 
<dd>(&quot;extremeStpPortDesignatedPort&quot;)</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p> <h3>Table Methods imported from SNMP::Info::EDP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::EDP for details.</p> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt>$extreme-&gt;set_i_vlan ( vlan, ifIndex )</dt> 
<dd>Changes an access (untagged) port VLAN, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;. This method should only be used on end station (non-trunk) ports.  <pre>  Example:
  my %if_map = reverse %{$extreme-&gt;interfaces()};
  $extreme-&gt;set_i_vlan('2', $if_map{'FastEthernet0/1'})
    or die &quot;Couldn't change port VLAN. &quot;,$extreme-&gt;error(1);
    </pre> </dd> 
<dt>$extreme-&gt;set_i_pvid ( pvid, ifIndex )</dt> 
<dd>Sets port default VLAN, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;. This method should only be used on trunk ports.  <pre>  Example:
  my %if_map = reverse %{$extreme-&gt;interfaces()};
  $extreme-&gt;set_i_pvid('2', $if_map{'FastEthernet0/1'})
    or die &quot;Couldn't change port default VLAN. &quot;,$extreme-&gt;error(1);
    </pre> </dd> 
<dt>$extreme-&gt;set_add_i_vlan_tagged ( vlan, ifIndex )</dt> 
<dd>Adds the VLAN to the enabled VLANs list of the port, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;.  <pre>  Example:
  my %if_map = reverse %{$extreme-&gt;interfaces()};
  $extreme-&gt;set_add_i_vlan_tagged('2', $if_map{'FastEthernet0/1'})
    or die &quot;Couldn't add port to egress list. &quot;,$extreme-&gt;error(1);
    </pre> </dd> 
<dt>$extreme-&gt;set_remove_i_vlan_tagged ( vlan, ifIndex )</dt> 
<dd>Removes the VLAN from the enabled VLANs list of the port, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;.  <pre>  Example:
  my %if_map = reverse %{$extreme-&gt;interfaces()};
  $extreme-&gt;set_remove_i_vlan_tagged('2', $if_map{'FastEthernet0/1'})
    or die &quot;Couldn't add port to egress list. &quot;,$extreme-&gt;error(1);
    </pre> </dd>
</dl> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$extreme-&gt;<b>munge_power_stat()</b></dt> 
<dd>Removes 'present' and changes 'not' to 'Not' in the front of a string.</dd> 
<dt>$extreme-&gt;<b>munge_true_ok()</b></dt> 
<dd>Replaces 'true' with &quot;OK&quot; and 'false' with &quot;Not OK&quot;.</dd>
</dl>
