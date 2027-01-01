---
title: "SNMP::Info::Layer3::Ciena(3)"
name: "snmp-info-layer3-ciena"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-ciena/"
description: "SNMP::Info::Layer3::Ciena – SNMP Interface to Ciena Devices"
---

<p>SNMP::Info::Layer3::Ciena – SNMP Interface to Ciena Devices</p> <h2>AUTHORS</h2>
<p>pyro3d</p> <h2>DESCRIPTION</h2>
<p>Subclass for Ciena Devices running SAOS</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>WWP-LEOS-SW-XGRADE-MIB</i></dt> 
 
<dt><i>WWP-LEOS-BLADE-MIB</i></dt> 
 
<dt><i>WWP-LEOS-CHASSIS-MIB</i></dt> 
 
<dt><i>WWP-LEOS-FLOW-MIB</i></dt> 
 
<dt><i>WWP-LEOS-PORT-MIB</i></dt> 
 
<dt><i>WWP-LEOS-VLAN-TAG-MIB</i></dt> 
 
<dt><i>WWP-PRODUCTS-MIB</i></dt> 

</dl> <h3>Inherited Classes' MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$ciena-&gt;<b>vendor()</b></dt> 
<dd>Returns 'ciena'</dd> 
<dt>$ciena-&gt;<b>os()</b></dt> 
<dd>Returns 'saos'</dd> 
<dt>$ciena-&gt;<b>os_ver()</b></dt> 
<dd>Returns the running software package extracted with &quot;wwpLeosBladeRunPackageVer&quot;</dd> 
<dt>$ciena-&gt;<b>serial()</b></dt> 
<dd>Returns serial number (&quot;wwpLeosSystemSerialNumber&quot;)</dd> 
<dt>$ciena-&gt;<b>mac()</b></dt> 
<dd>Returns the MAC address used by this bridge when it must be referred to in a unique fashion. <p>(&quot;dot1dBaseBridgeAddress&quot;)</p> </dd> 
<dt>$huawei-&gt;<b>fan()</b></dt> 
<dd>Return the status of all fans. Returns a string indicating the number of fans 'OK' or identification of any fan without a 'normal' operating status.</dd> 
<dt>$ciena-&gt;<b>ps1_status()</b></dt> 
<dd>Return the status of the first power supply</dd> 
<dt>$ciena-&gt;<b>ps1_type()</b></dt> 
<dd>Return the type of the first power supply</dd> 
<dt>$ciena-&gt;<b>ps2_status()</b></dt> 
<dd>Return the status of the second power supply</dd> 
<dt>$ciena-&gt;<b>ps2_type()</b></dt> 
<dd>Return the type of the second power supply</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$ciena-&gt;<b>lldp_if()</b></dt> 
<dd>Returns the mapping to the SNMP Interface Table. Overridden to translate to correct ethernet port with bp_index</dd> 
<dt>$ciena-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the PVID or default VLAN.</dd> 
<dt>$ciena-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs.</dd> 
<dt>$ciena-&gt;<b>qb_fw_vlan()</b></dt> 
<dd>Returns reference to hash of forwarding table entries VLAN ID, using &quot;wwpLeosFlowLearnType&quot;</dd> 
<dt>$ciena-&gt;<b>ps_name()</b></dt> 
<dd>Returns reference to hash of the power supplies and their names.</dd> 
<dt>$ciena-&gt;<b>ps_type()</b></dt> 
<dd>Returns reference to hash of the power supplies and their type (ex. AC, DC, etc.)</dd> 
<dt>$ciena-&gt;<b>ps_status()</b></dt> 
<dd>Returns reference to hash of the power supplies and their status.</dd> 
<dt>$ciena-&gt;<b>fan_name()</b></dt> 
<dd>Returns reference to hash of fans and their names. In this case, it is simply a number.</dd> 
<dt>$ciena-&gt;<b>fan_type()</b></dt> 
<dd>Returns reference to hash of fans and their types (ex. fixed, modular, etc.)</dd> 
<dt>$ciena-&gt;fan_status)</dt> 
<dd>Returns reference to hash of fans and their status</dd>
</dl>
