---
title: "SNMP::Info::Layer2::C1900(3)"
name: "snmp-info-layer2-c1900"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-c1900/"
description: "SNMP::Info::Layer2::C1900 – SNMP Interface to data from Cisco Catalyst 1900 Network Switches running CatOS"
---

<p>SNMP::Info::Layer2::C1900 – SNMP Interface to data from Cisco Catalyst 1900 Network Switches running CatOS</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $c1900 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 1
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $c1900-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Catalyst 1900 device through SNMP. See SNMP::Info for full documentation</p>
<p>Note that most of these devices only talk SNMP version 1, but not all.</p> <h3>Inherited classes</h3>
<dl> 
<dt>SNMP::Info::CDP</dt> 
 
<dt>SNMP::Info::CiscoStats</dt> 
 
<dt>SNMP::Info::CiscoConfig</dt> 
 
<dt>SNMP::Info::CiscoStpExtensions</dt> 
 
<dt>SNMP::Info::CiscoAgg</dt> 
 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>STAND-ALONE-ETHERNET-SWITCH-MIB (ESSWITCH-MIB)</i></dt> 
<dd><i>ESSWITCH-MIB</i> is included in the Version 1 MIBs from Cisco.</dd>
</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::CDP for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoStats for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoConfig for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoStpExtensions for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoAgg for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$c1900-&gt;<b>c1900_flash_status()</b></dt> 
<dd>Usually contains the version of the software loaded in flash. Used by <b>os_ver()</b> <p>&quot;STAND-ALONE-ETHERNET-SWITCH-MIB::upgradeFlashBankStatus&quot;</p> </dd> 
<dt>$c1900-&gt;<b>os()</b></dt> 
<dd>Returns 'catalyst'</dd> 
<dt>$c1900-&gt;<b>os_ver()</b></dt> 
<dd>Returns CatOS version if obtainable. First tries to use SNMP::Info::CiscoStats-&gt;<b>os_ver()</b> . If that fails then it checks for the presence of $c1900-&gt;<b>c1900_flash_status()</b> and culls the version from there.</dd> 
<dt>$c1900-&gt;<b>vendor()</b></dt> 
<dd>Returns 'cisco'</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$c1900-&gt;<b>cisco_comm_indexing()</b></dt> 
<dd>Returns 1. Use vlan indexing.</dd> 
<dt>$c1900-&gt;bulkwalk_no</dt> 
<dd>Return 1. Bulkwalk is turned off for this class.</dd>
</dl> <h3>Globals imported from SNMP::Info::CDP</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::CDP for details.</p> <h3>Globals imported from SNMP::Info::CiscoStats</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::CiscoStats for details.</p> <h3>Globals imported from SNMP::Info::CiscoConfig</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::CiscoConfig for details.</p> <h3>Globals imported from SNMP::Info::CiscoStpExtensions</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::CiscoStpExtensions for details.</p> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$c1900-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to the map between IID and physical Port.</dd> 
<dt>$c1900-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex</dd> 
<dt>$c1900-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of IIDs to admin duplex setting</dd> 
<dt>$c1900-&gt;<b>i_name()</b></dt> 
<dd>Crosses &quot;ifName&quot; with $c1900-&gt;<b>c1900_p_name()</b> and returns the human set port name if exists.</dd> 
<dt>$c1900-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between the interface and the VLAN / bridge group if overlap is not enabled.</dd> 
<dt>$c1900-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = interface, value = array of VLAN / bridge group IDs.  <pre>  Example:
  my $interfaces = $c1900-&gt;interfaces();
  my $vlans      = $c1900-&gt;i_vlan_membership();
  foreach my $iid (sort keys %$interfaces) {
    my $port = $interfaces-&gt;{$iid};
    my $vlan = join(',', sort(@{$vlans-&gt;{$iid}}));
    print &quot;Port: $port VLAN: $vlan\n&quot;;
  }
    </pre> </dd> 
<dt>$c1900-&gt;<b>i_vlan_membership_untagged()</b></dt> 
<dd>Unsupported, returns nothing.</dd> 
<dt>$c1900-&gt;<b>bp_index()</b></dt> 
<dd>Returns a bp_index that contains the original bp_index entries and extra entries for those interfaces listed in if_index, as some C1900 devices do not return complete bp_indexes.</dd>
</dl> <h3><i>STAND-ALONE-ETHERNET-SWITCH-MIB</i> Switch Port Table Entries:</h3>
<dl> 
<dt>$c1900-&gt;<b>c1900_p_index()</b></dt> 
<dd>Maps the Switch Port Table to the IID <p>&quot;swPortIfIndex&quot;</p> </dd> 
<dt>$c1900-&gt;<b>c1900_p_duplex()</b></dt> 
<dd>Gives Port Duplex Info <p>(&quot;swPortDuplexStatus&quot;)</p> </dd> 
<dt>$c1900-&gt;<b>c1900_p_duplex_admin()</b></dt> 
<dd>Gives admin setting for Duplex Info <p>(&quot;swPortFullDuplex&quot;)</p> </dd> 
<dt>$c1900-&gt;<b>c1900_p_name()</b></dt> 
<dd>Gives human set name for port <p>(&quot;swPortName&quot;)</p> </dd> 
<dt>$c1900-&gt;<b>c1900_p_up_admin()</b></dt> 
<dd>Gives Admin status of port enabled. <p>(&quot;swPortAdminStatus&quot;)</p> </dd> 
<dt>$c1900-&gt;<b>c1900_p_type()</b></dt> 
<dd>Gives Type of port, i.e. &quot;general-ethernet&quot; <p>(&quot;swPortMediaCapability&quot;)</p> </dd> 
<dt>$c1900-&gt;<b>c1900_p_media()</b></dt> 
<dd>Gives the media of the port , i.e. &quot;&quot;fiber-sc&quot;&quot; <p>(&quot;swPortConnectorType&quot;)</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::CDP</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::CDP for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoStats</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::CiscoStats for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoConfig</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::CiscoConfig for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoStpExtensions</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::CiscoStpExtensions for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoAgg</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::CiscoAgg for details.</p> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt>$c1900-&gt;set_i_duplex_admin(duplex, ifIndex)</dt> 
<dd>Sets port duplex, must be supplied with duplex and port &quot;ifIndex&quot;. Speed choices are 'auto', 'half', 'full'.  <pre>  Example:
  my %if_map = reverse %{$c1900-&gt;interfaces()};
  $c1900-&gt;set_i_duplex_admin('auto', $if_map{'1'})
    or die &quot;Couldn't change port duplex. &quot;,$c1900-&gt;error(1);
    </pre> </dd>
</dl>
