---
title: "SNMP::Info::LLDP(3)"
name: "snmp-info-lldp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-lldp/"
description: "SNMP::Info::LLDP – SNMP Interface to the Link Layer Discovery Protocol (LLDP)"
---

<p>SNMP::Info::LLDP – SNMP Interface to the Link Layer Discovery Protocol (LLDP)</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> my $lldp = new SNMP::Info (
                             AutoSpecify =&gt; 1,
                             Debug       =&gt; 1,
                             DestHost    =&gt; 'router',
                             Community   =&gt; 'public',
                             Version     =&gt; 2
                           );
 my $class = $lldp-&gt;class();
 print " Using device sub class : $class\n";
 $haslldp   = $lldp-&gt;hasLLDP() ? 'yes' : 'no';
 # Print out a map of device ports with LLDP neighbors:
 my $interfaces    = $lldp-&gt;interfaces();
 my $lldp_if       = $lldp-&gt;lldp_if();
 my $lldp_ip       = $lldp-&gt;lldp_ip();
 my $lldp_port     = $lldp-&gt;lldp_port();
 foreach my $lldp_key (keys %$lldp_ip){
    my $iid           = $lldp_if-&gt;{$lldp_key};
    my $port          = $interfaces-&gt;{$iid};
    my $neighbor      = $lldp_ip-&gt;{$lldp_key};
    my $neighbor_port = $lldp_port-&gt;{$lldp_key};
    print "Port : $port connected to $neighbor / $neighbor_port\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::LLDP is a subclass of SNMP::Info that provides an object oriented interface to LLDP information through SNMP.</p>
<p>LLDP is a Layer 2 protocol that allows a network device to advertise its identity and capabilities on the local network providing topology information. The protocol is defined in the IEEE standard 802.1AB.</p>
<p>Create or use a device subclass that inherits this class. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>LLDP-MIB</i></dt> 
 
<dt><i>LLDP-EXT-MED-MIB</i></dt> 
 
<dt><i>LLDP-EXT-DOT1-MIB</i></dt> 
 
<dt><i>LLDP-EXT-DOT3-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$lldp-&gt;<b>hasLLDP()</b></dt> 
<dd>Is LLDP is active in this device? <p>Note: LLDP may be active, but nothing in &quot;lldpRemoteSystemsData&quot; Tables so the device would not return any useful topology information.</p> </dd> 
<dt>$lldp-&gt;<b>lldp_sysname()</b></dt> 
<dd>The string value used to identify the system name of the local system. If the local agent supports IETF RFC 3418, &quot;lldpLocSysName&quot; object should have the same value of &quot;sysName&quot; object. <p>Nulls are removed before the value is returned.</p> <p>(&quot;lldpLocSysName&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_sysdesc()</b></dt> 
<dd>The string value used to identify the system description of the local system. If the local agent supports IETF RFC 3418, &quot;lldpLocSysDesc&quot; object should have the same value of &quot;sysDesc&quot; object. <p>Nulls are removed before the value is returned.</p> <p>(&quot;lldpLocSysDesc&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_sys_cap()</b></dt> 
<dd>Returns which system capabilities are enabled on the local system. Results are munged into an ascii binary string, LSB. Each digit represents a bit from the table below:</dd>
</dl> <dl> 
<dt>Bit '<b>other</b>(0)' indicates that the system has capabilities other than those listed below.</dt> 
 
<dt>Bit '<b>repeater</b>(1)' indicates that the system has repeater capability.</dt> 
 
<dt>Bit '<b>bridge</b>(2)' indicates that the system has bridge capability.</dt> 
 
<dt>Bit '<b>wlanAccessPoint</b>(3)' indicates that the system has WLAN access point capability.</dt> 
 
<dt>Bit '<b>router</b>(4)' indicates that the system has router capability.</dt> 
 
<dt>Bit '<b>telephone</b>(5)' indicates that the system has telephone capability.</dt> 
 
<dt>Bit '<b>docsisCableDevice</b>(6)' indicates that the system has DOCSIS Cable Device capability (IETF RFC 2669 &amp; 2670).</dt> 
 
<dt>Bit '<b>stationOnly</b>(7)' indicates that the system has only station capability and nothing else.&quot;</dt> 

</dl> <p>(&quot;lldpLocSysCapEnabled&quot;)</p> <dl> 
<dt>$lldp-&gt;<b>lldp_loc_id()</b></dt> 
<dd>The string value used to identify the chassis component associated with the local system. <p>(&quot;lldpLocChassisId&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_loc_id_type()</b></dt> 
<dd>The type of encoding used to identify the chassis associated with the local system. <p>This is used by the above method to decode the octet string in &quot;lldpLocChassisId&quot;</p> <p>(&quot;lldpLocChassisIdSubtype&quot;)</p> </dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$lldp-&gt;<b>lldp_id()</b></dt> 
<dd>Returns the string value used to identify the chassis component associated with the remote system. <p>(&quot;lldpRemChassisId&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_if()</b></dt> 
<dd>Returns the mapping to the SNMP Interface Table. Tries to cross reference (&quot;lldpLocPortDesc&quot;) with (&quot;ifDescr&quot;) and (&quot;ifAlias&quot;) to get (&quot;ifIndex&quot;), if unable defaults to (&quot;lldpRemLocalPortNum&quot;).</dd> 
<dt>$lldp-&gt;<b>lldp_ip()</b></dt> 
<dd>Returns remote IPv4 address. Returns for all other address types, use lldp_addr if you want any return address type.</dd> 
<dt>$lldp-&gt;<b>lldp_ipv6()</b></dt> 
<dd>Returns remote IPv6 address, if known. Returns for all other address types, use lldp_addr if you don't care about return address type.</dd> 
<dt>$lldp-&gt;<b>lldp_mac()</b></dt> 
<dd>Returns remote (management) MAC address, if known. Returns for all other address types, use lldp_addr if you don't care about return address type.</dd> 
<dt>$lldp-&gt;<b>lldp_addr()</b></dt> 
<dd>Returns remote address. Type may be any IANA Address Family Number. Currently only returns IPv4, IPv6 or MAC addresses. If the remote device returns more than one address type, this method will give only one. Which one is returned is decided by chance, phase of the moon and Perl hash ordering. <p>Use lldp_mac, lldp_ip or lldp_ipv6 if you want a specific address type.</p> </dd> 
<dt>$lldp-&gt;<b>lldp_port()</b></dt> 
<dd>Returns remote port ID</dd> 
<dt>$lldp-&gt;<b>lldp_platform()</b></dt> 
<dd>Tries to return something useful from lldp_rem_sysdesc() or lldp_rem_sysname().</dd> 
<dt>$lldp-&gt;<b>lldp_cap()</b></dt> 
<dd>Returns hash of arrays with each array containing the system capabilities supported by the remote system. Possible elements in the array are enumerated from &quot;LldpSystemCapabilitiesMap&quot;.</dd> 
<dt>$lldp-&gt;<b>lldp_media_cap()</b></dt> 
<dd>Returns hash of arrays with each array containing the media capabilities supported by the remote system. Possible elements in the array are enumerated from &quot;LldpXMedCapabilities&quot;.</dd>
</dl> <h3>LLDP Remote Table (&quot;lldpRemTable&quot;)</h3>
<dl> 
<dt>$lldp-&gt;<b>lldp_rem_id_type()</b></dt> 
<dd>Returns the type of encoding used to identify the chassis associated with the remote system. <p>(&quot;lldpRemChassisIdSubtype&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_id()</b></dt> 
<dd>Returns the string value used to identify the chassis component associated with the remote system. <p>(&quot;lldpRemChassisId&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_pid_type()</b></dt> 
<dd>Returns the type of port identifier encoding used in the associated &quot;lldpRemPortId&quot; object. <p>(&quot;lldpRemPortIdSubtype&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_pid()</b></dt> 
<dd>Returns the string value used to identify the port component associated with the remote system. <p>(&quot;lldpRemPortId&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_desc()</b></dt> 
<dd>Returns the string value used to identify the description of the given port associated with the remote system. <p>Nulls are removed before the value is returned.</p> <p>(&quot;lldpRemPortDesc&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_sysname()</b></dt> 
<dd>Returns the string value used to identify the system name of the remote system. <p>Nulls are removed before the value is returned.</p> <p>(&quot;lldpRemSysName&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_sysdesc()</b></dt> 
<dd>Returns the string value used to identify the system description of the remote system. <p>Nulls are removed before the value is returned.</p> <p>(&quot;lldpRemSysDesc&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_hw_rev()</b></dt> 
<dd>Returns the string value used to identify the hardware revision of the remote system. Nulls are removed before the value is returned. <p>(&quot;lldpXMedRemHardwareRev&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_fw_rev()</b></dt> 
<dd>Returns the string value used to identify the firmware revision of the remote system. Nulls are removed before the value is returned. <p>(&quot;lldpXMedRemHardwareRev&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_sw_rev()</b></dt> 
<dd>Returns the string value used to identify the software revision of the remote system. Nulls are removed before the value is returned. <p>(&quot;lldpXMedRemSoftwareRev&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_serial()</b></dt> 
<dd>Returns the string value used to identify the serial number of the remote system. Nulls are removed before the value is returned. <p>(&quot;lldpXMedRemSerialNum&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_vendor()</b></dt> 
<dd>Returns the string value used to identify the manufacturer of the remote system. Nulls are removed before the value is returned. <p>(&quot;lldpXMedRemMfgName&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_asset()</b></dt> 
<dd>Returns the string value used to identify the asset number of the remote system. Nulls are removed before the value is returned. <p>(&quot;lldpXMedRemAssetID&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_model()</b></dt> 
<dd>Returns the string value used to identify the model of the remote system. Nulls are removed before the value is returned. <p>(&quot;lldpXMedRemModelName&quot;)</p> </dd> 
<dt>$lldp-&gt;<b>lldp_rem_media_cap_spt()</b></dt> 
<dd>Returns which media capabilities are supported on the remote system. Results are munged into an ascii binary string, LSB.</dd> 
<dt>$lldp-&gt;<b>lldp_rem_media_cap()</b></dt> 
<dd>Returns which media capabilities are enabled on the remote system. Results are munged into an ascii binary string, LSB.</dd> 
<dt>$lldp-&gt;<b>lldp_rem_sys_cap()</b></dt> 
<dd>Returns which system capabilities are enabled on the remote system. Results are munged into an ascii binary string, LSB. Each digit represents a bit from the table below:</dd>
</dl> <dl> 
<dt>Bit '<b>other</b>(0)' indicates that the system has capabilities other than those listed below.</dt> 
 
<dt>Bit '<b>repeater</b>(1)' indicates that the system has repeater capability.</dt> 
 
<dt>Bit '<b>bridge</b>(2)' indicates that the system has bridge capability.</dt> 
 
<dt>Bit '<b>wlanAccessPoint</b>(3)' indicates that the system has WLAN access point capability.</dt> 
 
<dt>Bit '<b>router</b>(4)' indicates that the system has router capability.</dt> 
 
<dt>Bit '<b>telephone</b>(5)' indicates that the system has telephone capability.</dt> 
 
<dt>Bit '<b>docsisCableDevice</b>(6)' indicates that the system has DOCSIS Cable Device capability (IETF RFC 2669 &amp; 2670).</dt> 
 
<dt>Bit '<b>stationOnly</b>(7)' indicates that the system has only station capability and nothing else.&quot;</dt> 

</dl> <p>(&quot;lldpRemSysCapEnabled&quot;)</p>
