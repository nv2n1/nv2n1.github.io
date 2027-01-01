---
title: "SNMP::Info::Layer2::Aironet(3)"
name: "snmp-info-layer2-aironet"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-aironet/"
description: "SNMP::Info::Layer2::Aironet – SNMP Interface to Cisco Aironet devices running IOS."
---

<p>SNMP::Info::Layer2::Aironet – SNMP Interface to Cisco Aironet devices running IOS.</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $aironet = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $aironet-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides interface to SNMP Data available on newer Aironet devices running Cisco IOS.</p>
<p>Note there are two classes for Aironet devices :</p>
<dl> 
<dt>SNMP::Info::Layer3::Aironet</dt> 
<dd>This class is for devices running Aironet software (older)</dd> 
<dt>SNMP::Info::Layer2::Aironet</dt> 
<dd>This class is for devices running Cisco IOS software (newer)</dd>
</dl>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>
<p>my $aironet = new SNMP::Info::Layer2::Aironet(...);</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 
 
<dt>SNMP::Info::EtherLike</dt> 
 
<dt>SNMP::Info::CiscoStats</dt> 
 
<dt>SNMP::Info::CiscoConfig</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-DOT11-ASSOCIATION-MIB</i></dt> 
 
<dt><i>CISCO-DOT11-IF-MIB</i></dt> 
 
<dt><i>CISCO-DOT11-SSID-SECURITY-MIB</i></dt> 
 
<dt><i>CISCO-POE-PD-MIB</i></dt> 
 
<dt><i>CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB</i></dt> 
 
<dt>Inherited Classes</dt> 
<dd>MIBs required by the inherited classes listed above.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$aironet-&gt;<b>vendor()</b></dt> 
<dd>Returns 'cisco'</dd> 
<dt>$aironet-&gt;<b>description()</b></dt> 
<dd>System description. Adds info from method <b>e_descr()</b> from SNMP::Info::Entity</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Globals imported from SNMP::Info::EtherLike</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::EtherLike for details.</p> <h2>TABLE METHODS</h2>
<dl> 
<dt>$aironet-&gt;<b>cd11_port()</b></dt> 
<dd>Returns radio interfaces.</dd> 
<dt>$aironet-&gt;<b>cd11_mac()</b></dt> 
<dd>Returns client radio interface MAC addresses.</dd> 
<dt>$aironet-&gt;<b>cd11_ssid()</b></dt> 
<dd>Returns radio interface ssid.</dd> 
<dt>$aironet-&gt;<b>dot11_cur_tx_pwr_mw()</b></dt> 
<dd>Current transmit power, in milliwatts, of the radio interface.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$aironet-&gt;<b>interfaces()</b></dt> 
<dd>Uses the <b>i_description()</b> field.</dd> 
<dt>$aironet-&gt;<b>i_mac()</b></dt> 
<dd>MAC address of the interface. Note this is just the MAC of the port, not anything connected to it.</dd> 
<dt>$aironet-&gt;<b>i_duplex()</b></dt> 
<dd>Crosses information from SNMP::Info::EtherLike to get duplex info for interfaces.</dd> 
<dt>$aironet-&gt;<b>bp_index()</b></dt> 
<dd>Returns reference to hash of bridge port table entries map back to interface identifier (iid)</dd> 
<dt>$aironet-&gt;<b>fw_mac()</b></dt> 
<dd>Returns reference to hash of forwarding table MAC Addresses</dd> 
<dt>$aironet-&gt;<b>fw_port()</b></dt> 
<dd>Returns reference to hash of forwarding table entries port interface identifier (iid)</dd> 
<dt>$aironet-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the PVID or default VLAN.</dd> 
<dt>$aironet-&gt;<b>v_index()</b></dt> 
<dd>Returns VLAN IDs</dd> 
<dt>$aironet-&gt;<b>v_name()</b></dt> 
<dd>Returns VLAN names</dd> 
<dt>$aironet-&gt;<b>i_ssidlist()</b></dt> 
<dd>Returns a list of SSIDs associated with interfaces. This function is &quot;MBSSID&quot; aware, so when using &quot;MBSSID&quot; can map SSIDs to the sub-interface to which they belong.</dd> 
<dt>$aironet-&gt;<b>i_ssidbcast()</b></dt> 
<dd>With the same keys as i_ssidlist, returns whether the given SSID is being broadcast.</dd> 
<dt>$aironet-&gt;<b>i_ssidmac()</b></dt> 
<dd>With the same keys as i_ssidlist, returns the Basic service set identification (BSSID), MAC address, the AP is using for the SSID.</dd> 
<dt>$aironet <b>ps1_status()</b></dt> 
<dd>Returns the PoE injector status based on &quot;cpoePdSupportedPower&quot; and &quot;cpoePdSupportedPowerMode&quot;.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Table Methods imported from SNMP::Info::EtherLike</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::EtherLike for details.</p> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$aironet-&gt;<b>munge_cd11_txrate()</b></dt> 
<dd>Converts units of half a megabit to human readable string.</dd>
</dl>
