---
title: "SNMP::Info::Layer3::Huawei(3)"
name: "snmp-info-layer3-huawei"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-huawei/"
description: "SNMP::Info::Layer3::Huawei – SNMP Interface to Huawei switches and routers."
---

<p>SNMP::Info::Layer3::Huawei – SNMP Interface to Huawei switches and routers.</p> <h2>AUTHORS</h2>
<p>Jeroen van Ingen and Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $huawei = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $huawei-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Huawei switches</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::IEEE802dot3ad</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>HUAWEI-MIB</i></dt> 
 
<dt><i>HUAWEI-PORT-MIB</i></dt> 
 
<dt><i>HUAWEI-IF-EXT-MIB</i></dt> 
 
<dt><i>HUAWEI-L2IF-MIB</i></dt> 
 
<dt><i>HUAWEI-POE-MIB</i></dt> 
 
<dt><i>HUAWEI-ENTITY-EXTENT-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements. <p>See SNMP::Info::IEEE802dot3ad for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$huawei-&gt;<b>vendor()</b></dt> 
<dd>Returns 'huawei'.</dd> 
<dt>$huawei-&gt;<b>os()</b></dt> 
<dd>Returns 'VRP' if contained in &quot;sysDescr&quot;, 'huawei' otherwise.</dd> 
<dt>$huawei-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version derived from the &quot;ENTITY-MIB&quot; or extracted from &quot;sysDescr&quot;.</dd> 
<dt>$huawei-&gt;<b>mac()</b></dt> 
<dd>Base MAC of the device. <p>(&quot;dot1dBaseBridgeAddress&quot;)</p> </dd> 
<dt>$huawei-&gt;<b>fan()</b></dt> 
<dd>Return the status of all fans from the <i>HUAWEI-ENTITY-EXTENT-MIB</i>. Returns a string indicating the number of fans 'OK' or identification of any fan without a 'normal' operating status</dd> 
<dt>$huawei-&gt;<b>ps1_status()</b></dt> 
<dd>Return the status of the first power supply in each chassis or switch from the <i>HUAWEI-ENTITY-EXTENT-MIB</i></dd> 
<dt>$huawei-&gt;<b>ps2_status()</b></dt> 
<dd>Return the status of the second power supply in each chassis or switch from the <i>HUAWEI-ENTITY-EXTENT-MIB</i></dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$huawei-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex.</dd> 
<dt>$huawei-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of IIDs to admin duplex setting.</dd>
</dl> <h3>POE Slot Table</h3>
<dl> 
<dt>$huawei-&gt;<b>peth_power_watts()</b></dt> 
<dd>The slot's power supply's capacity, in watts. <p>&quot;hwPoeSlotMaximumPower&quot;</p> </dd> 
<dt>$huawei-&gt;<b>peth_power_consumption()</b></dt> 
<dd>How much power, in watts, this power supply has been committed to deliver. <p>&quot;hwPoeSlotConsumingPower&quot;</p> </dd> 
<dt>$huawei-&gt;<b>peth_power_threshold()</b></dt> 
<dd>The threshold (in percent) of consumption required to raise an alarm. <p>&quot;hwPoeSlotPowerUtilizationThreshold&quot;</p> </dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$huawei-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash. Increments value of IID if port is to be ignored. <p>Ignores InLoopback and Console interfaces</p> </dd> 
<dt>$huawei-&gt;<b>bp_index()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the Bridge Table. Uses &quot;hwL2IfPortIfIndex&quot; for the most complete mapping and falls back to &quot;dot1dBasePortIfIndex&quot; if not available.</dd> 
<dt>&quot;agg_ports&quot;</dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports. Attempts to use &quot;hwTrunkIfTable&quot; first and then &quot;dot3adAggPortListPorts&quot; if that is unavailable.</dd> 
<dt>&quot;i_mtu&quot;</dt> 
<dd>Interface MTU value. Overridden with corresponding frame size entry from &quot;hwEthernetJumboframeMaxLength&quot; if one exists.</dd>
</dl> <h3>Power Port Table</h3>
<p>The index of these methods have been normalized to slot.port and values munged to provide compatibility with the IEEE 802.3af <i>POWER-ETHERNET-MIB</i> and equivalent SNMP::Info::PowerEthernet methods.</p>
<dl> 
<dt>$huawei-&gt;<b>peth_port_admin()</b></dt> 
<dd>Administrative status: is this port permitted to deliver power?</dd> 
<dt>$huawei-&gt;<b>peth_port_status()</b></dt> 
<dd>Current status: is this port delivering power, searching, disabled, etc?</dd> 
<dt>$huawei-&gt;<b>peth_port_class()</b></dt> 
<dd>Device class: if status is delivering power, this represents the 802.3af class of the device being powered.</dd> 
<dt>$huawei-&gt;<b>peth_port_power()</b></dt> 
<dd>Power supplied the port, in milliwatts</dd> 
<dt>$huawei-&gt;<b>peth_port_ifindex()</b></dt> 
<dd>Returns an index of slot.port to an &quot;ifIndex&quot;. Slot defaults to zero meaning chassis or box if there is no &quot;ifIndex&quot; to slot mapping available in &quot;hwPhysicalPortInSlot&quot;. Mapping the index to slot.port is a normalization function to provide compatibility with the IEEE 802.3af <i>POWER-ETHERNET-MIB</i>.</dd> 
<dt>$huawei-&gt;<b>peth_port_neg_power()</b></dt> 
<dd>The power, in milliwatts, that has been committed to this port. This value is derived from the 802.3af class of the device being powered.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$huawei-&gt;<b>munge_hw_peth_admin()</b></dt> 
<dd>Normalizes &quot;hwPoePortEnable&quot; values to 'true' or 'false'.</dd> 
<dt>$huawei-&gt;<b>munge_hw_peth_class()</b></dt> 
<dd>Normalizes &quot;hwPoePortPdClass&quot; values by prepending 'class'.</dd> 
<dt>$huawei-&gt;<b>munge_hw_peth_power()</b></dt> 
<dd>Converts and rounds to a whole number milliwatts to watts.</dd> 
<dt>$huawei-&gt;<b>munge_hw_peth_status()</b></dt> 
<dd>Normalizes &quot;hwPoePortPowerStatus&quot; values to those that would be returned by the the IEEE 802.3af <i>POWER-ETHERNET-MIB</i>.</dd>
</dl>
