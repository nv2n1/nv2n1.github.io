---
title: "SNMP::Info::Airespace(3)"
name: "snmp-info-airespace"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-airespace/"
description: "SNMP::Info::Airespace – SNMP Interface to data from AIRESPACE-WIRELESS-MIB and AIRESPACE-SWITCHING-MIB"
---

<p>SNMP::Info::Airespace – SNMP Interface to data from AIRESPACE-WIRELESS-MIB and AIRESPACE-SWITCHING-MIB</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    my $airespace = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $airespace-&gt;class();
    print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::Airespace is a subclass of SNMP::Info that provides an interface to <i>AIRESPACE-WIRELESS-MIB</i> and <i>AIRESPACE-SWITCHING-MIB</i>. These MIBs are used in Airespace wireless switches, as well as, products from Cisco, Nortel, and Alcatel which are based upon the Airespace platform.</p>
<p>The Airespace platform utilizes intelligent wireless switches which control thin access points. The thin access points themselves are unable to be polled for end station information.</p>
<p>This class emulates bridge functionality for the wireless switch. This enables end station MAC addresses collection and correlation to the thin access point the end station is using for communication.</p>
<p>Use or create a subclass of SNMP::Info that inherits this one. Do not use directly.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>None.</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>AIRESPACE-WIRELESS-MIB</i></dt> 
 
