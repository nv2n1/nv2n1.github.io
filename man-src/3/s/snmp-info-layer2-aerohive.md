---
title: "SNMP::Info::Layer2::Aerohive(3)"
name: "snmp-info-layer2-aerohive"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-aerohive/"
description: "SNMP::Info::Layer2::Aerohive – SNMP Interface to Aerohive / Extreme access points"
---

<p>SNMP::Info::Layer2::Aerohive – SNMP Interface to Aerohive / Extreme access points</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $aerohive = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $aerohive-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from an Aerohive / Extreme wireless access point through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>AH-SYSTEM-MIB</i></dt> 
 
<dt><i>AH-INTERFACE-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP.</p>
<dl> 
<dt>$aerohive-&gt;<b>vendor()</b></dt> 
<dd>Returns 'aerohive'.</dd> 
<dt>$aerohive-&gt;<b>os()</b></dt> 
<dd>Returns 'hiveos', also for devices running IQ Engine code.</dd> 
<dt>$aerohive-&gt;<b>serial()</b></dt> 
<dd>Returns the serial number extracted from &quot;ahSystemSerial&quot; or defer to imported modules.</dd> 
<dt>$aerohive-&gt;<b>os_ver()</b></dt> 
<dd>Returns the OS version extracted from &quot;ahFirmwareVersion&quot; or &quot;sysDescr&quot; as fallback.</dd> 
<dt>$aerohive-&gt;<b>mac()</b></dt> 
<dd>Returns the base mac address of the aerohive unit from an undocumented snmp oid. if this oid is not available it will walk all interfaces and return the lowest numbered mac address.</dd> 
<dt>$aerohive-&gt;<b>model()</b></dt> 
<dd>Returns &quot;ahDeviceMode&quot;, if that's not available the model is extracted from &quot;sysDescr&quot;.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$aerohive-&gt;<b>layers()</b></dt> 
<dd>Returns 00000111. Layer 2 and Layer 3 functionality through proprietary MIBs.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$aerohive-&gt;<b>i_ssidlist()</b></dt> 
<dd>Returns reference to hash. SSID's recognized by the radio interface.</dd> 
<dt>$aerohive-&gt;<b>i_ssidmac()</b></dt> 
<dd>With the same keys as i_ssidlist, returns the Basic service set identification (BSSID), MAC address, the AP is using for the SSID.</dd> 
<dt>$aerohive-&gt;<b>i_80211channel()</b></dt> 
<dd>Returns reference to hash. Current operating frequency channel of the radio interface. <p>&quot;ahRadioChannel&quot;</p> </dd> 
<dt>$aerohive-&gt;<b>dot11_cur_tx_pwr_mw()</b></dt> 
<dd>Returns reference to hash. Current transmit power, in milliwatts, of the radio interface. <p>&quot;ahRadioTxPower&quot;</p> </dd> 
<dt>$aerohive-&gt;<b>cd11_port()</b></dt> 
<dd>Returns radio interfaces.</dd> 
<dt>$aerohive-&gt;<b>cd11_mac()</b></dt> 
<dd>Returns client radio interface MAC addresses.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$aerohive-&gt;<b>interfaces()</b></dt> 
<dd>Only return interfaces which have an entry in ahIfName as well. This halts the creation of ghost interfaces.</dd> 
<dt>$aerohive-&gt;<b>bp_index()</b></dt> 
<dd>Simulates bridge MIB by returning reference to a hash mapping <b>i_index()</b> to the interface iid.</dd> 
<dt>$aerohive-&gt;<b>qb_fw_port()</b></dt> 
<dd>Returns reference to hash of forwarding table entries port interface identifier (iid).</dd> 
<dt>$aerohive-&gt;<b>qb_fw_mac()</b></dt> 
<dd>Returns reference to hash of forwarding table MAC Addresses. <p>&quot;ahClientMac&quot;</p> </dd> 
<dt>$aerohive-&gt;<b>qb_fw_vlan()</b></dt> 
<dd>Returns reference to hash of forwarding table entries VLAN ID. <p>&quot;ahClientVLAN&quot;</p> </dd>
</dl> <h3>Arp Cache Table Augmentation</h3>
<p>The AP has knowledge of MAC-&gt;IP mappings for wireless clients. Augmenting the arp cache data with these MAC-&gt;IP mappings enables visibility for stations that only communicate locally.</p>
<dl> 
<dt>$aerohive-&gt;<b>at_paddr()</b></dt> 
<dd>&quot;ahClientMac&quot;</dd> 
<dt>$aerohive-&gt;<b>at_netaddr()</b></dt> 
<dd>&quot;ahClientIP&quot;</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
