---
title: "SNMP::Info::Layer3::IBMGbTor(3)"
name: "snmp-info-layer3-ibmgbtor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-ibmgbtor/"
description: "SNMP::Info::Layer3::IBMGbTor – SNMP Interface to Lenovo/IBM Rackswitch devices"
---

<p>SNMP::Info::Layer3::IBMGbTor – SNMP Interface to Lenovo/IBM Rackswitch devices</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $ibm = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $ibm-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for IBM Rackswitch (formerly Blade Network Technologies) network devices. Lenovo acquired these from IBM and is now selling them under the Lenovo brand.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3;</dt> 
 
<dt>SNMP::Info::LLDP;</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>IBM-GbTOR-10G-L2L3-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$ibm-&gt;<b>model()</b></dt> 
<dd>Returns model type. Attempts to pull model from device description. Otherwise checks $ibm-&gt;<b>id()</b> against the <i>IBM-GbTOR-10G-L2L3-MIB</i>.</dd> 
<dt>$ibm-&gt;<b>vendor()</b></dt> 
<dd>Returns 'ibm'</dd> 
<dt>$ibm-&gt;<b>os()</b></dt> 
<dd>Returns 'ibm'</dd> 
<dt>$ibm-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version <p>(&quot;agSoftwareVersion&quot;)</p> </dd> 
<dt>$ibm-&gt;<b>temp()</b></dt> 
<dd>(&quot;hwTempSensors&quot;)</dd> 
<dt>$ibm-&gt;<b>fan()</b></dt> 
<dd>(&quot;hwFanSpeed&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$ibm-&gt;<b>hasLLDP()</b></dt> 
<dd>Is LLDP is active in this device? <p>Note: LLDP may be active, but nothing in &quot;lldpRemoteSystemsData&quot; Tables so the device would not return any useful topology information.</p> <p>Checks to see if at least one interface is enabled to receive LLDP packets.</p> </dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Global Methods imported from SNMP::Info::LLDP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::LLDP for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$ibm-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to hash of interface names to iids.</dd> 
<dt>$ibm-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash of interfaces to be ignored. <p>Ignores interfaces with descriptions of tunnel, loopback, and null.</p> </dd> 
<dt>$ibm-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash of interface link duplex status. <p>(&quot;portInfoMode&quot;)</p> </dd> 
<dt>$ibm-&gt;<b>lldp_if()</b></dt> 
<dd>Returns the mapping to the SNMP Interface Table. Tries to cross reference (&quot;lldpInfoRemoteDevicesLocalPort&quot;) with (&quot;ifDescr&quot;) and (&quot;ifAlias&quot;) to get (&quot;ifIndex&quot;).</dd> 
<dt>$ibm-&gt;<b>lldp_ip()</b></dt> 
<dd>Returns remote IPv4 address. Returns for all other address types, use lldp_addr if you want any return address type.</dd> 
<dt>$ibm-&gt;<b>lldp_platform()</b></dt> 
<dd>Returns remote device system description. <p>(&quot;lldpInfoRemoteDevicesSystemDescription&quot;)</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::LLDP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::LLDP for details.</p>
