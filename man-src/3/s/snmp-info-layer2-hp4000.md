---
title: "SNMP::Info::Layer2::HP4000(3)"
name: "snmp-info-layer2-hp4000"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-hp4000/"
description: "SNMP::Info::Layer2::HP4000 – SNMP Interface to older HP ProCurve Switches (1600, 2400, 2424M, 4000 and 8000)"
---

<p>SNMP::Info::Layer2::HP4000 – SNMP Interface to older HP ProCurve Switches (1600, 2400, 2424M, 4000 and 8000)</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $hp = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $hp-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a HP ProCurve Switch via SNMP.</p>
<p>Note: Some HP Switches will connect via SNMP version 1, but a lot of config data will not be available. Make sure you try and connect with Version 2 first, and then fail back to version 1.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 
 
<dt>SNMP::Info::MAU</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>RFC1271-MIB</i></dt> 
<dd>Included in V2 mibs from Cisco</dd> 
<dt><i>HP-ICF-OID</i></dt> 
 
<dt><i>HP-VLAN</i></dt> 
<dd>(this MIB new with SNMP::Info 0.8)</dd> 
<dt><i>STATISTICS-MIB</i></dt> 
 
<dt><i>NETSWITCH-MIB</i></dt> 
 
<dt><i>CONFIG-MIB</i></dt> 

</dl>
<p>The last five MIBs listed are from HP and can be found at &lt;http://www.hp.com/rnd/software&gt; or &lt;http://www.hp.com/rnd/software/MIBs.htm&gt;</p> <h2>Change Log</h2>
<p>Version 0.4 - Removed <i>ENTITY-MIB</i> e_*() methods to separate sub-class - SNMP::Info::Entity</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$hp-&gt;<b>cpu()</b></dt> 
<dd>Returns CPU Utilization in percentage.</dd> 
<dt>$hp-&gt;<b>log()</b></dt> 
<dd>Returns all the log entries from the switch's log that are not Link up or down messages.</dd> 
<dt>$hp-&gt;<b>mem_free()</b></dt> 
<dd>Returns bytes of free memory</dd> 
<dt>$hp-&gt;<b>mem_total()</b></dt> 
<dd>Return bytes of total memory</dd> 
<dt>$hp-&gt;<b>mem_used()</b></dt> 
<dd>Returns bytes of used memory</dd> 
<dt>$hp-&gt;<b>model()</b></dt> 
<dd>Returns the model number of the HP Switch. Will translate between the HP Part number and the common model number with this map :  <pre> %MODEL_MAP = (
                'J4093A' =&gt; '2424M',
                'J4110A' =&gt; '8000M',
                'J4120A' =&gt; '1600M',
                'J4121A' =&gt; '4000M',
                'J4122A' =&gt; '2400M',
                'J4122B' =&gt; '2424M',
                );
    </pre> </dd> 
<dt>$hp-&gt;<b>os()</b></dt> 
<dd>Returns hp</dd> 
<dt>$hp-&gt;<b>os_bin()</b></dt> 
<dd>&quot;hpSwitchRomVersion.0&quot;</dd> 
<dt>$hp-&gt;<b>os_ver()</b></dt> 
<dd>Tries to use <b>os_version()</b> and if that fails will try and cull the version from the description field.</dd> 
<dt>$hp-&gt;<b>os_version()</b></dt> 
<dd>&quot;hpSwitchOsVersion.0&quot;</dd> 
<dt>$hp-&gt;<b>serial()</b></dt> 
<dd>Returns serial number if available through SNMP</dd> 
<dt>$hp-&gt;<b>slots()</b></dt> 
<dd>Returns number of entries in $hp-&gt;e_name that have 'slot' in them.</dd> 
<dt>$hp-&gt;<b>vendor()</b></dt> 
<dd>hp</dd> 
<dt>$hp-&gt;<b>fan()</b></dt> 
<dd>Returns fan status</dd> 
<dt>$hp-&gt;<b>ps1_status()</b></dt> 
<dd>Power supply 1 status</dd> 
<dt>$hp-&gt;<b>ps2_status()</b></dt> 
<dd>Power supply 2 status</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Globals imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$hp-&gt;<b>interfaces()</b></dt> 
<dd>Uses $hp-&gt;<b>i_description()</b></dd> 
<dt>$hp-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex.</dd> 
<dt>$hp-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of IIDs to admin duplex setting.</dd> 
<dt>$hp-&gt;<b>vendor_i_type()</b></dt> 
<dd>Returns reference to hash of IIDs to HP specific port type (&quot;hpSwitchPortType&quot;).</dd> 
<dt>$hp-&gt;<b>i_name()</b></dt> 
<dd>Crosses <b>i_name()</b> with $hp-&gt;<b>e_name()</b> using $hp-&gt;<b>e_port()</b> and <b>i_alias()</b></dd> 
<dt>$hp-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the PVID (default VLAN) or untagged port when using <i>HP-VLAN</i>.</dd> 
<dt>$hp-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the egress list for the port. It is the union of tagged, untagged, and auto ports.  <pre>  Example:
  my $interfaces = $hp-&gt;interfaces();
  my $vlans      = $hp-&gt;i_vlan_membership();
  foreach my $iid (sort keys %$interfaces) {
    my $port = $interfaces-&gt;{$iid};
    my $vlan = join(',', sort(@{$vlans-&gt;{$iid}}));
    print &quot;Port: $port VLAN: $vlan\n&quot;;
  }
    </pre> </dd> 
<dt>$hp-&gt;<b>i_vlan_membership_untagged()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the untagged egress list for the port.</dd> 
<dt>$hp-&gt;<b>v_index()</b></dt> 
<dd>Returns VLAN IDs</dd> 
<dt>$hp-&gt;<b>v_name()</b></dt> 
<dd>Returns VLAN names</dd> 
<dt>$hp-&gt;<b>bp_index()</b></dt> 
<dd>Returns reference to hash of bridge port table entries map back to interface identifier (iid) <p>Returns (&quot;ifIndex&quot;) for both key and value for 1600, 2424, 4000, and 8000 models since they seem to have problems with <i>BRIDGE-MIB</i></p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt><b>set_i_vlan()</b></dt> 
 
<dt><b>set_i_vlan_tagged()</b></dt> 

</dl>
