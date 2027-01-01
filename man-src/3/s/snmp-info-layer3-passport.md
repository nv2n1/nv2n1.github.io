---
title: "SNMP::Info::Layer3::Passport(3)"
name: "snmp-info-layer3-passport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-passport/"
description: "SNMP::Info::Layer3::Passport – SNMP Interface to modular Avaya Ethernet Routing Switch 8000 Series and VSP 9000 Series switches."
---

<p>SNMP::Info::Layer3::Passport – SNMP Interface to modular Avaya Ethernet Routing Switch 8000 Series and VSP 9000 Series switches.</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $passport = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $passport-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for modular Avaya Ethernet Routing Switch 8000 Series (formerly Nortel/Bay Passport/Accelar) and VSP 9000 Series switches.</p>
<p>These devices have some of the same characteristics as the stackable Avaya Ethernet Switches (Baystack). For example, extended interface information is gleaned from <i>RAPID-CITY</i>.</p>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>

<pre> my $passport = new SNMP::Info::Layer3::Passport(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::SONMP</dt> 
 
<dt>SNMP::Info::RapidCity</dt> 
 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::SONMP for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::RapidCity for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$passport-&gt;<b>model()</b></dt> 
<dd>Returns model type. Checks $passport-&gt;<b>id()</b> against the <i>RAPID-CITY-MIB</i> and then parses out &quot;rcA&quot;.</dd> 
<dt>$passport-&gt;<b>vendor()</b></dt> 
<dd>Returns 'avaya'</dd> 
<dt>$passport-&gt;<b>os()</b></dt> 
<dd>Returns 'passport'</dd> 
<dt>$passport-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from &quot;sysDescr&quot;</dd> 
<dt>$passport-&gt;<b>serial()</b></dt> 
<dd>Returns (&quot;rcChasSerialNumber&quot;)</dd> 
<dt>$passport-&gt;<b>root_ip()</b></dt> 
<dd>Returns the primary IP used to communicate with the device. Returns the first found: CLIP (CircuitLess IP), Management Virtual IP (&quot;rcSysVirtualIpAddr&quot;), OSPF Router ID (&quot;ospfRouterId&quot;), SONMP Advertised IP Address.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$passport-&gt;<b>index_factor()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Returns 64 for 8600, 16 for Accelar.</dd> 
<dt>$passport-&gt;<b>port_offset()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Returns 1.</dd> 
<dt>$passport-&gt;<b>slot_offset()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Returns 0.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::SONMP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::SONMP for details.</p> <h3>Global Methods imported from SNMP::Info::RapidCity</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::RapidCity for details.</p> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$passport-&gt;<b>i_index()</b></dt> 
<dd>Returns SNMP IID to Interface index. Extends (&quot;ifIndex&quot;) by adding the index of the CPU virtual management IP (if present), each CPU Ethernet port, and each VLAN to ensure the virtual router ports are captured.</dd> 
<dt>$passport-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to the map between IID and physical Port. <p>Slot and port numbers on the Passport switches are determined by the formula: port = (&quot;ifIndex % index_factor&quot;) + port_offset, slot = int(&quot;ifIndex / index_factor&quot;).</p> <p>The physical port name is returned as slot.port. CPU Ethernet ports are prefixed with CPU and VLAN interfaces are returned as the VLAN ID prefixed with Vlan.</p> </dd> 
<dt>$passport-&gt;<b>i_mac()</b></dt> 
<dd>MAC address of the interface. Note this is just the MAC of the port, not anything connected to it.</dd> 
<dt>$passport-&gt;<b>i_description()</b></dt> 
<dd>Description of the interface. Usually a little longer single word name that is both human and machine friendly. Not always.</dd> 
<dt>$passport-&gt;<b>i_name()</b></dt> 
<dd>Crosses <b>rc_alias()</b> (&quot;rcPortName&quot;) with <b>ifAlias()</b> and returns the human set port name if exists.</dd> 
<dt>$passport-&gt;<b>ip_index()</b></dt> 
<dd>Maps the IP Table to the IID. Extends (&quot;ipAdEntIfIndex&quot;) by adding the index of the CPU virtual management IP (if present) and each CPU Ethernet port.</dd> 
<dt>$passport-&gt;<b>ip_netmask()</b></dt> 
<dd>Extends (&quot;ipAdEntNetMask&quot;) by adding the mask of the CPU virtual management IP (if present) and each CPU Ethernet port.</dd> 
<dt>$passport-&gt;<b>bp_index()</b></dt> 
<dd>Returns reference to hash of bridge port table entries map back to interface identifier (iid) <p>Returns (&quot;ifIndex&quot;) for both key and value since some devices seem to have problems with <i>BRIDGE-MIB</i></p> </dd>
</dl> <h3>Forwarding Table</h3>
<p>These methods utilize, in order; <i>Q-BRIDGE-MIB</i>, <i>BRIDGE-MIB</i>, and <i>RAPID-CITY</i> to obtain the forwarding table information.</p>
<dl> 
<dt>$passport-&gt;<b>fw_mac()</b></dt> 
<dd>Returns reference to hash of forwarding table MAC Addresses <p>(&quot;dot1qTpFdbAddress&quot;), (&quot;dot1dTpFdbAddress&quot;), (&quot;rcBridgeTpFdbAddress&quot;)</p> </dd> 
<dt>$passport-&gt;<b>fw_port()</b></dt> 
<dd>Returns reference to hash of forwarding table entries port interface identifier (iid) <p>(&quot;dot1qTpFdbPort&quot;), (&quot;dot1dTpFdbPort&quot;), (&quot;rcBridgeTpFdbPort&quot;)</p> </dd> 
<dt>$passport-&gt;<b>fw_status()</b></dt> 
<dd>Returns reference to hash of forwarding table entries status <p>(&quot;dot1qTpFdbStatus&quot;), (&quot;dot1dTpFdbStatus&quot;), (&quot;rcBridgeTpFdbStatus&quot;)</p> </dd> 
<dt>$passport-&gt;<b>qb_fw_vlan()</b></dt> 
<dd>Returns reference to hash of forwarding table entries VLAN ID <p>(&quot;dot1qFdbId&quot;), (&quot;rcBridgeTpFdbVlanId&quot;)</p> </dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> information</h3>
<p>These devices do not support <i>ENTITY-MIB</i>. These methods emulate Physical Table methods using the <i>RAPID-CITY MIB</i>.</p>
<dl> 
<dt>$passport-&gt;<b>e_index()</b></dt> 
<dd>Returns reference to hash. Key and Value: Integer. The index is created by combining the slot, module, and position into a five or six digit integer. Slot can be either one or two digits while the module and position are each two digits padded with leading zero if required.</dd> 
<dt>$passport-&gt;<b>e_class()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: General hardware type. This class only returns container, module, and power supply types.</dd> 
<dt>$passport-&gt;<b>e_descr()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name.</dd> 
<dt>$passport-&gt;<b>e_name()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name.</dd> 
<dt>$passport-&gt;<b>e_hwver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Hardware version.</dd> 
<dt>$passport-&gt;<b>e_vendor()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: avaya.</dd> 
<dt>$passport-&gt;<b>e_serial()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Serial number.</dd> 
<dt>$passport-&gt;<b>e_pos()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The relative position among all entities sharing the same parent.</dd> 
<dt>$passport-&gt;<b>e_type()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Type of component/sub-component.</dd> 
<dt>$passport-&gt;<b>e_parent()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The value of <b>e_index()</b> for the entity which 'contains' this entity. A value of zero indicates	this entity is not contained in any other entity.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::SONMP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::SONMP for details.</p> <h3>Table Methods imported from SNMP::Info::RapidCity</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::RapidCity for details.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
