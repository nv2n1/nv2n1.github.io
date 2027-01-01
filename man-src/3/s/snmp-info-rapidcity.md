---
title: "SNMP::Info::RapidCity(3)"
name: "snmp-info-rapidcity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-rapidcity/"
description: "SNMP::Info::RapidCity – SNMP Interface to the Avaya/Nortel RapidCity MIB"
---

<p>SNMP::Info::RapidCity – SNMP Interface to the Avaya/Nortel RapidCity MIB</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $rapidcity = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $rapidcity-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::RapidCity is a subclass of SNMP::Info that provides an interface to the &quot;RAPID-CITY&quot; MIB. This MIB is used across the Avaya/Nortel Ethernet Routing Switch and Ethernet Switch product lines (Formerly known as Passport, BayStack, and Accelar), as well as, the VSP 9000 and 7000 series.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>RAPID-CITY</i></dt> 
 
<dt><i>NORTEL-NETWORKS-RAPID-SPANNING-TREE-MIB</i></dt> 
 
<dt><i>NORTEL-NETWORKS-MULTIPLE-SPANNING-TREE-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$rapidcity-&gt;<b>rc_base_mac()</b></dt> 
<dd>(&quot;rc2kChassisBaseMacAddr&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_serial()</b></dt> 
<dd>(&quot;rcChasSerialNumber&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_ch_rev()</b></dt> 
<dd>(&quot;rcChasHardwareRevision&quot;)</dd> 
<dt>$rapidcity-&gt;<b>chassis()</b></dt> 
<dd>(&quot;rcChasType&quot;)</dd> 
<dt>$rapidcity-&gt;<b>slots()</b></dt> 
<dd>(&quot;rcChasNumSlots&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_virt_ip()</b></dt> 
<dd>(&quot;rcSysVirtualIpAddr&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_virt_mask()</b></dt> 
<dd>(&quot;rcSysVirtualNetMask&quot;)</dd> 
<dt>$rapidcity-&gt;<b>tftp_host()</b></dt> 
<dd>(&quot;rcTftpHost&quot;)</dd> 
<dt>$rapidcity-&gt;<b>tftp_file()</b></dt> 
<dd>(&quot;rcTftpFile&quot;)</dd> 
<dt>$rapidcity-&gt;<b>tftp_action()</b></dt> 
<dd>(&quot;rcTftpAction&quot;)</dd> 
<dt>$rapidcity-&gt;<b>tftp_result()</b></dt> 
<dd>(&quot;rcTftpResult&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$rapidcity-&gt;<b>serial()</b></dt> 
<dd>Returns serial number of the chassis</dd> 
<dt>$rapidcity-&gt;<b>stp_ver()</b></dt> 
<dd>Returns the particular STP version running on this device. <p>Values: &quot;nortelStpg&quot;, &quot;pvst&quot;, &quot;rstp&quot;, &quot;mstp&quot;, &quot;ieee8021d&quot;</p> <p>(&quot;rcSysSpanningTreeOperMode&quot;)</p> </dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$rapidcity-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex.</dd> 
<dt>$rapidcity-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of IIDs to admin duplex setting.</dd> 
<dt>$rapidcity-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the PVID or default VLAN.</dd> 
<dt>$rapidcity-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the egress list for the port.  <pre>  Example:
  my $interfaces = $rapidcity-&gt;interfaces();
  my $vlans      = $rapidcity-&gt;i_vlan_membership();
  foreach my $iid (sort keys %$interfaces) {
    my $port = $interfaces-&gt;{$iid};
    my $vlan = join(',', sort(@{$vlans-&gt;{$iid}}));
    print &quot;Port: $port VLAN: $vlan\n&quot;;
  }
    </pre> </dd> 
<dt>$rapidcity-&gt;<b>i_vlan_membership_untagged()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the untagged egress list for the port.</dd> 
<dt>$rapidcity-&gt;<b>v_index()</b></dt> 
<dd>Returns VLAN IDs <p>(&quot;rcVlanId&quot;)</p> </dd> 
<dt>$rapidcity-&gt;<b>agg_ports()</b></dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle (MLT) on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd> 
<dt>$rapidcity-&gt;<b>i_stp_state()</b></dt> 
<dd>Returns the mapping of (&quot;dot1dStpPortState&quot;) to the interface index (iid).</dd> 
<dt>$rapidcity-&gt;<b>mst_vlan2instance()</b></dt> 
<dd>Returns the mapping of VLAN to Spanning Tree Group (STG) instance in the form of a hash reference with key = VLAN id, value = STG instance <p>(&quot;rcVlanStgId&quot;)</p> </dd> 
<dt>$rapidcity-&gt;<b>i_bpduguard_enabled()</b></dt> 
<dd>Returns true or false depending on whether &quot;BpduGuard&quot; is enabled on a given port. Format is a hash reference with key = &quot;ifIndex&quot;, value = [true|false] <p>(&quot;rcPortBpduFilteringOperEnabled&quot;)</p> </dd>
</dl> <h3>RAPID-CITY Port Table (&quot;rcPortTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc_index()</b></dt> 
<dd>(&quot;rcPortIndex&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_duplex()</b></dt> 
<dd>(&quot;rcPortOperDuplex&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_duplex_admin()</b></dt> 
<dd>(&quot;rcPortAdminDuplex&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_speed_admin()</b></dt> 
<dd>(&quot;rcPortAdminSpeed&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_auto()</b></dt> 
<dd>(&quot;rcPortAutoNegotiate&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_alias()</b></dt> 
<dd>(&quot;rcPortName&quot;)</dd>
</dl> <h3>RAPID-CITY CPU Ethernet Port Table (&quot;rc2kCpuEthernetPortTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc_cpu_ifindex()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortIfIndex&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_cpu_admin()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortAdminStatus&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_cpu_oper()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortOperStatus&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_cpu_ip()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortAddr&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_cpu_mask()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortMask&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_cpu_auto()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortAutoNegotiate&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_cpu_duplex_admin()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortAdminDuplex&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_cpu_duplex()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortOperDuplex&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_cpu_speed_admin()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortAdminSpeed&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_cpu_speed_oper()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortOperSpeed&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_cpu_mac()</b></dt> 
<dd>(&quot;rc2kCpuEthernetPortMgmtMacAddr&quot;)</dd>
</dl> <h3>RAPID-CITY VLAN Port Table (&quot;rcVlanPortTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc_i_vlan_if()</b></dt> 
<dd>(&quot;rcVlanPortIndex&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_i_vlan_num()</b></dt> 
<dd>(&quot;rcVlanPortNumVlanIds&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_i_vlan()</b></dt> 
<dd>(&quot;rcVlanPortVlanIds&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_i_vlan_type()</b></dt> 
<dd>(&quot;rcVlanPortType&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_i_vlan_pvid()</b></dt> 
<dd>(&quot;rcVlanPortDefaultVlanId&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_i_vlan_tag()</b></dt> 
<dd>(&quot;rcVlanPortPerformTagging&quot;)</dd>
</dl> <h3>RAPID-CITY VLAN Table (&quot;rcVlanTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc_vlan_id()</b></dt> 
<dd>(&quot;rcVlanId&quot;)</dd> 
<dt>$rapidcity-&gt;<b>v_name()</b></dt> 
<dd>(&quot;rcVlanName&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_vlan_color()</b></dt> 
<dd>(&quot;rcVlanColor&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_vlan_if()</b></dt> 
<dd>(&quot;rcVlanIfIndex&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_vlan_stg()</b></dt> 
<dd>(&quot;rcVlanStgId&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_vlan_type()</b></dt> 
<dd>(&quot;rcVlanType&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_vlan_members()</b></dt> 
<dd>(&quot;rcVlanPortMembers&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_vlan_mac()</b></dt> 
<dd>(&quot;rcVlanMacAddress&quot;)</dd>
</dl> <h3>RAPID-CITY IP Address Table (&quot;rcIpAddrTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc_ip_index()</b></dt> 
<dd>(&quot;rcIpAdEntIfIndex&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_ip_addr()</b></dt> 
<dd>(&quot;rcIpAdEntAddr&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_ip_type()</b></dt> 
<dd>(&quot;rcIpAdEntIfType&quot;)</dd>
</dl> <h3>RAPID-CITY Chassis Fan Table (&quot;rcChasFanTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc_fan_op()</b></dt> 
<dd>(&quot;rcChasFanOperStatus&quot;)</dd>
</dl> <h3>RAPID-CITY Power Supply Table (&quot;rcChasPowerSupplyTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc_ps_op()</b></dt> 
<dd>(&quot;rcChasPowerSupplyOperStatus&quot;)</dd>
</dl> <h3>RAPID-CITY Power Supply Detail Table (&quot;rcChasPowerSupplyDetailTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc_ps_type()</b></dt> 
<dd>(&quot;rcChasPowerSupplyDetailType&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_ps_serial()</b></dt> 
<dd>(&quot;rcChasPowerSupplyDetailSerialNumber&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_ps_rev()</b></dt> 
<dd>(&quot;rcChasPowerSupplyDetailHardwareRevision&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_ps_part()</b></dt> 
<dd>(&quot;rcChasPowerSupplyDetailPartNumber&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_ps_detail()</b></dt> 
<dd>(&quot;rcChasPowerSupplyDetailDescription&quot;)</dd>
</dl> <h3>RAPID-CITY Card Table (&quot;rcCardTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc_c_type()</b></dt> 
<dd>(&quot;rcCardType&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_c_serial()</b></dt> 
<dd>(&quot;rcCardSerialNumber&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_c_rev()</b></dt> 
<dd>(&quot;rcCardHardwareRevision&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc_c_part()</b></dt> 
<dd>(&quot;rcCardPartNumber&quot;)</dd>
</dl> <h3>RAPID-CITY 2k Card Table (&quot;rc2kCardTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc2k_c_ftype()</b></dt> 
<dd>(&quot;rc2kCardFrontType&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_fdesc()</b></dt> 
<dd>(&quot;rc2kCardFrontDescription&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_fserial()</b></dt> 
<dd>(&quot;rc2kCardFrontSerialNum&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_frev()</b></dt> 
<dd>(&quot;rc2kCardFrontHwVersion&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_fpart()</b></dt> 
<dd>(&quot;rc2kCardFrontPartNumber&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_fdate()</b></dt> 
<dd>(&quot;rc2kCardFrontDateCode&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_fdev()</b></dt> 
<dd>(&quot;rc2kCardFrontDeviations&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_btype()</b></dt> 
<dd>(&quot;rc2kCardBackType&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_bdesc()</b></dt> 
<dd>(&quot;rc2kCardBackDescription&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_bserial()</b></dt> 
<dd>(&quot;rc2kCardBackSerialNum&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_brev()</b></dt> 
<dd>(&quot;rc2kCardBackHwVersion&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_bpart()</b></dt> 
<dd>(&quot;rc2kCardBackPartNumber&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_bdate()</b></dt> 
<dd>(&quot;rc2kCardBackDateCode&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_c_bdev()</b></dt> 
<dd>(&quot;rc2kCardBackDeviations&quot;)</dd>
</dl> <h3>RAPID-CITY MDA Card Table (&quot;rc2kMdaCardTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc2k_mda_type()</b></dt> 
<dd>(&quot;rc2kMdaCardType&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_mda_desc()</b></dt> 
<dd>(&quot;rc2kMdaCardDescription&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_mda_serial()</b></dt> 
<dd>(&quot;rc2kMdaCardSerialNum&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_mda_rev()</b></dt> 
<dd>(&quot;rc2kMdaCardHwVersion&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_mda_part()</b></dt> 
<dd>(&quot;rc2kMdaCardPartNumber&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_mda_date()</b></dt> 
<dd>(&quot;rc2kMdaCardDateCode&quot;)</dd> 
<dt>$rapidcity-&gt;<b>rc2k_mda_dev()</b></dt> 
<dd>(&quot;rc2kMdaCardDeviations&quot;)</dd>
</dl> <h3>RAPID-CITY Bridge SPBM MAC Table (&quot;rcBridgeSpbmMacTable&quot;)</h3>
<dl> 
<dt>$rapidcity-&gt;<b>rc_spbm_fw_mac()</b></dt> 
<dd>Returns reference to hash of forwarding table MAC Addresses <p>(&quot;rcBridgeSpbmMacAddr&quot;)</p> </dd> 
<dt>$rapidcity-&gt;<b>rc_spbm_fw_port()</b></dt> 
<dd>Returns reference to hash of forwarding table entries port interface identifier (iid) <p>(&quot;rcBridgeSpbmMacCPort&quot;)</p> </dd> 
<dt>$rapidcity-&gt;<b>rc_spbm_fw_status()</b></dt> 
<dd>Returns reference to hash of forwarding table entries status <p>(&quot;rcBridgeSpbmMacStatus&quot;)</p> </dd> 
<dt>$rapidcity-&gt;<b>rc_spbm_fw_vlan()</b></dt> 
<dd>Returns reference to hash of forwarding table entries Customer VLAN ID <p>(&quot;rcBridgeSpbmMacCVlanId&quot;)</p> </dd> 
<dt>$rapidcity-&gt;<b>rc_spbm_fw_isid()</b></dt> 
<dd>Returns reference to hash of forwarding table entries ISID <p>(&quot;rcBridgeSpbmMacIsid&quot;)</p> </dd>
</dl> <h3>Spanning Tree Instance Globals</h3>
<p>&quot;RSTP&quot; and &quot;ieee8021d&quot; operating modes do not populate the &quot;RAPID-CITY::rcStgTable&quot; but do populate <i>BRIDGE-MIB</i>. These methods check <i>RAPID-CITY</i> first and fall back to <i>BRIDGE-MIB</i>.</p>
<dl> 
<dt>$rapidcity-&gt;<b>stp_i_mac()</b></dt> 
<dd>Returns the bridge address</dd> 
<dt>$rapidcity-&gt;<b>stp_i_time()</b></dt> 
<dd>Returns time since last topology change detected. (100ths/second)</dd> 
<dt>$rapidcity-&gt;<b>stp_i_ntop()</b></dt> 
<dd>Returns the total number of topology changes detected.</dd> 
<dt>$rapidcity-&gt;<b>stp_i_root()</b></dt> 
<dd>Returns root of STP.</dd> 
<dt>$rapidcity-&gt;<b>stp_i_root_port()</b></dt> 
<dd>Returns the port number of the port that offers the lowest cost path to the root bridge.</dd> 
<dt>$rapidcity-&gt;<b>stp_i_priority()</b></dt> 
<dd>Returns the port number of the port that offers the lowest cost path to the root bridge.</dd>
</dl> <h3>Spanning Tree Protocol Port Table</h3>
<p>&quot;RSTP&quot; and &quot;ieee8021d&quot; operating modes do not populate the &quot;RAPID-CITY::rcStgPortTable&quot; but do populate <i>BRIDGE-MIB</i>. These methods check <i>RAPID-CITY</i> first and fall back to <i>BRIDGE-MIB</i>.</p>
<dl> 
<dt>$rapidcity-&gt;<b>stp_p_id()</b></dt> 
<dd>&quot;The port number of the port for which this entry contains Spanning Tree Protocol management information.&quot;</dd> 
<dt>$rapidcity-&gt;<b>stp_p_priority()</b></dt> 
<dd>&quot;The value of the priority field which is contained in the first (in network byte order) octet of the (2 octet long) Port ID. The other octet of the Port ID is given by the value of &quot;dot1dStpPort&quot;.&quot;</dd> 
<dt>$rapidcity-&gt;<b>stp_p_state()</b></dt> 
<dd>&quot;The port's current state as defined by application of the Spanning Tree Protocol.&quot;</dd> 
<dt>$rapidcity-&gt;<b>stp_p_cost()</b></dt> 
<dd>&quot;The contribution of this port to the path cost of paths towards the spanning tree root which include this port.&quot;</dd> 
<dt>$rapidcity-&gt;<b>stp_p_root()</b></dt> 
<dd>&quot;The unique Bridge Identifier of the Bridge recorded as the Root in the Configuration BPDUs transmitted by the Designated Bridge for the segment to which the port is attached.&quot;</dd> 
<dt>$rapidcity-&gt;<b>stp_p_bridge()</b></dt> 
<dd>&quot;The Bridge Identifier of the bridge which this port considers to be the Designated Bridge for this port's segment.&quot;</dd> 
<dt>$rapidcity-&gt;<b>stp_p_port()</b></dt> 
<dd>&quot;The Port Identifier of the port on the Designated Bridge for this port's segment.&quot;</dd>
</dl> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt>$rapidcity-&gt;set_i_speed_admin(speed, ifIndex)</dt> 
<dd>Sets port speed, must be supplied with speed and port &quot;ifIndex&quot;. Speed choices are 'auto', '10', '100', '1000'.  <pre> Example:
 my %if_map = reverse %{$rapidcity-&gt;interfaces()};
 $rapidcity-&gt;set_i_speed_admin('auto', $if_map{'1.1'})
    or die &quot;Couldn't change port speed. &quot;,$rapidcity-&gt;error(1);
    </pre> </dd> 
<dt>$rapidcity-&gt;set_i_duplex_admin(duplex, ifIndex)</dt> 
<dd>Sets port duplex, must be supplied with duplex and port &quot;ifIndex&quot;. Speed choices are 'auto', 'half', 'full'.  <pre>  Example:
  my %if_map = reverse %{$rapidcity-&gt;interfaces()};
  $rapidcity-&gt;set_i_duplex_admin('auto', $if_map{'1.1'})
    or die &quot;Couldn't change port duplex. &quot;,$rapidcity-&gt;error(1);
    </pre> </dd> 
<dt>$rapidcity-&gt;set_i_vlan(vlan, ifIndex)</dt> 
<dd>Changes an access (untagged) port VLAN, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;. This method will modify the port's VLAN membership and PVID (default VLAN). This method should only be used on end station (non-trunk) ports.  <pre>  Example:
  my %if_map = reverse %{$rapidcity-&gt;interfaces()};
  $rapidcity-&gt;set_i_vlan('2', $if_map{'1.1'})
    or die &quot;Couldn't change port VLAN. &quot;,$rapidcity-&gt;error(1);
    </pre> </dd> 
<dt>$rapidcity-&gt;set_i_pvid(pvid, ifIndex)</dt> 
<dd>Sets port PVID or default VLAN, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;. This method only changes the PVID, to modify an access (untagged) port use <b>set_i_vlan()</b> instead.  <pre>  Example:
  my %if_map = reverse %{$rapidcity-&gt;interfaces()};
  $rapidcity-&gt;set_i_pvid('2', $if_map{'1.1'})
    or die &quot;Couldn't change port PVID. &quot;,$rapidcity-&gt;error(1);
    </pre> </dd> 
<dt>$rapidcity-&gt;set_add_i_vlan_tagged(vlan, ifIndex)</dt> 
<dd>Adds the port to the egress list of the VLAN, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;.  <pre>  Example:
  my %if_map = reverse %{$rapidcity-&gt;interfaces()};
  $rapidcity-&gt;set_add_i_vlan_tagged('2', $if_map{'1.1'})
    or die &quot;Couldn't add port to egress list. &quot;,$rapidcity-&gt;error(1);
    </pre> </dd> 
<dt>$rapidcity-&gt;set_remove_i_vlan_tagged(vlan, ifIndex)</dt> 
<dd>Removes the port from the egress list of the VLAN, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;.  <pre>  Example:
  my %if_map = reverse %{$rapidcity-&gt;interfaces()};
  $rapidcity-&gt;set_remove_i_vlan_tagged('2', $if_map{'1.1'})
    or die &quot;Couldn't add port to egress list. &quot;,$rapidcity-&gt;error(1);
    </pre> </dd> 
<dt>$rapidcity-&gt;set_delete_vlan(vlan)</dt> 
<dd>Deletes the specified VLAN from the device.</dd> 
<dt>$rapidcity-&gt;set_create_vlan(name, vlan)</dt> 
<dd>Creates the specified VLAN on the device. <p>Note: This method only allows creation of Port type VLANs and does not allow for the setting of the Spanning Tree Group (STG) which defaults to 1.</p> </dd>
</dl>
