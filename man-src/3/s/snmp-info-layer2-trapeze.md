---
title: "SNMP::Info::Layer2::Trapeze(3)"
name: "snmp-info-layer2-trapeze"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-trapeze/"
description: "SNMP::Info::Layer2::Trapeze – SNMP Interface to Juniper (Trapeze) Wireless Controllers"
---

<p>SNMP::Info::Layer2::Trapeze – SNMP Interface to Juniper (Trapeze) Wireless Controllers</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    #Let SNMP::Info determine the correct subclass for you.
    my $trapeze = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $trapeze-&gt;class();
    print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from Juniper (Trapeze) Wireless Controllers through SNMP.</p>
<p>This class emulates bridge functionality for the wireless switch. This enables end station MAC addresses collection and correlation to the thin access point the end station is using for communication.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>TRAPEZE-NETWORKS-REGISTRATION-DEVICES-MIB</i></dt> 
 
<dt><i>TRAPEZE-NETWORKS-AP-STATUS-MIB</i></dt> 
 
<dt><i>TRAPEZE-NETWORKS-CLIENT-SESSION-MIB</i></dt> 
 
<dt><i>TRAPEZE-NETWORKS-SYSTEM-MIB</i></dt> 
 
<dt><i>TRAPEZE-NETWORKS-BASIC-MIB</i></dt> 

