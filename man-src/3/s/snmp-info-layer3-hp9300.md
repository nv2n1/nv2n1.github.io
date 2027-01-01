---
title: "SNMP::Info::Layer3::HP9300(3)"
name: "snmp-info-layer3-hp9300"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-hp9300/"
description: "SNMP::Info::Layer3::HP9300 – SNMP Interface to HP Foundry OEM Network Devices"
---

<p>SNMP::Info::Layer3::HP9300 – SNMP Interface to HP Foundry OEM Network Devices</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $hp9300 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $hp9300-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for HP network devices which Foundry Networks was the Original Equipment Manufacturer (OEM) such as the HP ProCurve 9300 series.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3;</dt> 
 
<dt>SNMP::Info::FDP;</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>HP-SN-ROOT-MIB</i></dt> 
 
<dt><i>HP-SN-AGENT-MIB</i></dt> 
 
<dt><i>HP-SN-SWITCH-GROUP-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::FDP for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$hp9300-&gt;<b>model()</b></dt> 
<dd>Returns model type. Checks $hp9300-&gt;<b>id()</b> against the <i>HP-SN-ROOT-MIB</i> and removes &quot;hpSwitch&quot;.</dd> 
<dt>$hp9300-&gt;<b>vendor()</b></dt> 
<dd>Returns 'hp'</dd> 
<dt>$hp9300-&gt;<b>os()</b></dt> 
<dd>Returns 'hp'</dd> 
<dt>$hp9300-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version.</dd> 
<dt>$hp9300-&gt;<b>mac()</b></dt> 
<dd>Returns MAC Address of root port. <p>(&quot;ifPhysAddress.1&quot;)</p> </dd> 
<dt>$hp9300-&gt;<b>chassis()</b></dt> 
<dd>Returns Chassis type. <p>(&quot;entPhysicalDescr.1&quot;)</p> </dd> 
<dt>$hp9300-&gt;<b>serial()</b></dt> 
<dd>Returns serial number of device.</dd> 
<dt>$hp9300-&gt;<b>temp()</b></dt> 
<dd>Returns the chassis temperature <p>(&quot;snChasActualTemperature&quot;)</p> </dd> 
<dt>$hp9300-&gt;<b>ps1_type()</b></dt> 
<dd>Returns the Description for the power supply <p>(&quot;snChasPwrSupplyDescription.1&quot;)</p> </dd> 
<dt>$hp9300-&gt;<b>ps1_status()</b></dt> 
<dd>Returns the status of the power supply. <p>(&quot;snChasPwrSupplyOperStatus.1&quot;)</p> </dd> 
<dt>$hp9300-&gt;<b>fan()</b></dt> 
<dd>Returns the status of the chassis fan. <p>(&quot;snChasFanOperStatus.1&quot;)</p> </dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Global Methods imported from SNMP::Info::FDP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::FDP for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$hp9300-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to hash of interface names to iids.</dd> 
<dt>$hp9300-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash of interfaces to be ignored. <p>Ignores interfaces with descriptions of tunnel,loopback,null</p> </dd> 
<dt>$hp9300-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash of interface link duplex status. <p>Crosses $hp9300-&gt;<b>sw_duplex()</b> with $hp9300-&gt;<b>sw_index()</b></p> </dd>
</dl> <h3>Switch Port Information Table (&quot;snSwPortIfTable&quot;)</h3>
<dl> 
<dt>$hp9300-&gt;<b>sw_index()</b></dt> 
<dd>Returns reference to hash. Maps Table to Interface IID. <p>(&quot;snSwPortIfIndex&quot;)</p> </dd> 
<dt>$hp9300-&gt;<b>sw_duplex()</b></dt> 
<dd>Returns reference to hash. Current duplex status for switch ports. <p>(&quot;snSwPortInfoChnMode&quot;)</p> </dd> 
<dt>$hp9300-&gt;<b>sw_type()</b></dt> 
<dd>Returns reference to hash. Current Port Type . <p>(&quot;snSwPortInfoMediaType&quot;)</p> </dd> 
<dt>$hp9300-&gt;<b>sw_speed()</b></dt> 
<dd>Returns reference to hash. Current Port Speed. <p>(&quot;snSwPortInfoSpeed&quot;)</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::FDP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::FDP for details.</p>
