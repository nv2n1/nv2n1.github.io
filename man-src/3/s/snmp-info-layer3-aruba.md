---
title: "SNMP::Info::Layer3::Aruba(3)"
name: "snmp-info-layer3-aruba"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-aruba/"
description: "SNMP::Info::Layer3::Aruba – SNMP Interface to Aruba wireless switches"
---

<p>SNMP::Info::Layer3::Aruba – SNMP Interface to Aruba wireless switches</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    my $aruba = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $aruba-&gt;class();
    print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::Layer3::Aruba is a subclass of SNMP::Info that provides an interface to Aruba wireless switches. The Aruba platform utilizes intelligent wireless switches which control thin access points. The thin access points themselves are unable to be polled for end station information.</p>
<p>This class emulates bridge functionality for the wireless switch. This enables end station MAC addresses collection and correlation to the thin access point the end station is using for communication.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>WLSR-AP-MIB</i></dt> 
 
<dt><i>WLSX-IFEXT-MIB</i></dt> 
 
<dt><i>WLSX-POE-MIB</i></dt> 
 
<dt><i>WLSX-SWITCH-MIB</i></dt> 
 
<dt><i>WLSX-SYSTEMEXT-MIB</i></dt> 
 
<dt><i>WLSX-USER-MIB</i></dt> 
 
