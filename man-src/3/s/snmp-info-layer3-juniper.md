---
title: "SNMP::Info::Layer3::Juniper(3)"
name: "snmp-info-layer3-juniper"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-juniper/"
description: "SNMP::Info::Layer3::Juniper – SNMP Interface to L3 Juniper Devices"
---

<p>SNMP::Info::Layer3::Juniper – SNMP Interface to L3 Juniper Devices</p> <h2>AUTHOR</h2>
<p>Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $juniper = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $juniper-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Juniper Devices running JUNOS</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>JUNIPER-VLAN-MIB</i> dated &quot;200901090000Z&quot; or later.</dt> 
 
<dt><i>JUNIPER-CHASSIS-DEFINES-MIB</i></dt> 
 
<dt><i>JUNIPER-MIB</i></dt> 
 
<dt><i>JUNIPER-VIRTUALCHASSIS-MIB</i></dt> 
 
<dt><i>JUNIPER-L2ALD-MIB</i></dt> 

</dl> <h3>Inherited Classes' MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$juniper-&gt;<b>vendor()</b></dt> 
<dd>Returns 'juniper'</dd> 
<dt>$juniper-&gt;<b>os()</b></dt> 
<dd>Returns 'junos'</dd> 
<dt>$juniper-&gt;<b>layers()</b></dt> 
<dd>Checks forwarding table for Layer 2 support since some routers with switches do not report layers properly.</dd> 
<dt>$juniper-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted first from &quot;sysDescr&quot; or &quot;lldpLocSysDesc&quot; if not available in &quot;sysDescr&quot;.</dd> 
<dt>$juniper-&gt;<b>model()</b></dt> 
<dd>Returns the model from &quot;sysObjectID&quot;, with &quot;jnxProductName&quot; removed from the beginning.</dd> 
<dt>$juniper-&gt;<b>serial()</b></dt> 
<dd>Returns serial number <p>(&quot;jnxBoxSerialNo&quot;)</p> </dd> 
<dt>$juniper-&gt;<b>mac()</b></dt> 
<dd>Returns the MAC address used by this bridge when it must be referred to in a unique fashion. <p>(&quot;dot1dBaseBridgeAddress&quot;)</p> </dd> 
<dt>$juniper-&gt;<b>box_descr()</b></dt> 
<dd>The name, model, or detailed description of the device. <p>(&quot;jnxBoxDescr&quot;)</p> </dd> 
<dt>$juniper-&gt;<b>version()</b></dt> 
<dd>(&quot;jnxVirtualChassisMemberSWVersion&quot;)</dd> 
<dt>$juniper-&gt;<b>vc_model()</b></dt> 
<dd>(&quot;jnxVirtualChassisMemberModel&quot;)</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$juniper-&gt;<b>qb_fdb_index()</b></dt> 
<dd>Returns reference to hash: key = FDB ID, value = VLAN ID.</dd> 
<dt>$juniper-&gt;<b>v_index()</b></dt> 
<dd>Returns (&quot;jnxL2aldVlanTag&quot;) or (&quot;jnxExVlanTag&quot;) depending upon switch software version</dd> 
<dt>$juniper-&gt;<b>v_name()</b></dt> 
<dd>Returns (&quot;jnxL2aldVlanName&quot;) or (&quot;jnxExVlanName&quot;) depending upon switch software version</dd> 
<dt>$juniper-&gt;<b>v_type()</b></dt> 
<dd>Returns (&quot;jnxL2aldVlanType&quot;) or (&quot;jnxExVlanType&quot;) depending upon switch software version</dd> 
<dt>$juniper-&gt;<b>i_trunk()</b></dt> 
<dd>(&quot;jnxExVlanPortAccessMode&quot;)</dd> 
<dt>$juniper-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the PVID or default VLAN.</dd> 
<dt>$juniper-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the egress list for the port.</dd> 
<dt>$juniper-&gt;<b>i_vlan_membership_untagged()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the untagged egress list for the port.</dd> 
<dt>$juniper-&gt;<b>peth_port_ifindex()</b></dt> 
<dd>Returns reference to a hash: key= PowerEthernet MIB interface number, value = &quot;ifIndex&quot;. As Juniper does not provide a mapping function, this does it manually. For example, ge-0/0/1 registers as PowerEthernet interface '1.2'</dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> information</h3>
<p>These methods emulate <i>ENTITY-MIB</i> Physical Table methods using <i>JUNIPER-MIB</i> and <i>JUNIPER-VIRTUALCHASSIS-MIB</i>.</p>
<dl> 
<dt>$juniper-&gt;<b>e_index()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Integer, Indices are combined into a eight digit integer, each index is two digits padded with leading zero if required.</dd> 
<dt>$juniper-&gt;<b>e_class()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: General hardware type.</dd> 
<dt>$juniper-&gt;<b>e_descr()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name</dd> 
<dt>$juniper-&gt;<b>e_hwver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Hardware version</dd> 
<dt>$juniper-&gt;<b>e_vendor()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: juniper</dd> 
<dt>$juniper-&gt;<b>e_serial()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Serial number</dd> 
<dt>$juniper-&gt;<b>e_pos()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The relative position among all entities sharing the same parent.</dd> 
<dt>$juniper-&gt;<b>e_type()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Type of component/sub-component as defined in <i>JUNIPER-CHASSIS-DEFINES-MIB</i>.</dd> 
<dt>$juniper-&gt;<b>e_parent()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The value of <b>e_index()</b> for the entity which 'contains' this entity. A value of zero indicates	this entity is not contained in any other entity.</dd> 
<dt>$entity-&gt;<b>e_fru()</b></dt> 
<dd>BOOLEAN. Is a Field Replaceable unit? <p>(&quot;entPhysicalFRU&quot;)</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