<dt><i>AIRESPACE-SWITCHING-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$airespace-&gt;<b>airespace_type()</b></dt> 
<dd>(&quot;agentInventoryMachineType&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_model()</b></dt> 
<dd>(&quot;agentInventoryMachineModel&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_serial()</b></dt> 
<dd>(&quot;agentInventorySerialNumber&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_maint_ver()</b></dt> 
<dd>(&quot;agentInventoryMaintenanceLevel&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_mac()</b></dt> 
<dd>(&quot;agentInventoryBurnedInMacAddress&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_os()</b></dt> 
<dd>(&quot;agentInventoryOperatingSystem&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_vendor()</b></dt> 
<dd>(&quot;agentInventoryManufacturerName&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_prod_name()</b></dt> 
<dd>(&quot;agentInventoryProductName&quot;)</dd> 
<dt>$airespace-&gt;<b>os_ver()</b></dt> 
<dd>(&quot;agentInventoryProductVersion&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_bssid_mode()</b></dt> 
<dd>(&quot;agentNetworkBroadcastSsidMode&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_mc_mode()</b></dt> 
<dd>(&quot;agentNetworkMulticastMode&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_lwapp_mode()</b></dt> 
<dd>The LWAPP transport mode decides if the switch is operating in the Layer2 or Layer3 mode. <p>(&quot;agentSwitchLwappTransportMode&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ul_mode()</b></dt> 
<dd>Transfer upload mode configures the mode to use when uploading from the switch. Normal usage tftp. <p>(&quot;agentTransferUploadMode&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ul_ip()</b></dt> 
<dd>Transfer upload tftp server ip configures the IP address of the server. It is valid only when the Transfer Mode is tftp. <p>(&quot;agentTransferUploadServerIP&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ul_path()</b></dt> 
<dd>Transfer upload tftp path configures the directory path where the file is to be uploaded to. The switch remembers the last file path used. <p>(&quot;agentTransferUploadPath&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ul_file()</b></dt> 
<dd>(&quot;agentTransferUploadFilename&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_ul_type()</b></dt> 
<dd>Transfer upload datatype configures the type of file to upload from the switch.  <pre>    The types for upload are:
    config(2)
    errorlog(3)
    systemtrace(4)
    traplog(5)
    crashfile(6)
    </pre> <p>(&quot;agentTransferUploadDataType&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ul_start()</b></dt> 
<dd>(&quot;agentTransferUploadStart&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_ul_status()</b></dt> 
<dd>(&quot;agentTransferUploadStatus&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$airespace-&gt;<b>layers()</b></dt> 
<dd>Returns 00000111. Class emulates Layer 2 functionality for Thin APs through proprietary MIBs.</dd> 
<dt>$airespace-&gt;<b>serial()</b></dt> 
<dd>(&quot;agentInventorySerialNumber&quot;)</dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$airespace-&gt;<b>i_ssidlist()</b></dt> 
<dd>Returns reference to hash. SSID's recognized by the radio interface.</dd> 
<dt>$airespace-&gt;<b>i_ssidbcast()</b></dt> 
<dd>Returns reference to hash. Indicates whether the SSID is broadcast.</dd> 
<dt>$airespace-&gt;<b>i_80211channel()</b></dt> 
<dd>Returns reference to hash. Current operating frequency channel of the radio interface.</dd> 
<dt>$airespace-&gt;<b>dot11_cur_tx_pwr_mw()</b></dt> 
<dd>Returns reference to hash. Current transmit power, in milliwatts, of the radio interface.</dd> 
<dt>$airespace-&gt;<b>i_ssidmac()</b></dt> 
<dd>With the same keys as i_ssidlist, returns the Basic service set identification (BSSID), MAC address, the AP is using for the SSID.</dd>
</dl> <h3>Dot11 Ess Table (&quot;bsnDot11EssTable&quot;)</h3>
<p>Ess(WLAN) Configuration Table. Maximum of 17 WLANs can be created on Airespace Switch. Index of 17 is reserved for WLAN for Third Party APs(non-Airespace APs).</p>
<dl> 
<dt>$airespace-&gt;<b>airespace_ess_idx()</b></dt> 
<dd>(&quot;bsnDot11EssIndex&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_ess_ssid()</b></dt> 
<dd>SSID assigned to ESS(WLAN) <p>(&quot;bsnDot11EssSsid&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ess_macflt()</b></dt> 
<dd>Select to filter clients by MAC address. By selecting this Security, you need to create MAC Filters in &quot;bsnUsersTable&quot; or have MAC Filters configured on Radius Servers specified in &quot;bsnRadiusAuthenticationTable&quot; <p>(&quot;bsnDot11EssMacFiltering&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ess_status()</b></dt> 
<dd>Administrative Status of ESS(WLAN). <p>(&quot;bsnDot11EssAdminStatus&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ess_sec_auth()</b></dt> 
<dd>Type of 802.11 Authentication. <p>(&quot;bsnDot11EssSecurityAuthType&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ess_radio_pol()</b></dt> 
<dd>Radio Policy for a WLAN. It can either be All where it will be applicable to ALL types of protocols or it can be set to apply to combinations of 802.11a, 802.11b, 802.11g. <p>(&quot;bsnDot11EssRadioPolicy&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ess_qos()</b></dt> 
<dd>Quality of Service for a WLAN. <p>(&quot;bsnDot11EssQualityOfService&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ess_ifname()</b></dt> 
<dd>Name of the interface used by this WLAN. <p>(&quot;bsnDot11EssInterfaceName&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ess_aclname()</b></dt> 
<dd>Name of ACL for the WLAN. This is applicable only when Web Authentication is enabled. <p>(&quot;bsnDot11EssAclName&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ess_bcast()</b></dt> 
<dd>This attribute when enabled allows the switch to broadcast this SSID. <p>(&quot;bsnDot11EssBroadcastSsid&quot;)</p> </dd>
</dl> <h3>AP Table (&quot;bsnAPTable&quot;)</h3>
<p>Table of Airespace APs managed by this Airespace Switch.</p>
<dl> 
<dt>$airespace-&gt;<b>airespace_ap_mac()</b></dt> 
<dd>The MAC address of the 802.3 interface of the AP. <p>(&quot;bsnAPDot3MacAddress&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ap_name()</b></dt> 
<dd>Name assigned to this AP. If an AP is not configured its factory default name will be ap:&lt;last three byte of MAC Address&gt;. e.g. ap:af:12:be <p>(&quot;bsnAPName&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ap_ip()</b></dt> 
<dd>Ip address of the AP. This will not be available when the switch is operating in the Layer2 mode. In this case, the attribute will return 0 as value. <p>(&quot;bsnApIpAddress&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ap_loc()</b></dt> 
<dd>User specified location of this AP. <p>(&quot;bsnAPLocation&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_ap_sw()</b></dt> 
<dd>(&quot;bsnAPSoftwareVersion&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_ap_fw()</b></dt> 
<dd>(&quot;bsnAPBootVersion&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_ap_model()</b></dt> 
<dd>(&quot;bsnAPModel&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_ap_serial()</b></dt> 
<dd>(&quot;bsnAPSerialNumber&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_ap_type()</b></dt> 
<dd>(&quot;bsnAPType&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_ap_status()</b></dt> 
<dd>(&quot;bsnAPAdminStatus&quot;)</dd>
</dl> <h3>AP Interface Table (&quot;bsnAPIfTable&quot;)</h3>
<p>Table of 802.11 interfaces in an Airespace APs.</p>
<dl> 
<dt>$airespace-&gt;<b>airespace_apif_slot()</b></dt> 
<dd>The slot Id of this interface. Value will be 0 for a 802.11a (5Ghz) interface and will be 1 for 802.11b/g (2.4Ghz) interface. <p>(&quot;bsnAPIfSlotId&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_apif_type()</b></dt> 
<dd>(&quot;bsnAPIfType&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_apif_ch_num()</b></dt> 
<dd>(&quot;bsnAPIfPhyChannelNumber&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_apif_power()</b></dt> 
<dd>The transmit power level N currently being used to transmit data. <p>(&quot;bsnAPIfPhyTxPowerLevel&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_apif()</b></dt> 
<dd>(&quot;bsnAPIfOperStatus&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_apif_oride()</b></dt> 
<dd>This flag when disabled implies that all WLANs are available from this radio. However, if this is enabled, then only those WLANs that appear in the (&quot;bsnApIfWlanOverrideTable&quot;) will be available from this radio. <p>(&quot;bsnAPIfWlanOverride&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_apif_admin()</b></dt> 
<dd>(&quot;bsnAPIfAdminStatus&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_apif_a_pwr()</b></dt> 
<dd>List of comma separated absolute power levels supported by the radio. <p>(&quot;bsnAPIfAbsolutePowerList&quot;)</p> </dd>
</dl> <h3>Mobile Station Table (&quot;bsnMobileStationTable&quot;)</h3>
<dl> 
<dt>$airespace-&gt;<b>airespace_sta_mac()</b></dt> 
<dd>Mac Address of the AP on which Mobile Station is associated. <p>(&quot;bsnMobileStationAPMacAddr&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_sta_slot()</b></dt> 
<dd>Slot Id of AP If on which mobile station is associated. <p>(&quot;bsnMobileStationAPIfSlotId&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_sta_ess_idx()</b></dt> 
<dd>Ess Index of the Wlan(SSID) that is being used by Mobile Station to connect to the AP. <p>(&quot;bsnMobileStationEssIndex&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_sta_ssid()</b></dt> 
<dd>The SSID Advertised by the Mobile Station. <p>(&quot;bsnMobileStationSsid&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_sta_delete()</b></dt> 
<dd>Action to Deauthenticate the Mobile Station. Set the State to delete. <p>(&quot;bsnMobileStationDeleteAction&quot;)</p> </dd>
</dl> <h3>Users Table (&quot;bsnUsersTable&quot;)</h3>
<p>The (conceptual) table listing Wlan Users.</p>
<dl> 
<dt>$airespace-&gt;<b>airespace_user_name()</b></dt> 
<dd>User name. For MAC filters, this will be the MAC address (e.g. 000123456789). <p>(&quot;bsnUserName&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_user_pw()</b></dt> 
<dd>User Password. For MAC filters, this will be &quot;nopassword&quot;. <p>(&quot;bsnUserPassword&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_user_ess_idx()</b></dt> 
<dd>User WLAN ID. Value 0 implies that this applies to any WLAN ID. <p>(&quot;bsnUserEssIndex&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_user_access()</b></dt> 
<dd>For MAC filters, this will be &quot;readOnly&quot;. <p>(&quot;bsnUserAccessMode&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_user_type()</b></dt> 
<dd>User Access Mode. For MAC filters, this will be &quot;macFilter&quot;. <p>(&quot;bsnUserType&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_user_ifname()</b></dt> 
<dd>ACL for MAC Filters. An interface name from &quot;agentInterfaceConfigTable&quot; <p>(&quot;bsnUserInterfaceName&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_user_rstat()</b></dt> 
<dd>(&quot;bsnUserRowStatus&quot;)</dd>
</dl> <h3>Black List Client Table (&quot;bsnBlackListClientTable&quot;)</h3>
<p>The table listing Wlan Black Listed Clients</p>
<dl> 
<dt>$airespace-&gt;<b>airespace_bl_mac()</b></dt> 
<dd>(&quot;bsnBlackListClientMacAddress&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_bl_descr()</b></dt> 
<dd>(&quot;bsnBlackListClientDescription&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_bl_rstat()</b></dt> 
<dd>(&quot;bsnBlackListClientRowStatus&quot;)</dd>
</dl> <h3>AP Interface WLAN Override Table (&quot;bsnAPIfWlanOverrideTable&quot;)</h3>
<p>Each entry represents an SSID added to the AP when the attribute &quot;bsnAPIfWlanOverride&quot; on the radio is enabled. This means only those WLANs on the switch that are added to this table will be available on such a radio.</p>
<dl> 
<dt>$airespace-&gt;<b>airespace_oride_id()</b></dt> 
<dd>Index of the WLAN (&quot;bsnDot11EssIndex&quot;) added to the radio. <p>(&quot;bsnAPIfWlanOverrideId&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_oride_ssid()</b></dt> 
<dd>SSID assigned to the override WLAN. <p>(&quot;bsnAPIfWlanOverrideSsid&quot;)</p> </dd>
</dl> <h3>Interface Config Table (&quot;agentInterfaceConfigTable&quot;)</h3>
<p>A table of the switch's Interface Config entries. Typically, it will contain entries	for Service Port Interface, DS Port Interface and Virtual Gateway Interface apart from other entries.</p>
<dl> 
<dt>$airespace-&gt;<b>airespace_if_name()</b></dt> 
<dd>Interface Name. This values is 'management' for DS port, 'service-port' for service port and 'virtual' for virtual gateway. For other interfaces, the name can be anything. These interfaces are already created by default. <p>(&quot;agentInterfaceName&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_if_vlan()</b></dt> 
<dd>VLAN Id configured for the Interface. <p>(&quot;agentInterfaceVlanId&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_if_type()</b></dt> 
<dd>The interface's type. The static type is set for the interfaces that are created by default on the switch and these cannot be deleted. Any other interface that is created is of type dynamic which can be deleted. <p>(&quot;agentInterfaceType&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_if_mac()</b></dt> 
<dd>Interface MAC Address. This is only applicable in case of management and service-port interfaces. <p>(&quot;agentInterfaceMacAddress&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_if_ip()</b></dt> 
<dd>(&quot;agentInterfaceIPAddress&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_if_mask()</b></dt> 
<dd>(&quot;agentInterfaceIPNetmask&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_if_acl()</b></dt> 
<dd>Name of the Access Control List applied to the interface. This attribute is applicable only to the management interface and other dynamic interfaces. If it is required to remove the ACL name for an interface, it should be set to an empty string. <p>(&quot;agentInterfaceAclName&quot;)</p> </dd> 
<dt>$airespace-&gt;<b>airespace_if_rstat()</b></dt> 
<dd>(&quot;agentInterfaceRowStatus&quot;)</dd>
</dl> <h3>Port Config Table (&quot;agentPortConfigTable&quot;)</h3>
<dl> 
<dt>$airespace-&gt;<b>airespace_duplex_admin()</b></dt> 
<dd>(&quot;agentPortPhysicalMode&quot;)</dd> 
<dt>$airespace-&gt;<b>airespace_duplex()</b></dt> 
<dd>(&quot;agentPortPhysicalStatus&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$airespace-&gt;<b>i_index()</b></dt> 
<dd>Returns reference to map of IIDs to Interface index. <p>Extends &quot;ifIndex&quot; to support thin APs and WLAN virtual interfaces as device interfaces.</p> </dd> 
<dt>$airespace-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to map of IIDs to ports. Thin APs are implemented as device interfaces. The thin AP MAC address <b>airespace_ap_mac()</b> and Slot ID <b>airespace_apif_slot()</b> are used as the port identifier. Virtual interfaces use <b>airespace_if_name()</b> as the port identifier.</dd> 
<dt>$airespace-&gt;<b>i_name()</b></dt> 
<dd>Returns reference to map of IIDs to interface names. Returns &quot;ifName&quot; for Ethernet interfaces, <b>airespace_ap_name()</b> for thin AP interfaces, and <b>airespace_if_name()</b> for virtual interfaces.</dd> 
<dt>$airespace-&gt;<b>i_description()</b></dt> 
<dd>Returns reference to map of IIDs to interface descriptions. Returns &quot;ifDescr&quot; for Ethernet interfaces, <b>airespace_ap_loc()</b> for thin AP interfaces, and <b>airespace_if_name()</b> for virtual interfaces.</dd> 
<dt>$airespace-&gt;<b>i_type()</b></dt> 
<dd>Returns reference to map of IIDs to interface types. Returns &quot;ifType&quot; for Ethernet interfaces, <b>airespace_apif_type()</b> for thin AP interfaces, and <b>airespace_if_type()</b> for virtual interfaces.</dd> 
<dt>$airespace-&gt;<b>i_up()</b></dt> 
<dd>Returns reference to map of IIDs to link status of the interface. Returns &quot;ifOperStatus&quot; for Ethernet interfaces and <b>airespace_apif()</b> for thin AP interfaces.</dd> 
<dt>$airespace-&gt;<b>i_up_admin()</b></dt> 
<dd>Returns reference to map of IIDs to administrative status of the interface. Returns &quot;ifAdminStatus&quot; for Ethernet interfaces and <b>airespace_apif_admin()</b> for thin AP interfaces.</dd> 
<dt>$airespace-&gt;<b>i_mac()</b></dt> 
<dd>Returns reference to map of IIDs to MAC address of the interface. Returns &quot;ifPhysAddress&quot; for Ethernet interfaces and <b>airespace_if_mac()</b> for virtual interfaces.</dd> 
<dt>$airespace-&gt;<b>i_vlan()</b></dt> 
<dd>Returns reference to map of IIDs to VLAN ID of the interface. Returns <b>airespace_if_vlan()</b> for virtual interfaces.</dd> 
<dt>$airespace-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex. Ethernet interfaces only.</dd> 
<dt>$airespace-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of IIDs to admin duplex setting. Ethernet interfaces only.</dd> 
<dt>$airespace-&gt;<b>ip_index()</b></dt> 
<dd>Extends table by mapping <b>airespace_if_ip()</b> to the interface IID.</dd> 
<dt>$airespace-&gt;<b>ip_netmask()</b></dt> 
<dd>Extends IP table by mapping <b>airespace_if_mask()</b> to <b>airespace_if_ip()</b></dd> 
<dt>$airespace-&gt;<b>bp_index()</b></dt> 
<dd>Simulates bridge MIB by returning reference to a hash mapping <b>i_index()</b> to the interface iid.</dd> 
<dt>$airespace-&gt;<b>fw_port()</b></dt> 
<dd>Returns reference to a hash, value being <b>airespace_sta_mac()</b> and <b>airespace_sta_slot()</b> combined to match the interface iid.</dd> 
<dt>$airespace-&gt;<b>fw_mac()</b></dt> 
<dd>(&quot;bsnMobileStationMacAddress&quot;)</dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> information</h3>
<p>These methods emulate <i>ENTITY-MIB</i> Physical Table methods using <i>AIRESPACE-SWITCHING-MIB</i> and <i>AIRESPACE-WIRELESS-MIB</i>. Thin APs are included as subcomponents of the wireless controller.</p>
<dl> 
<dt>$airespace-&gt;<b>e_index()</b></dt> 
<dd>Returns reference to hash. Key: IID and Value: Integer. The index for APs is created with an integer representation of the last three octets of the AP MAC address.</dd> 
<dt>$airespace-&gt;<b>e_class()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: General hardware type. Return ap for wireless access points.</dd> 
<dt>$airespace-&gt;<b>e_descr()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name.</dd> 
<dt>$airespace-&gt;<b>e_model()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Model name.</dd> 
<dt>$airespace-&gt;<b>e_name()</b></dt> 
<dd>More computer friendly name of entity. Name is either 'WLAN Controller' or 'AP'.</dd> 
<dt>$airespace-&gt;<b>e_vendor()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: cisco.</dd> 
<dt>$airespace-&gt;<b>e_serial()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Serial number.</dd> 
<dt>$airespace-&gt;<b>e_pos()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The relative position among all entities sharing the same parent.</dd> 
<dt>$airespace-&gt;<b>e_type()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Type of component.</dd> 
<dt>$airespace-&gt;<b>e_fwver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Firmware revision.</dd> 
<dt>$airespace-&gt;<b>e_swver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Software revision.</dd> 
<dt>$airespace-&gt;<b>e_parent()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The value of <b>e_index()</b> for the entity which 'contains' this entity.</dd>
</dl> <h3>Arp Cache Table Augmentation</h3>
<p>The controller has knowledge of MAC-&gt;IP mappings for wireless clients. Augmenting the arp cache data with these MAC-&gt;IP mappings enables visibility for stations that only communicate locally.</p>
<dl> 
<dt>$airespace-&gt;<b>at_paddr()</b></dt> 
<dd>Adds MAC addresses extracted from the index of &quot;bsnMobileStationIpAddress&quot;.</dd> 
<dt>$airespace-&gt;<b>at_netaddr()</b></dt> 
<dd>Adds IP addresses from &quot;bsnMobileStationIpAddress&quot;.</dd>
</dl> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt><b>munge_64bits()</b></dt> 
<dd>Truncate packet values to 32 bits.</dd>
</dl>
