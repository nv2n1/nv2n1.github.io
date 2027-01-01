---
title: "SNMP::Info::Layer2::Baystack(3)"
name: "snmp-info-layer2-baystack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-baystack/"
description: "SNMP::Info::Layer2::Baystack – SNMP Interface to Avaya Ethernet Switch (Baystack) and VSP 7000 series switches"
---

<p>SNMP::Info::Layer2::Baystack – SNMP Interface to Avaya Ethernet Switch (Baystack) and VSP 7000 series switches</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $baystack = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
  or die "Can't connect to DestHost.\n";
 my $class = $baystack-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from an Avaya Ethernet Switch (formerly Nortel/Bay Baystack) and VSP 7000 series through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::SONMP</dt> 
 
<dt>SNMP::Info::NortelStack</dt> 
 
<dt>SNMP::Info::RapidCity</dt> 
 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>BAY-STACK-PETH-EXT-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::SONMP for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::NortelStack for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::RapidCity for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$baystack-&gt;<b>vendor()</b></dt> 
<dd>Returns 'avaya'</dd> 
<dt>$baystack-&gt;<b>model()</b></dt> 
<dd>Cross references $baystack-&gt;<b>id()</b> to the <i>SYNOPTICS-MIB</i> and returns the results. 303s and 304s have the same ID, so we have a hack to return depending on which it is. <p>Returns BPS for Business Policy Switch</p> <p>For others extracts and returns the switch numeric designation.</p> </dd> 
<dt>$baystack-&gt;<b>os()</b></dt> 
<dd>Returns 'baystack' or 'boss' depending on software version.</dd> 
<dt>$baystack-&gt;<b>os_bin()</b></dt> 
<dd>Returns the firmware version extracted from &quot;sysDescr&quot;.</dd> 
<dt>$baystack-&gt;<b>stp_ver()</b></dt> 
<dd>Returns the particular STP version running on this device. <p>Values: &quot;nortelStpg&quot;, &quot;pvst&quot;, &quot;rstp&quot;, &quot;mstp&quot;, &quot;ieee8021d&quot;</p> <p>(&quot;s5AgSysSpanningTreeOperMode&quot;)</p> </dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$baystack-&gt;<b>index_factor()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Number representing the number of ports reserved per slot within the device MIB. <p>Index factor on the Baystack switches are determined by the formula: Index Factor = 64 if (model = 470 or (os eq 'boss' and operating in pure mode)) or else Index factor = 32.</p> <p>Returns either 32 or 64 based upon the formula.</p> </dd>
</dl> <h3>Global Methods imported from SNMP::Info::SONMP</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::SONMP for details.</p> <h3>Globals imported from SNMP::Info::NortelStack</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::NortelStack for details.</p> <h3>Global Methods imported from SNMP::Info::RapidCity</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::RapidCity for details.</p> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$baystack-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to the map between IID and physical Port.  <pre>  Slot and port numbers on the Baystack switches are determined by the
  formula:
  port = (Interface index % Index factor)
  slot = (int(Interface index / Index factor)) + Slot offset
  The physical port name is returned as slot.port.
    </pre> </dd> 
<dt>$baystack-&gt;<b>i_mac()</b></dt> 
<dd>Returns the &quot;ifPhysAddress&quot; table entries. <p>Removes all entries matching '00:00:00:00:00:00' -- Certain revisions of Baystack firmware report all zeros for each port mac.</p> </dd> 
<dt>$baystack-&gt;<b>i_name()</b></dt> 
<dd>Crosses &quot;ifName&quot; with &quot;ifAlias&quot; and returns the human set port name if exists.</dd> 
<dt>$baystack-&gt;<b>peth_port_ifindex()</b></dt> 
<dd>Maps the &quot;pethPsePortTable&quot; to &quot;ifIndex&quot; by way of the <i>ENTITY-MIB</i>.</dd> 
<dt>$baystack-&gt;<b>peth_port_power()</b></dt> 
<dd>Power supplied by PoE ports, in milliwatts <p>(&quot;bspePethPsePortExtMeasuredPower&quot;)</p> </dd>
</dl> <h3><i>ENTITY-MIB</i> Information</h3>
<p>For older devices which do not support <i>ENTITY-MIB</i>, these methods emulate Physical Table methods using <i>S5-CHASSIS-MIB</i>. See &quot;TABLE METHODS&quot; in SNMP::Info::NortelStack for details on ns_e_* methods.</p>
<dl> 
<dt>$baystack-&gt;<b>e_index()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalDescr&quot;, this will try <b>ns_e_index()</b>. Note that this is based on &quot;entPhysicalDescr&quot; due to implementation details of <b>SNMP::Info::Entity::e_index()</b>.</dd> 
<dt>$baystack-&gt;<b>e_class()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalClass&quot;, this will try <b>ns_e_class()</b>.</dd> 
<dt>$baystack-&gt;<b>e_descr()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalDescr&quot;, this will try <b>ns_e_descr()</b>.</dd> 
<dt>$baystack-&gt;<b>e_name()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalName&quot;, this will try <b>ns_e_name()</b>.</dd> 
<dt>$baystack-&gt;<b>e_fwver()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalFirmwareRev&quot;, this will try <b>ns_e_fwver()</b>.</dd> 
<dt>$baystack-&gt;<b>e_hwver()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalHardwareRev&quot;, this will try <b>ns_e_hwver()</b>.</dd> 
<dt>$baystack-&gt;<b>e_parent()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalContainedIn&quot;, this will try <b>ns_e_parent()</b>.</dd> 
<dt>$baystack-&gt;<b>e_pos()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalParentRelPos&quot;, this will try <b>ns_e_pos()</b>.</dd> 
<dt>$baystack-&gt;<b>e_serial()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalSerialNum&quot;, this will try <b>ns_e_serial()</b>.</dd> 
<dt>$baystack-&gt;<b>e_swver()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalSoftwareRev&quot;, this will try <b>ns_e_swver()</b>.</dd> 
<dt>$baystack-&gt;<b>e_type()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalVendorType&quot;, this will try <b>ns_e_type()</b>.</dd> 
<dt>$baystack-&gt;<b>e_vendor()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalMfgName&quot;, this will try <b>ns_e_vendor()</b>.</dd>
</dl> <h3>Layer 2 Forwarding Database</h3>
<p>These methods try to obtain the layer 2 forwarding database entries via the normal bridge methods as well as SPBM entries via rapid city methods.</p>
<dl> 
<dt>$baystack-&gt;<b>fw_mac()</b></dt> 
<dd>Returns reference to hash of forwarding table MAC Addresses</dd> 
<dt>$baystack-&gt;<b>fw_port()</b></dt> 
<dd>Returns reference to hash of forwarding table entries port interface identifier (iid)</dd> 
<dt>$baystack-&gt;<b>qb_fw_vlan()</b></dt> 
<dd>Returns reference to hash of forwarding table entries VLAN ID</dd> 
<dt>$baystack-&gt;<b>fw_status()</b></dt> 
<dd>Returns reference to hash of forwarding table entries status</dd>
</dl> <h3>Table Methods imported from SNMP::Info::SONMP</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::SONMP for details.</p> <h3>Table Methods imported from SNMP::Info::NortelStack</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::NortelStack for details.</p> <h3>Table Methods imported from SNMP::Info::RapidCity</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::RapidCity for details.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
