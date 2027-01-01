---
title: "SNMP::Info::Layer2::NWSS2300(3)"
name: "snmp-info-layer2-nwss2300"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-nwss2300/"
description: "SNMP::Info::Layer2::NWSS2300 – SNMP Interface to Avaya (Trapeze) Wireless Controllers"
---

<p>SNMP::Info::Layer2::NWSS2300 – SNMP Interface to Avaya (Trapeze) Wireless Controllers</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    #Let SNMP::Info determine the correct subclass for you.
    my $nwss2300 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $nwss2300-&gt;class();
    print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from Avaya (Trapeze) Wireless Controllers through SNMP.</p>
<p>This class emulates bridge functionality for the wireless switch. This enables end station MAC addresses collection and correlation to the thin access point the end station is using for communication.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>NTWS-REGISTRATION-DEVICES-MIB</i></dt> 
 
<dt><i>NTWS-AP-STATUS-MIB</i></dt> 
 
<dt><i>NTWS-CLIENT-SESSION-MIB</i></dt> 
 
<dt><i>NTWS-SYSTEM-MIB</i></dt> 
 
<dt><i>NTWS-BASIC-MIB</i></dt> 

</dl> <h3>Inherited Classes' MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its own MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$nwss2300-&gt;<b>vendor()</b></dt> 
<dd>Returns 'avaya'</dd> 
<dt>$nwss2300-&gt;<b>os()</b></dt> 
<dd>Returns 'trapeze'</dd> 
<dt>$nwss2300-&gt;<b>os_ver()</b></dt> 
<dd>(&quot;ntwsVersionString&quot;)</dd> 
<dt>$nwss2300-&gt;<b>model()</b></dt> 
<dd>Tries to reference $nwss2300-&gt;<b>id()</b> to <i>NTWS-REGISTRATION-DEVICES-MIB</i> <p>Removes 'ntwsSwitch' for readability.</p> </dd> 
<dt>$nwss2300-&gt;<b>serial()</b></dt> 
<dd>(&quot;ntwsSerialNumber&quot;)</dd> 
<dt>$nwss2300-&gt;<b>mac()</b></dt> 
<dd>(&quot;dot1dBaseBridgeAddress&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$nwss2300-&gt;<b>layers()</b></dt> 
<dd>Returns 00000011. Class emulates Layer 2 functionality for Thin APs through proprietary MIBs.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$nwss2300-&gt;<b>i_ssidlist()</b></dt> 
<dd>Returns reference to hash. SSID's recognized by the radio interface.</dd> 
<dt>$nwss2300-&gt;<b>i_80211channel()</b></dt> 
<dd>Returns reference to hash. Current operating frequency channel of the radio interface.</dd> 
<dt>$nwss2300-&gt;<b>dot11_cur_tx_pwr_mw()</b></dt> 
<dd>Returns reference to hash. Current transmit power, in milliwatts, of the radio interface.</dd> 
<dt><b>cd11_mac()</b></dt> 
<dd>Client MAC address.</dd>
</dl> <h3>AP Status Table (&quot;ntwsApStatApStatusTable&quot;)</h3>
<p>A table describing all the APs currently present and managed by the controller.</p>
<dl> 
<dt>$nwss2300-&gt;<b>nwss2300_ap_mac()</b></dt> 
<dd>(&quot;ntwsApStatApStatusBaseMac&quot;)</dd> 
<dt>$nwss2300-&gt;<b>nwss2300_ap_name()</b></dt> 
<dd>(&quot;ntwsApStatApStatusApName&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_ap_ip()</b></dt> 
<dd>(&quot;ntwsApStatApStatusIpAddress&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_ap_sw()</b></dt> 
<dd>(&quot;ntwsApStatApStatusSoftwareVer&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_ap_fw()</b></dt> 
<dd>(&quot;ntwsApStatApStatusBootVer&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_ap_model()</b></dt> 
<dd>(&quot;ntwsApStatApStatusModel&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_ap_type()</b></dt> 
<dd>(&quot;ntwsApStatApStatusModel&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_ap_status()</b></dt> 
<dd>(&quot;ntwsApStatApStatusApState&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_ap_vendor()</b></dt> 
<dd>(&quot;ntwsApStatApStatusManufacturerId&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_ap_num()</b></dt> 
<dd>(&quot;ntwsApStatApStatusApNum&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_ap_dapnum()</b></dt> 
<dd>(&quot;ntwsApStatApStatusPortOrDapNum&quot;)</dd>
</dl> <h3>AP Radio Status Table (&quot;ntwsApStatRadioStatusTable&quot;)</h3>
<p>A table describing all radios on all the APs currently present and managed by the controller.</p>
<dl> 
<dt>$nws2300-&gt;<b>nwss2300_apif_mac()</b></dt> 
<dd>(&quot;ntwsApStatRadioStatusBaseMac&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apif_type()</b></dt> 
<dd>(&quot;ntwsApStatRadioStatusRadioPhyType&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apif_ch_num()</b></dt> 
<dd>(&quot;ntwsApStatRadioStatusCurrentChannelNum&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apif_power()</b></dt> 
<dd>(&quot;ntwsApStatRadioStatusCurrentPowerLevel&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apif_admin()</b></dt> 
<dd>(&quot;ntwsApStatRadioStatusRadioMode&quot;)</dd>
</dl> <h3>AP Radio Status Service Table (&quot;ntwsApStatRadioServiceTable&quot;)</h3>
<p>A table describing radio services associated with APs currently present and managed by the controller.</p>
<dl> 
<dt>$nws2300-&gt;<b>nwss2300_apif_bssid()</b></dt> 
<dd>(&quot;ntwsApStatRadioServBssid&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apif_prof()</b></dt> 
<dd>(&quot;ntwsApStatRadioServServiceProfileName&quot;)</dd>
</dl> <h3>AP Service Profile Config Table (&quot;ntwsApConfServiceProfileTable&quot;)</h3>
<dl> 
<dt>$nws2300-&gt;<b>nwss2300_ess_bcast()</b></dt> 
<dd>(&quot;ntwsApConfServProfBeaconEnabled&quot;)</dd>
</dl> <h3>AP Radio Config Table (&quot;ntwsApConfRadioConfigTable&quot;)</h3>
<dl> 
<dt>$nws2300-&gt;<b>nwss2300_apcr_txpwr()</b></dt> 
<dd>(&quot;ntwsApConfRadioConfigTxPower&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apcr_ch()</b></dt> 
<dd>(&quot;ntwsApConfRadioConfigChannel&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apcr_mode()</b></dt> 
<dd>(&quot;ntwsApConfRadioConfigRadioMode&quot;)</dd>
</dl> <h3>AP Config Table (&quot;ntwsApConfApConfigTable&quot;)</h3>
<dl> 
<dt>$nws2300-&gt;<b>nwss2300_apc_descr()</b></dt> 
<dd>(&quot;ntwsApConfApConfigDescription&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apc_loc()</b></dt> 
<dd>(&quot;ntwsApConfApConfigLocation&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apc_name()</b></dt> 
<dd>(&quot;ntwsApConfApConfigApName&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apc_model()</b></dt> 
<dd>(&quot;ntwsApConfApConfigApModelName&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_apc_serial()</b></dt> 
<dd>(&quot;ntwsApConfApConfigApSerialNum&quot;)</dd>
</dl> <h3>Client Session Table (&quot;ntwsClSessClientSessionTable&quot;)</h3>
<dl> 
<dt>$nws2300-&gt;<b>nwss2300_sta_slot()</b></dt> 
<dd>(&quot;ntwsClSessClientSessRadioNum&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_sta_serial()</b></dt> 
<dd>(&quot;ntwsClSessClientSessApSerialNum&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_sta_ssid()</b></dt> 
<dd>(&quot;ntwsClSessClientSessSsid&quot;)</dd> 
<dt>$nws2300-&gt;<b>nwss2300_sta_ip()</b></dt> 
<dd>(&quot;ntwsClSessClientSessIpAddress&quot;)</dd>
</dl> <h3>Client Session Statistics Table (&quot;ntwsClSessClientSessionStatisticsTable&quot;)</h3>
<p>These emulate the <i>CISCO-DOT11-MIB</i></p>
<dl> 
<dt>$nws2300-&gt;<b>cd11_sigstrength()</b></dt> 
<dd>(&quot;ntwsClSessClientSessStatsLastRssi&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_sigqual()</b></dt> 
<dd>(&quot;ntwsClSessClientSessStatsLastSNR&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_txrate()</b></dt> 
<dd>(&quot;ntwsClSessClientSessStatsLastRate&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_rxbyte()</b></dt> 
<dd>(&quot;ntwsClSessClientSessStatsUniOctetIn&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_txbyte()</b></dt> 
<dd>(&quot;ntwsClSessClientSessStatsUniOctetOut&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_rxpkt()</b></dt> 
<dd>(&quot;ntwsClSessClientSessStatsUniPktIn&quot;)</dd> 
<dt>$nws2300-&gt;<b>cd11_txpkt()</b></dt> 
<dd>(&quot;ntwsClSessClientSessStatsUniPktOut&quot;)</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Overrides</h3>
<dl> 
<dt>$nwss2300-&gt;<b>i_index()</b></dt> 
<dd>Returns reference to map of IIDs to Interface index. <p>Extends &quot;ifIndex&quot; to support thin APs and WLAN virtual interfaces as device interfaces.</p> </dd> 
<dt>$nwss2300-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to map of IIDs to ports. Thin APs are implemented as device interfaces. The thin AP MAC address and Slot ID <b>nwss2300_apif_slot()</b> are used as the port identifier.</dd> 
<dt>$nwss2300-&gt;<b>i_name()</b></dt> 
<dd>Returns reference to map of IIDs to interface names. Returns &quot;ifName&quot; for Ethernet interfaces and <b>nwss2300_ap_name()</b> for thin AP interfaces.</dd> 
<dt>$nwss2300-&gt;<b>i_description()</b></dt> 
<dd>Returns reference to map of IIDs to interface types. Returns &quot;ifDescr&quot; for Ethernet interfaces, <b>nwss2300_ap_name()</b> for thin AP interfaces.</dd> 
<dt>$nwss2300-&gt;<b>i_type()</b></dt> 
<dd>Returns reference to map of IIDs to interface descriptions. Returns &quot;ifType&quot; for Ethernet interfaces and 'capwapWtpVirtualRadio' for thin AP interfaces.</dd> 
<dt>$nwss2300-&gt;<b>i_up()</b></dt> 
<dd>Returns reference to map of IIDs to link status of the interface. Returns &quot;ifOperStatus&quot; for Ethernet interfaces and <b>nwss2300_apif_admin()</b> for thin AP interfaces.</dd> 
<dt>$nwss2300-&gt;<b>i_up_admin()</b></dt> 
<dd>Returns reference to map of IIDs to administrative status of the interface. Returns &quot;ifAdminStatus&quot; for Ethernet interfaces and <b>nwss2300_apif_admin()</b> for thin AP interfaces.</dd> 
<dt>$nwss2300-&gt;<b>i_mac()</b></dt> 
<dd>Returns reference to map of IIDs to MAC address of the interface. Returns &quot;ifPhysAddress&quot; for Ethernet interfaces.</dd> 
<dt>$nwss2300-&gt;<b>bp_index()</b></dt> 
<dd>Simulates bridge MIB by returning reference to a hash mapping <b>i_index()</b> to the interface iid.</dd> 
<dt>$nwss2300-&gt;<b>fw_port()</b></dt> 
<dd>Returns reference to a hash, value being mac and <b>nwss2300_sta_slot()</b> combined to match the interface iid.</dd> 
<dt>$nwss2300-&gt;<b>fw_mac()</b></dt> 
<dd>Extracts the MAC from the <b>nwss2300_sta_serial()</b> index.</dd>
</dl> <h3>Pseudo ARP Cache Entries</h3>
<p>The controller snoops on the MAC-&gt;IP mappings. Using this as ARP cache data allows us to get MAC-&gt;IP mappings even for stations that only communicate locally. The data is gathered from <b>nwss2300_sta_ip()</b>.</p>
<dl> 
<dt>$nwss2300-&gt;<b>at_paddr()</b></dt> 
<dd>Returns reference to hash of Pseudo Arp Cache Entries to MAC address</dd> 
<dt>$nwss2300-&gt;<b>at_netaddr()</b></dt> 
<dd>Returns reference to hash of Pseudo Arp Cache Entries to IP Address</dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> information</h3>
<p>These methods emulate <i>ENTITY-MIB</i> Physical Table methods using <i>NTWS-AP-STATUS-MIB</i>. Thin APs are included as subcomponents of the wireless controller.</p>
<dl> 
<dt>$nwss2300-&gt;<b>e_index()</b></dt> 
<dd>Returns reference to hash. Key: IID and Value: Integer. The index for APs is created with an integer representation of the last three octets of the AP MAC address.</dd> 
<dt>$nwss2300-&gt;<b>e_class()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: General hardware type. Return ap for wireless access points.</dd> 
<dt>$nwss2300-&gt;<b>e_descr()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name.</dd> 
<dt>$nwss2300-&gt;<b>e_model()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Model name.</dd> 
<dt>$nwss2300-&gt;<b>e_name()</b></dt> 
<dd>More computer friendly name of entity. Name is either 'WLAN Controller' or 'AP'.</dd> 
<dt>$nwss2300-&gt;<b>e_vendor()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: avaya.</dd> 
<dt>$nwss2300-&gt;<b>e_serial()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Serial number.</dd> 
<dt>$nwss2300-&gt;<b>e_pos()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The relative position among all entities sharing the same parent.</dd> 
<dt>$nwss2300-&gt;<b>e_type()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Type of component.</dd> 
<dt>$nwss2300-&gt;<b>e_fwver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Firmware revision.</dd> 
<dt>$nwss2300-&gt;<b>e_swver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Software revision.</dd> 
<dt>$nwss2300-&gt;<b>e_parent()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The value of <b>e_index()</b> for the entity which 'contains' this entity.</dd>
</dl>