<dt><i>WLSX-WLAN-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$aruba-&gt;<b>model()</b></dt> 
<dd>Returns model type. Cross references $aruba-&gt;<b>id()</b> with product IDs in the Aruba MIB.</dd> 
<dt>$aruba-&gt;<b>vendor()</b></dt> 
<dd>Returns 'aruba'</dd> 
<dt>$aruba-&gt;<b>os()</b></dt> 
<dd>Returns 'airos'</dd> 
<dt>$aruba-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from &quot;sysDescr&quot;</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$aruba-&gt;<b>layers()</b></dt> 
<dd>Returns 00000111. Class emulates Layer 2 and Layer 3functionality for Thin APs through proprietary MIBs.</dd> 
<dt>$aruba-&gt;<b>serial()</b></dt> 
<dd>Returns the device serial number extracted from &quot;wlsxSwitchLicenseSerialNumber&quot; or &quot;wlsxSysExtLicenseSerialNumber&quot;</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$aruba-&gt;<b>i_80211channel()</b></dt> 
<dd>Returns reference to hash. Current operating frequency channel of the radio interface. <p>(&quot;wlanAPRadioChannel&quot;)</p> </dd> 
<dt>$aruba-&gt;<b>dot11_cur_tx_pwr_mw()</b></dt> 
<dd>Returns reference to hash. Current transmit power, in milliwatts, of the radio interface. <p>(&quot;wlanAPRadioTransmitPower&quot;)</p> </dd> 
<dt>$aruba-&gt;<b>i_ssidlist()</b></dt> 
<dd>Returns reference to hash. SSID's recognized by the radio interface. <p>(&quot;wlanAPESSID&quot;)</p> </dd> 
<dt>$aruba-&gt;<b>i_ssidbcast()</b></dt> 
<dd>Returns reference to hash. Indicates whether the SSID is broadcast, true or false. <p>(&quot;wlsrHideSSID&quot;)</p> </dd> 
<dt>$aruba-&gt;<b>i_ssidmac()</b></dt> 
<dd>With the same keys as i_ssidlist, returns the Basic service set identification (BSSID), MAC address, the AP is using for the SSID.</dd> 
<dt>$aruba-&gt;<b>cd11_mac()</b></dt> 
<dd>Returns client radio interface MAC addresses.</dd> 
<dt>$aruba-&gt;<b>cd11_sigqual()</b></dt> 
<dd>Returns client signal quality.</dd> 
<dt>$aruba-&gt;<b>cd11_txrate()</b></dt> 
<dd>Returns to hash of arrays. Client transmission speed in Mbs.</dd> 
<dt>$aruba-&gt;<b>cd11_rxbyte()</b></dt> 
<dd>Total bytes received by the wireless client.</dd> 
<dt>$aruba-&gt;<b>cd11_txbyte()</b></dt> 
<dd>Total bytes transmitted by the wireless client.</dd> 
<dt>$aruba-&gt;<b>cd11_rxpkt()</b></dt> 
<dd>Total packets received by the wireless client.</dd> 
<dt>$aruba-&gt;<b>cd11_txpkt()</b></dt> 
<dd>Total packets transmitted by the wireless client.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$aruba-&gt;<b>i_index()</b></dt> 
<dd>Returns reference to map of IIDs to Interface index. <p>Extends &quot;ifIndex&quot; to support APs as device interfaces.</p> </dd> 
<dt>$aruba-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to map of IIDs to ports. Thin APs are implemented as device interfaces. The thin AP MAC address and radio number (&quot;wlanAPRadioNumber&quot;) are combined as the port identifier.</dd> 
<dt>$aruba-&gt;<b>i_name()</b></dt> 
<dd>Interface name. Returns (&quot;ifName&quot;) for Ethernet interfaces and (&quot;wlanAPRadioAPName&quot;) for AP interfaces.</dd> 
<dt>$aruba-&gt;<b>i_description()</b></dt> 
<dd>Returns reference to map of IIDs to interface descriptions. Returns &quot;ifDescr&quot; for Ethernet interfaces and the Fully Qualified Location Name (&quot;wlanAPFQLN&quot;) for AP interfaces.</dd> 
<dt>$aruba-&gt;<b>i_type()</b></dt> 
<dd>Returns reference to map of IIDs to interface types. Returns &quot;ifType&quot; for Ethernet interfaces and &quot;wlanAPRadioType&quot; for AP interfaces.</dd> 
<dt>$aruba-&gt;<b>i_up()</b></dt> 
<dd>Returns reference to map of IIDs to link status of the interface. Returns &quot;ifOperStatus&quot; for Ethernet interfaces and &quot;wlanAPStatus&quot; for AP interfaces.</dd> 
<dt>$aruba-&gt;<b>i_up_admin()</b></dt> 
<dd>Returns reference to map of IIDs to administrative status of the interface. Returns &quot;ifAdminStatus&quot; for Ethernet interfaces and &quot;wlanAPStatus&quot; for AP interfaces.</dd> 
<dt>$aruba-&gt;<b>i_mac()</b></dt> 
<dd>Interface MAC address. Returns interface MAC address for Ethernet interfaces of ports and APs.</dd> 
<dt>$aruba-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex. Ethernet interfaces only.</dd> 
<dt>$aruba-&gt;<b>v_index()</b></dt> 
<dd>Returns VLAN IDs.</dd> 
<dt>$aruba-&gt;<b>v_name()</b></dt> 
<dd>Human-entered name for vlans.</dd> 
<dt>$aruba-&gt;<b>i_vlan()</b></dt> 
<dd>Returns reference to map of IIDs to VLAN ID of the interface.</dd> 
<dt>$aruba-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs for which the port is a member.</dd> 
<dt>$aruba-&gt;<b>i_vlan_membership_untagged()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the untagged egress list for the port.</dd> 
<dt>$aruba-&gt;<b>bp_index()</b></dt> 
<dd>Augments the bridge MIB by returning reference to a hash containing the index mapping of BSSID to device port (AP).</dd> 
<dt>$aruba-&gt;<b>fw_port()</b></dt> 
<dd>Augments the bridge MIB by including the BSSID a wireless end station is communicating through (&quot;nUserApBSSID&quot;).</dd> 
<dt>$aruba-&gt;<b>fw_mac()</b></dt> 
<dd>Augments the bridge MIB by including the wireless end station MAC (&quot;nUserApBSSID&quot;) as extracted from the IID.</dd> 
<dt>$aruba-&gt;<b>qb_fw_vlan()</b></dt> 
<dd>Augments the bridge MIB by including wireless end station VLANs (&quot;nUserCurrentVlan&quot;).</dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> information</h3>
<p>These methods emulate <i>ENTITY-MIB</i> Physical Table methods using <i>WLSX-WLAN-MIB</i> and <i>WLSX-SYSTEMEXT-MIB</i>. APs are included as subcomponents of the wireless controller.</p>
<dl> 
<dt>$aruba-&gt;<b>e_index()</b></dt> 
<dd>Returns reference to hash. Key: IID and Value: Integer. The index for APs is created with an integer representation of the last three octets of the AP MAC address.</dd> 
<dt>$aruba-&gt;<b>e_class()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: General hardware type. Returns 'ap' for wireless access points.</dd> 
<dt>$aruba-&gt;<b>e_name()</b></dt> 
<dd>More computer friendly name of entity. Name is 'WLAN Controller' for the chassis, Card # for modules, or 'AP'.</dd> 
<dt>$aruba-&gt;<b>e_descr()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name.</dd> 
<dt>$aruba-&gt;<b>e_model()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Model name.</dd> 
<dt>$aruba-&gt;<b>e_type()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Type of component.</dd> 
<dt>$aruba-&gt;<b>e_hwver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Hardware revision.</dd> 
<dt>$aruba-&gt;<b>e_swver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Software revision.</dd> 
<dt>$aruba-&gt;<b>e_vendor()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: aruba.</dd> 
<dt>$aruba-&gt;<b>e_serial()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Serial number.</dd> 
<dt>$aruba-&gt;<b>e_pos()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The relative position among all entities sharing the same parent. Chassis cards are ordered to come before APs.</dd> 
<dt>$aruba-&gt;<b>e_parent()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The value of <b>e_index()</b> for the entity which 'contains' this entity.</dd>
</dl> <h3>Power Over Ethernet Port Table</h3>
<p>These methods emulate the <i>POWER-ETHERNET-MIB</i> Power Source Entity (PSE) Port Table &quot;pethPsePortTable&quot; methods using the <i>WLSX-POE-MIB</i> Power over Ethernet Port Table &quot;wlsxPsePortTable&quot;.</p>
<dl> 
<dt>$aruba-&gt;<b>peth_port_ifindex()</b></dt> 
<dd>Creates an index of module.port to align with the indexing of the &quot;wlsxPsePortTable&quot; with a value of &quot;ifIndex&quot;. The module defaults 1 if otherwise unknown.</dd> 
<dt>$aruba-&gt;<b>peth_port_admin()</b></dt> 
<dd>Administrative status: is this port permitted to deliver power? <p>&quot;wlsxPsePortAdminStatus&quot;</p> </dd> 
<dt>$aruba-&gt;<b>peth_port_status()</b></dt> 
<dd>Current status: is this port delivering power.</dd> 
<dt>$aruba-&gt;<b>peth_port_class()</b></dt> 
<dd>Device class: if status is delivering power, this represents the 802.3af class of the device being powered.</dd> 
<dt>$aruba-&gt;<b>peth_port_neg_power()</b></dt> 
<dd>The power, in milliwatts, that has been committed to this port. This value is derived from the 802.3af class of the device being powered.</dd> 
<dt>$aruba-&gt;<b>peth_port_power()</b></dt> 
<dd>The power, in milliwatts, that the port is delivering.</dd>
</dl> <h3>Power Over Ethernet Module Table</h3>
<p>These methods emulate the <i>POWER-ETHERNET-MIB</i> Main Power Source Entity (PSE) Table &quot;pethMainPseTable&quot; methods using the <i>WLSX-POE-MIB</i> Power over Ethernet Port Table &quot;wlsxPseSlotTable&quot;.</p>
<dl> 
<dt>$aruba-&gt;<b>peth_power_watts()</b></dt> 
<dd>The power supply's capacity, in watts.</dd> 
<dt>$aruba-&gt;<b>peth_power_status()</b></dt> 
<dd>The power supply's operational status.</dd> 
<dt>$aruba-&gt;<b>peth_power_consumption()</b></dt> 
<dd>How much power, in watts, this power supply has been committed to deliver.</dd>
</dl> <h3>Arp Cache Table Augmentation</h3>
<p>The controller has knowledge of MAC-&gt;IP mappings for wireless clients. Augmenting the arp cache data with these MAC-&gt;IP mappings enables visibility for stations that only communicate locally. We also capture the AP MAC-&gt;IP mappings.</p>
<dl> 
<dt>$aruba-&gt;<b>at_paddr()</b></dt> 
<dd>Adds MAC addresses extracted from the index of &quot;nUserApBSSID&quot;.</dd> 
<dt>$aruba-&gt;<b>at_netaddr()</b></dt> 
<dd>Adds IP addresses extracted from the index of &quot;nUserApBSSID&quot;.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$aruba-&gt;<b>munge_aruba_fqln()</b></dt> 
<dd>Remove nulls encoded as '\.0' from the Fully Qualified Location Name (&quot;wlanAPFQLN&quot;).</dd>
</dl>
