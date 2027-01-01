---
title: "SNMP::Info::CiscoVTP(3)"
name: "snmp-info-ciscovtp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscovtp/"
description: "SNMP::Info::CiscoVTP – SNMP Interface to Cisco's VLAN Management MIBs"
---

<p>SNMP::Info::CiscoVTP – SNMP Interface to Cisco's VLAN Management MIBs</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $vtp = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $vtp-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::CiscoVTP is a subclass of SNMP::Info that provides information about a Cisco device's VLAN and VTP Domain membership.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-VTP-MIB</i></dt> 
 
<dt><i>CISCO-VLAN-MEMBERSHIP-MIB</i></dt> 
 
<dt><i>CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<dl> 
<dt>$vtp-&gt;<b>vtp_version()</b></dt> 
<dd>(&quot;vtpVersion&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_maxstore()</b></dt> 
<dd>(&quot;vtpMaxVlanStorage&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_notify()</b></dt> 
<dd>(&quot;vtpNotificationsEnabled&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_notify_create()</b></dt> 
<dd>(&quot;vtpVlanCreatedNotifEnabled&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_notify_delete()</b></dt> 
<dd>(&quot;vtpVlanDeletedNotifEnabled&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_set_serial()</b></dt> 
<dd>(&quot;vlanTrunkPortSetSerialNo&quot;)</dd>
</dl> <h2>TABLE METHODS</h2>
<p>Your device will only implement a subset of these methods.</p>
<dl> 
<dt>$vtp-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and assigned VLAN ID for access ports and the default VLAN ID for trunk ports.</dd> 
<dt>$vtp-&gt;<b>i_untagged()</b></dt> 
<dd>An alias for &quot;i_vlan&quot;.</dd> 
<dt>$vtp-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of enabled VLAN list for the port.  <pre>  Example:
  my $interfaces = $vtp-&gt;interfaces();
  my $vlans      = $vtp-&gt;i_vlan_membership();
  foreach my $iid (sort keys %$interfaces) {
    my $port = $interfaces-&gt;{$iid};
    my $vlan = join(',', sort(@{$vlans-&gt;{$iid}}));
    print &quot;Port: $port VLAN: $vlan\n&quot;;
  }
    </pre> </dd> 
<dt>$vtp-&gt;<b>i_subinterfaces()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of &quot;ifIndex&quot;. These are the VLAN subinterfaces (&quot;l2vlan&quot; type) for the parent (&quot;ethernetCsmacd&quot; type) interface.  <pre>  Example:
  my $interfaces = $vtp-&gt;interfaces();
  my $i_subs     = $vtp-&gt;i_subinterfaces();
  foreach my $iid (sort keys %$interfaces) {
    my $port = $interfaces-&gt;{$iid};
    my $subs = join(',', sort(map {$interfaces-&gt;{$_}} @{$i_subs-&gt;{$iid}}));
    print &quot;Port: $port has subinterfaces: $subs\n&quot;;
  }
    </pre> </dd> 
<dt>$vtp-&gt;<b>i_vlan_membership_untagged()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the untagged egress list for the port.</dd>
</dl> <h3>VLAN Table (&quot;CISCO-VTP-MIB::vtpVlanTable&quot;)</h3>
<p>See &lt;ftp://ftp.cisco.com/pub/mibs/supportlists/wsc5000/wsc5000-communityIndexing.html&gt; for a good treaty of how to connect to the VLANs</p>
<dl> 
<dt>$vtp-&gt;<b>v_index()</b></dt> 
<dd>(&quot;vtpVlanIndex&quot;)</dd> 
<dt>$vtp-&gt;<b>v_state()</b></dt> 
<dd>(&quot;vtpVlanState&quot;)</dd> 
<dt>$vtp-&gt;<b>v_type()</b></dt> 
<dd>(&quot;vtpVlanType&quot;)</dd> 
<dt>$vtp-&gt;<b>v_name()</b></dt> 
<dd>(&quot;vtpVlanName&quot;)</dd> 
<dt>$vtp-&gt;<b>v_mtu()</b></dt> 
<dd>(&quot;vtpVlanMtu&quot;)</dd> 
<dt>$vtp-&gt;<b>v_said()</b></dt> 
<dd>(&quot;vtpVlanDot10Said&quot;)</dd> 
<dt>$vtp-&gt;<b>v_ring()</b></dt> 
<dd>(&quot;vtpVlanRingNumber&quot;)</dd> 
<dt>$vtp-&gt;<b>v_bridge()</b></dt> 
<dd>(&quot;vtpVlanBridgeNumber&quot;)</dd> 
<dt>$vtp-&gt;<b>v_stp()</b></dt> 
<dd>(&quot;vtpVlanStpType&quot;)</dd> 
<dt>$vtp-&gt;<b>v_parent()</b></dt> 
<dd>(&quot;vtpVlanParentVlan&quot;)</dd> 
<dt>$vtp-&gt;<b>v_trans1()</b></dt> 
<dd>(&quot;vtpVlanTranslationalVlan1&quot;)</dd> 
<dt>$vtp-&gt;<b>v_trans2()</b></dt> 
<dd>(&quot;vtpVlanTranslationalVlan2&quot;)</dd> 
<dt>$vtp-&gt;<b>v_btype()</b></dt> 
<dd>(&quot;vtpVlanBridgeType&quot;)</dd> 
<dt>$vtp-&gt;<b>v_hop_are()</b></dt> 
<dd>(&quot;vtpVlanAreHopCount&quot;)</dd> 
<dt>$vtp-&gt;<b>v_hop_ste()</b></dt> 
<dd>(&quot;vtpVlanSteHopCount&quot;)</dd> 
<dt>$vtp-&gt;<b>v_crf()</b></dt> 
<dd>(&quot;vtpVlanIsCRFBackup&quot;)</dd> 
<dt>$vtp-&gt;<b>v_type_ext()</b></dt> 
<dd>(&quot;vtpVlanTypeExt&quot;)</dd> 
<dt>$vtp-&gt;<b>v_if()</b></dt> 
<dd>(&quot;vtpVlanIfIndex&quot;)</dd>
</dl> <h3>VLAN Membership Table (&quot;CISCO-VLAN-MEMBERSHIP-MIB::vmMembershipTable&quot;)</h3>
<dl> 
<dt>$vtp-&gt;<b>i_vlan_type()</b></dt> 
<dd>Static, Dynamic, or multiVlan. <p>(&quot;vmVlanType&quot;)</p> </dd> 
<dt>$vtp-&gt;<b>i_vlan2()</b></dt> 
<dd>The VLAN that an access port is assigned to. <p>(&quot;vmVlan&quot;)</p> </dd> 
<dt>$vtp-&gt;<b>i_vlan_stat()</b></dt> 
<dd>Inactive, active, shutdown. <p>(&quot;vmPortStatus&quot;)</p> </dd> 
<dt>$vtp-&gt;<b>i_vlan_1()</b></dt> 
<dd>Each bit represents a VLAN. This is 0 through 1023 <p>(&quot;vmVlans&quot;)</p> </dd> 
<dt>$vtp-&gt;<b>i_vlan_2()</b></dt> 
<dd>Each bit represents a VLAN. This is 1024 through 2047 <p>(&quot;vmVlans2k&quot;)</p> </dd> 
<dt>$vtp-&gt;<b>i_vlan_3()</b></dt> 
<dd>Each bit represents a VLAN. This is 2048 through 3071 <p>(&quot;vmVlans3k&quot;)</p> </dd> 
<dt>$vtp-&gt;<b>i_vlan_4()</b></dt> 
<dd>Each bit represents a VLAN. This is 3072 through 4095 <p>(&quot;vmVlans4k&quot;)</p> </dd>
</dl> <h3>VLAN Membership Voice VLAN Table (&quot;CISCO-VLAN-MEMBERSHIP-MIB::vmVoiceVlanTable&quot;)</h3>
<dl> 
<dt>$vtp-&gt;<b>i_voice_vlan()</b></dt> 
<dd>(&quot;vmVoiceVlanId&quot;)</dd>
</dl> <h3>Management Domain Table (&quot;CISCO-VTP-MIB::managementDomainTable&quot;)</h3>
<dl> 
<dt>$vtp-&gt;<b>vtp_d_name()</b></dt> 
<dd>(&quot;managementDomainName&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_d_mode()</b></dt> 
<dd>(&quot;managementDomainLocalMode&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_d_rev()</b></dt> 
<dd>(&quot;managementDomainConfigRevNumber&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_d_updater()</b></dt> 
<dd>(&quot;managementDomainLastUpdater&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_d_last()</b></dt> 
<dd>(&quot;managementDomainLastChange&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_d_status()</b></dt> 
<dd>(&quot;managementDomainRowStatus&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_d_tftp()</b></dt> 
<dd>(&quot;managementDomainTftpServer&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_d_tftp_path()</b></dt> 
<dd>(&quot;managementDomainTftpPathname&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_d_pruning()</b></dt> 
<dd>(&quot;managementDomainPruningState&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_d_ver()</b></dt> 
<dd>(&quot;managementDomainVersionInUse&quot;)</dd>
</dl> <h3>VLAN Trunk Port Table (&quot;CISCO-VTP-MIB::vlanTrunkPortTable&quot;)</h3>
<dl> 
<dt>$vtp-&gt;<b>vtp_trunk_mgmt_dom()</b></dt> 
<dd>(&quot;vlanTrunkPortManagementDomain&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_encaps_t()</b></dt> 
<dd>(&quot;vlanTrunkPortEncapsulationType&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_vlans()</b></dt> 
<dd>(&quot;vlanTrunkPortVlansEnabled&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_vlans_2k()</b></dt> 
<dd>(&quot;vlanTrunkPortVlansEnabled2k&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_vlans_3k()</b></dt> 
<dd>(&quot;vlanTrunkPortVlansEnabled3k&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_vlans_4k()</b></dt> 
<dd>(&quot;vlanTrunkPortVlansEnabled4k&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_native()</b></dt> 
<dd>(&quot;vlanTrunkPortNativeVlan&quot;)</dd> 
<dt>$vtp-&gt;<b>i_pvid()</b></dt> 
<dd>(&quot;vlanTrunkPortNativeVlan&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_rstat()</b></dt> 
<dd>(&quot;vlanTrunkPortRowStatus&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_dyn()</b></dt> 
<dd>(&quot;vlanTrunkPortDynamicState&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_dyn_stat()</b></dt> 
<dd>(&quot;vlanTrunkPortDynamicStatus&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_vtp()</b></dt> 
<dd>(&quot;vlanTrunkPortVtpEnabled&quot;)</dd> 
<dt>$vtp-&gt;<b>vtp_trunk_encaps()</b></dt> 
<dd>(&quot;vlanTrunkPortEncapsulationOperType&quot;)</dd>
</dl> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt>$vtp-&gt;set_i_vlan ( vlan, ifIndex )</dt> 
<dd>Changes an access (untagged) port VLAN, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;. This method should only be used on end station (non-trunk) ports.  <pre>  Example:
  my %if_map = reverse %{$vtp-&gt;interfaces()};
  $vtp-&gt;set_i_vlan('2', $if_map{'FastEthernet0/1'})
    or die &quot;Couldn't change port VLAN. &quot;,$vtp-&gt;error(1);
    </pre> </dd> 
<dt>$vtp-&gt;set_i_pvid ( pvid, ifIndex )</dt> 
<dd>Sets port default VLAN, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;. This method should only be used on trunk ports.  <pre>  Example:
  my %if_map = reverse %{$vtp-&gt;interfaces()};
  $vtp-&gt;set_i_pvid('2', $if_map{'FastEthernet0/1'})
    or die &quot;Couldn't change port default VLAN. &quot;,$vtp-&gt;error(1);
    </pre> </dd> 
<dt>$vtp-&gt;set_i_untagged ( vlan, ifIndex )</dt> 
<dd>This method attempts to work out whether the port referenced by ifIndex is trunking, and if so will return the value of &quot;set_i_pvid&quot;. Otherwise, the value of &quot;set_i_vlan&quot; is returned.</dd> 
<dt>$vtp-&gt;set_add_i_vlan_tagged ( vlan, ifIndex )</dt> 
<dd>Adds the VLAN to the enabled VLANs list of the port, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;.  <pre>  Example:
  my %if_map = reverse %{$vtp-&gt;interfaces()};
  $vtp-&gt;set_add_i_vlan_tagged('2', $if_map{'FastEthernet0/1'})
    or die &quot;Couldn't add port to egress list. &quot;,$vtp-&gt;error(1);
    </pre> </dd> 
<dt>$vtp-&gt;set_remove_i_vlan_tagged ( vlan, ifIndex )</dt> 
<dd>Removes the VLAN from the enabled VLANs list of the port, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;.  <pre>  Example:
  my %if_map = reverse %{$vtp-&gt;interfaces()};
  $vtp-&gt;set_remove_i_vlan_tagged('2', $if_map{'FastEthernet0/1'})
    or die &quot;Couldn't add port to egress list. &quot;,$vtp-&gt;error(1);
    </pre> </dd>
</dl>