</dl> <h3>Inherited Classes' MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its own MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$trapeze-&gt;<b>vendor()</b></dt> 
<dd>Returns 'juniper'</dd> 
<dt>$trapeze-&gt;<b>os()</b></dt> 
<dd>Returns 'trapeze'</dd> 
<dt>$trapeze-&gt;<b>os_ver()</b></dt> 
<dd>(&quot;trpzVersionString&quot;)</dd> 
<dt>$trapeze-&gt;<b>model()</b></dt> 
<dd>Tries to reference $trapeze-&gt;<b>id()</b> to <i>TRAPEZE-NETWORKS-REGISTRATION-DEVICES-MIB</i> <p>Removes 'wirelessLANController' for readability.</p> </dd> 
<dt>$trapeze-&gt;<b>serial()</b></dt> 
<dd>(&quot;trpzSerialNumber&quot;)</dd> 
<dt>$trapeze-&gt;<b>mac()</b></dt> 
<dd>(&quot;dot1dBaseBridgeAddress&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$trapeze-&gt;<b>layers()</b></dt> 
<dd>Returns 00000011. Class emulates Layer 2 functionality for Thin APs through proprietary MIBs.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$trapeze-&gt;<b>i_ssidlist()</b></dt> 
<dd>Returns reference to hash. SSID's recognized by the radio interface.</dd> 
<dt>$trapeze-&gt;<b>i_80211channel()</b></dt> 
<dd>Returns reference to hash. Current operating frequency channel of the radio interface.</dd> 
<dt>$trapeze-&gt;<b>dot11_cur_tx_pwr_mw()</b></dt> 
<dd>Returns reference to hash. Current transmit power, in milliwatts, of the radio interface.</dd> 
<dt><b>cd11_mac()</b></dt> 
<dd>Client MAC address.</dd>
</dl> <h3>AP Status Table (&quot;trpzApStatApStatusTable&quot;)</h3>
<p>A table describing all the APs currently present and managed by the controller.</p>
<dl> 
<dt>$trapeze-&gt;<b>trapeze_ap_mac()</b></dt> 
<dd>(&quot;trpzApStatApStatusBaseMac&quot;)</dd> 
<dt>$trapeze-&gt;<b>trapeze_ap_name()</b></dt> 
<dd>(&quot;trpzApStatApStatusApName&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_ap_ip()</b></dt> 
<dd>(&quot;trpzApStatApStatusIpAddress&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_ap_sw()</b></dt> 
<dd>(&quot;trpzApStatApStatusSoftwareVer&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_ap_fw()</b></dt> 
<dd>(&quot;trpzApStatApStatusBootVer&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_ap_model()</b></dt> 
<dd>(&quot;trpzApStatApStatusModel&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_ap_type()</b></dt> 
<dd>(&quot;trpzApStatApStatusModel&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_ap_status()</b></dt> 
<dd>(&quot;trpzApStatApStatusApState&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_ap_vendor()</b></dt> 
<dd>(&quot;trpzApStatApStatusManufacturerId&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_ap_num()</b></dt> 
<dd>(&quot;trpzApStatApStatusApNum&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_ap_dapnum()</b></dt> 
<dd>(&quot;trpzApStatApStatusPortOrDapNum&quot;)</dd>
</dl> <h3>AP Radio Status Table (&quot;trpzApStatRadioStatusTable&quot;)</h3>
<p>A table describing all radios on all the APs currently present and managed by the controller.</p>
<dl> 
<dt>$nws2300-&gt;<b>trapeze_apif_mac()</b></dt> 
<dd>(&quot;trpzApStatRadioStatusBaseMac&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apif_type()</b></dt> 
<dd>(&quot;trpzApStatRadioStatusRadioPhyType&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apif_ch_num()</b></dt> 
<dd>(&quot;trpzApStatRadioStatusCurrentChannelNum&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apif_power()</b></dt> 
<dd>(&quot;trpzApStatRadioStatusCurrentPowerLevel&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apif_admin()</b></dt> 
<dd>(&quot;trpzApStatRadioStatusRadioMode&quot;)</dd>
</dl> <h3>AP Radio Status Service Table (&quot;trpzApStatRadioServiceTable&quot;)</h3>
<p>A table describing radio services associated with APs currently present and managed by the controller.</p>
<dl> 
<dt>$nws2300-&gt;<b>trapeze_apif_bssid()</b></dt> 
<dd>(&quot;trpzApStatRadioServBssid&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apif_prof()</b></dt> 
<dd>(&quot;trpzApStatRadioServServiceProfileName&quot;)</dd>
</dl> <h3>AP Service Profile Config Table (&quot;trpzApConfServiceProfileTable&quot;)</h3>
<dl> 
<dt>$nws2300-&gt;<b>trapeze_ess_bcast()</b></dt> 
<dd>(&quot;trpzApConfServProfBeaconEnabled&quot;)</dd>
</dl> <h3>AP Radio Config Table (&quot;trpzApConfRadioConfigTable&quot;)</h3>
<dl> 
<dt>$nws2300-&gt;<b>trapeze_apcr_txpwr()</b></dt> 
<dd>(&quot;trpzApConfRadioConfigTxPower&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apcr_ch()</b></dt> 
<dd>(&quot;trpzApConfRadioConfigChannel&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apcr_mode()</b></dt> 
<dd>(&quot;trpzApConfRadioConfigRadioMode&quot;)</dd>
</dl> <h3>AP Config Table (&quot;trpzApConfApConfigTable&quot;)</h3>
<dl> 
<dt>$nws2300-&gt;<b>trapeze_apc_descr()</b></dt> 
<dd>(&quot;trpzApConfApConfigDescription&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apc_loc()</b></dt> 
<dd>(&quot;trpzApConfApConfigLocation&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apc_name()</b></dt> 
<dd>(&quot;trpzApConfApConfigApName&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apc_model()</b></dt> 
<dd>(&quot;trpzApConfApConfigApModelName&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_apc_serial()</b></dt> 
<dd>(&quot;trpzApConfApConfigApSerialNum&quot;)</dd>
</dl> <h3>Client Session Table (&quot;trpzClSessClientSessionTable&quot;)</h3>
<dl> 
<dt>$nws2300-&gt;<b>trapeze_sta_slot()</b></dt> 
<dd>(&quot;trpzClSessClientSessRadioNum&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_sta_serial()</b></dt> 
<dd>(&quot;trpzClSessClientSessApSerialNum&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_sta_ssid()</b></dt> 
<dd>(&quot;trpzClSessClientSessSsid&quot;)</dd> 
<dt>$nws2300-&gt;<b>trapeze_sta_ip()</b></dt> 
<dd>(&quot;trpzClSessClientSessIpAddress&quot;)</dd>
</dl> <h3>Client Session Statistics Table (&quot;trpzClSessClientSessionStatisticsTable&quot;)</h3>
<p>These emulate the <i>CISCO-DOT11-MIB</i></p>
<dl> 
<dt>$nws2300-&gt;<b>cd11_sigstrength()</b></dt> 
<dd>(&quot;trpzClSessClientSessStatsLastRssi&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_sigqual()</b></dt> 
<dd>(&quot;trpzClSessClientSessStatsLastSNR&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_txrate()</b></dt> 
<dd>(&quot;trpzClSessClientSessStatsLastRate&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_rxbyte()</b></dt> 
<dd>(&quot;trpzClSessClientSessStatsUniOctetIn&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_txbyte()</b></dt> 
<dd>(&quot;trpzClSessClientSessStatsUniOctetOut&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_rxpkt()</b></dt> 
<dd>(&quot;trpzClSessClientSessStatsUniPktIn&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_txpkt()</b></dt> 
<dd>(&quot;trpzClSessClientSessStatsUniPktOut&quot;)</dd>
</dl> <h3>Table Methods imported from SNMP::Info</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Overrides</h3>
<dl> 
<dt>$trapeze-&gt;<b>i_index()</b></dt> 
<dd>Returns reference to map of IIDs to Interface index. <p>Extends &quot;ifIndex&quot; to support thin APs and WLAN virtual interfaces as device interfaces.</p> </dd> 
<dt>$trapeze-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to map of IIDs to ports. Thin APs are implemented as device interfaces. The thin AP MAC address and Slot ID <b>trapeze_apif_slot()</b> are used as the port identifier.</dd> 
<dt>$trapeze-&gt;<b>i_name()</b></dt> 
<dd>Returns reference to map of IIDs to interface names. Returns &quot;ifName&quot; for Ethernet interfaces and <b>trapeze_ap_name()</b> for thin AP interfaces.</dd> 
<dt>$trapeze-&gt;<b>i_description()</b></dt> 
<dd>Returns reference to map of IIDs to interface types. Returns &quot;ifDescr&quot; for Ethernet interfaces, <b>trapeze_ap_name()</b> for thin AP interfaces.</dd> 
<dt>$trapeze-&gt;<b>i_type()</b></dt> 
<dd>Returns reference to map of IIDs to interface descriptions. Returns &quot;ifType&quot; for Ethernet interfaces and 'capwapWtpVirtualRadio' for thin AP interfaces.</dd> 
<dt>$trapeze-&gt;<b>i_up()</b></dt> 
<dd>Returns reference to map of IIDs to link status of the interface. Returns &quot;ifOperStatus&quot; for Ethernet interfaces and <b>trapeze_apif_admin()</b> for thin AP interfaces.</dd> 
<dt>$trapeze-&gt;<b>i_up_admin()</b></dt> 
<dd>Returns reference to map of IIDs to administrative status of the interface. Returns &quot;ifAdminStatus&quot; for Ethernet interfaces and <b>trapeze_apif_admin()</b> for thin AP interfaces.</dd> 
<dt>$trapeze-&gt;<b>i_mac()</b></dt> 
<dd>Returns reference to map of IIDs to MAC address of the interface. Returns &quot;ifPhysAddress&quot; for Ethernet interfaces.</dd> 
<dt>$trapeze-&gt;<b>bp_index()</b></dt> 
<dd>Simulates bridge MIB by returning reference to a hash mapping <b>i_index()</b> to the interface iid.</dd> 
<dt>$trapeze-&gt;<b>fw_port()</b></dt> 
<dd>Returns reference to a hash, value being mac and <b>trapeze_sta_slot()</b> combined to match the interface iid.</dd> 
<dt>$trapeze-&gt;<b>fw_mac()</b></dt> 
<dd>Extracts the MAC from the <b>trapeze_sta_serial()</b> index.</dd>
</dl> <h3>Pseudo ARP Cache Entries</h3>
<p>The controller snoops on the MAC-&gt;IP mappings. Using this as ARP cache data allows us to get MAC-&gt;IP mappings even for stations that only communicate locally. The data is gathered from <b>trapeze_sta_ip()</b>.</p>
<dl> 
<dt>$trapeze-&gt;<b>at_paddr()</b></dt> 
<dd>Returns reference to hash of Pseudo Arp Cache Entries to MAC address</dd> 
<dt>$trapeze-&gt;<b>at_netaddr()</b></dt> 
<dd>Returns reference to hash of Pseudo Arp Cache Entries to IP Address</dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> information</h3>
<p>These methods emulate <i>ENTITY-MIB</i> Physical Table methods using <i>TRAPEZE-NETWORKS-AP-STATUS-MIB</i>. Thin APs are included as subcomponents of the wireless controller.</p>
<dl> 
<dt>$trapeze-&gt;<b>e_index()</b></dt> 
<dd>Returns reference to hash. Key: IID and Value: Integer. The index for APs is created with an integer representation of the last three octets of the AP MAC address.</dd> 
<dt>$trapeze-&gt;<b>e_class()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: General hardware type. Return ap for wireless access points.</dd> 
<dt>$trapeze-&gt;<b>e_descr()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name.</dd> 
<dt>$trapeze-&gt;<b>e_model()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Model name.</dd> 
<dt>$trapeze-&gt;<b>e_name()</b></dt> 
<dd>More computer friendly name of entity. Name is either 'WLAN Controller' or 'AP'.</dd> 
<dt>$trapeze-&gt;<b>e_vendor()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: avaya.</dd> 
<dt>$trapeze-&gt;<b>e_serial()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Serial number.</dd> 
<dt>$trapeze-&gt;<b>e_pos()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The relative position among all entities sharing the same parent.</dd> 
<dt>$trapeze-&gt;<b>e_type()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Type of component.</dd> 
<dt>$trapeze-&gt;<b>e_fwver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Firmware revision.</dd> 
<dt>$trapeze-&gt;<b>e_swver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Software revision.</dd> 
<dt>$trapeze-&gt;<b>e_parent()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The value of <b>e_index()</b> for the entity which 'contains' this entity.</dd>
</dl>
